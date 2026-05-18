import streamlit as st
from agents.technical.src.main import handle as technical
from agents.strategist.src.main import handle as strategist

st.set_page_config(
    page_title="Francisco AI",
    layout="wide"
)

st.title("Francisco AI Agent")

if "history" not in st.session_state:
    st.session_state.history=[]


question=st.chat_input(
    "Escribe una consulta..."
)


if question:

    lower=question.lower()

    if any(
        x in lower
        for x in [
            "qa",
            "devops",
            "pipeline",
            "release",
            "ci/cd",
            "arquitectura"
        ]
    ):

        result=technical(question)

    else:

        result=strategist(question)


    st.session_state.history.append(
        (
            question,
            result
        )
    )


for q,r in st.session_state.history:

    with st.chat_message(
        "user"
    ):
        st.write(q)

    with st.chat_message(
        "assistant"
    ):

        st.write(
            r["response"]
        )

        st.caption(
            "Fuentes: "
            +
            ", ".join(
                r["sources"]
            )
        )

