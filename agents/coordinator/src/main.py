from agents.technical.src.main import handle as technical
from agents.strategist.src.main import handle as strategist
from agents.director.src.main import handle as director

from agents.shared.session_memory import (
    update,
    load,
    save
)


def print_result(result):

    print("\nAgente:\n")

    print(
        result["response"]
    )

    print("\nFuentes:")

    for source in result["sources"]:
        print("-",source)

    print()


while True:

    q=input("Tú: ")


    if q.lower()=="salir":
        break


    if q.lower()=="/memory":

        print(load())

        continue


    if q.lower()=="/clear":

        save({})

        print(
            "Memoria limpiada"
        )

        continue


    lower=q.lower()


    if "pmo" in lower:

        update(
            "topic",
            "PMO clínica"
        )


    if (
        "qa" in lower
        and
        "pmo" in lower
    ):

        result=director(q)


    elif any(
        x in lower
        for x in [
            "qa",
            "devops",
            "pipeline",
            "release",
            "arquitectura"
        ]
    ):

        result=technical(q)

    else:

        result=strategist(q)


    print_result(
        result
    )

