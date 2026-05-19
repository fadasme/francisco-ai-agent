import streamlit as st
import subprocess
import re

st.set_page_config(
    page_title="Nexera AI",
    page_icon="🚀",
    layout="wide"
)

st.title("🚀 Nexera AI")
st.caption("PMO | QA | DevOps | IA | Agentes")

if "messages" not in st.session_state:
    st.session_state.messages=[]

for m in st.session_state.messages:

    with st.chat_message(m["role"]):
        st.markdown(
            m["content"]
        )

prompt=st.chat_input(
    "Pregunta algo a Nexera..."
)

if prompt:

    st.session_state.messages.append(
        {
            "role":"user",
            "content":prompt
        }
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.spinner("Pensando..."):

        result=subprocess.run(
            [
                "python",
                "agents/coordinator/src/main.py"
            ],
            input=f"{prompt}\nsalir\n",
            text=True,
            capture_output=True
        )

        response=result.stdout

        response=response.replace(
            "Tú:",
            ""
        )

        response=response.replace(
            "Agente:",
            ""
        )

        pattern=r"```mermaid(.*?)```"

        m=re.search(
            pattern,
            response,
            re.DOTALL
        )

        if m:

            mermaid=m.group(1)

            cleaned=response.replace(
                m.group(0),
                ""
            )

            with st.chat_message(
                "assistant"
            ):

                st.markdown(
                    cleaned
                )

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
                    height=800
                )

            st.session_state.messages.append(
                {
                    "role":"assistant",
                    "content":cleaned
                }
            )

        else:

            with st.chat_message(
                "assistant"
            ):
                st.markdown(
                    response
                )

            st.session_state.messages.append(
                {
                    "role":"assistant",
                    "content":response
                }
            )
