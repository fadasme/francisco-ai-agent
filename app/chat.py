import streamlit as st

from agents.coordinator.src.main import route
from agents.shared.session_memory import load
from agents.shared.health import check


st.set_page_config(
    page_title="Nexera AI",
    layout="wide"
)


st.title(
    "Nexera AI"
)


# =========================
# SIDEBAR
# =========================

st.sidebar.title(
    "Nexera Status"
)

health=check()

st.sidebar.code(
    health
)


st.sidebar.divider()

st.sidebar.title(
    "Contexto activo"
)

memory=load()

st.sidebar.json(
    memory
)


# =========================
# CHAT HISTORY
# =========================

if "messages" not in st.session_state:

    st.session_state.messages=[]


for msg in st.session_state.messages:

    with st.chat_message(
        msg["role"]
    ):

        st.markdown(
            msg["content"]
        )


# =========================
# INPUT
# =========================

prompt=st.chat_input(
    "Escribe una consulta..."
)


if prompt:

    st.session_state.messages.append(
        {
            "role":"user",
            "content":prompt
        }
    )


    result=route(
        prompt
    )


    response=result[
        "response"
    ]


    sources="\n\n---\nFuentes:\n"

    for s in result[
        "sources"
    ]:

        sources+=(
            f"\n- {s}"
        )


    final=(
        response
        +
        sources
    )


    st.session_state.messages.append(
        {
            "role":"assistant",
            "content":final
        }
    )


    st.rerun()

