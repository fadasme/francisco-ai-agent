from agents.technical.src.main import handle as technical
from agents.strategist.src.main import handle as strategist

from agents.shared.session_memory import (
    update,
    load,
    save
)


def print_result(result):

    print("\nAgente:\n")
    print(result["response"])

    print("\nFuentes:")

    for source in result["sources"]:
        print("-", source)

    print()


while True:

    q = input("Tú: ")

    if q.lower() == "salir":
        break

    if q.lower() == "/memory":
        print("\nMemoria:")
        print(load())
        continue

    if q.lower() == "/clear":
        save({})
        print("\nMemoria limpiada\n")
        continue

    lower = q.lower()

    technical_keywords = [
        "devops",
        "qa",
        "pipeline",
        "release",
        "ci/cd",
        "arquitectura",
        "automatización",
        "automatizacion",
        "sonarqube",
        "jenkins",
        "dora"
    ]

    is_technical = any(
        x in lower
        for x in technical_keywords
    )

    if "pmo" in lower or "clinica" in lower or "clínica" in lower:
        update("topic", "PMO clínica")

    memory = load()

    if is_technical:
        memory = {
            "topic": "QA DevOps"
        }

    contextual_query = f"""
Contexto sesión:

{memory}

Pregunta:

{q}
"""

    if is_technical:
        result = technical(contextual_query)
    else:
        result = strategist(contextual_query)

    print_result(result)

