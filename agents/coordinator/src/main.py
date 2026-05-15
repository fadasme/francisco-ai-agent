from agents.technical.src.main import handle as technical
from agents.strategist.src.main import handle as strategist

from agents.shared.session_memory import (
    update,
    load
)


def print_result(result):

    print("\nAgente:\n")

    print(
        result["response"]
    )

    print("\nFuentes:")

    for source in result["sources"]:

        print(
            "-",
            source
        )

    print()


while True:

    q = input("Tú: ")

    if q.lower() == "salir":
        break


    lower = q.lower()


    if "pmo" in lower or "clínica" in lower or "clinica" in lower:

        update(
            "topic",
            "PMO clínica"
        )


    memory = load()

    print(
        "\nMemoria:",
        memory
    )


    contextual_query = f"""
Contexto sesión:

{memory}

Pregunta:

{q}
"""


    if any(
        x in lower
        for x in [
            "devops",
            "qa",
            "arquitectura",
            "pipeline",
            "release",
            "ci/cd"
        ]
    ):

        result = technical(
            contextual_query
        )

    else:

        result = strategist(
            contextual_query
        )


    print_result(
        result
    )

