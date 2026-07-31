import os
import re
import subprocess
import sys
from pathlib import Path

import streamlit as st

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SHARED_CORE_ROOT = Path("/Users/fadasme/AI-Projects/shared-core")


def run_coordinator(prompt: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [
            sys.executable,
            "-u",
            "-m",
            "agents.coordinator.src.main",
        ],
        cwd=str(PROJECT_ROOT),
        env={
            **os.environ,
            "PYTHONPATH": os.pathsep.join(
                [
                    str(PROJECT_ROOT),
                    str(SHARED_CORE_ROOT),
                ]
            ),
        },
        input=f"{prompt}\nsalir\n",
        text=True,
        capture_output=True,
        check=False,
    )


def normalize_response(text: str) -> str:
    cleaned = text.replace("Tú:", "").replace("Agente:", "").strip()
    cleaned = re.sub(r"\n{3,}", "\n\n", cleaned)
    return cleaned.strip()


def extract_mermaid(text: str) -> tuple[str, str | None]:
    pattern = r"```mermaid(.*?)```"
    match = re.search(pattern, text, re.DOTALL)
    if not match:
        return text, None

    mermaid = match.group(1).strip()
    cleaned = text.replace(match.group(0), "").strip()
    return cleaned, mermaid


def parse_sources(text: str) -> list[str]:
    if "Fuentes:" not in text:
        return []

    sources_block = text.split("Fuentes:", 1)[1].strip()
    sources = []
    for line in sources_block.splitlines():
        item = line.strip().lstrip("-").strip()
        if item:
            sources.append(item)
    return sources


st.set_page_config(
    page_title="Nexera AI",
    page_icon="🚀",
    layout="wide",
)

if "messages" not in st.session_state:
    st.session_state.messages = []

if "last_sources" not in st.session_state:
    st.session_state.last_sources = []

if "last_status" not in st.session_state:
    st.session_state.last_status = "Listo"

with st.sidebar:
    st.title("Nexera AI")
    st.caption("PMO | QA | DevOps | IA | Agentes")
    st.metric("Mensajes", len(st.session_state.messages))
    if st.button("Nueva conversación", use_container_width=True):
        st.session_state.messages = []
        st.session_state.last_sources = []
        st.session_state.last_status = "Conversación reiniciada"
        st.rerun()
    st.caption(f"Estado: {st.session_state.last_status}")
    if st.session_state.last_sources:
        with st.expander("Últimas fuentes"):
            for source in st.session_state.last_sources:
                st.write(f"- {source}")

st.title("🚀 Nexera AI")
st.caption("Consola local de agentes con RAG, coordinación y memoria de sesión.")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("Pregunta algo a Nexera...")

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.session_state.last_status = "Procesando consulta"

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.spinner("Pensando..."):
        result = run_coordinator(prompt)
        response = result.stdout or ""

        if result.returncode != 0 and not response.strip():
            response = "Error al ejecutar el coordinador.\n\nSTDERR:\n" + result.stderr
            st.session_state.last_status = "Error"
        else:
            st.session_state.last_status = "Respuesta generada"

        response = normalize_response(response)
        cleaned_response, mermaid = extract_mermaid(response)
        sources = parse_sources(response)
        st.session_state.last_sources = sources

        if not cleaned_response and not mermaid:
            cleaned_response = "No se obtuvo una respuesta útil del coordinador."

        with st.chat_message("assistant"):
            if cleaned_response:
                st.markdown(cleaned_response)

            if mermaid:
                st.components.v1.html(
                    f"""
                    <script src="https://cdn.jsdelivr.net/npm/mermaid/dist/mermaid.min.js"></script>
                    <script>
                    mermaid.initialize({{startOnLoad:true}});
                    </script>
                    <div class="mermaid">
                    {mermaid}
                    </div>
                    """,
                    height=800,
                )

            if result.stderr and result.returncode != 0:
                with st.expander("Detalles técnicos"):
                    st.code(result.stderr, language="text")

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": cleaned_response or response,
            }
        )
