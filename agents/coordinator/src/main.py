from agents.technical.src.main import handle as technical
from agents.strategist.src.main import handle as strategist


def print_result(result):

    print("\nAgente:\n")
    print(result["response"])

    print("\nFuentes:")

    for source in result["sources"]:
        print("-", source)

    print()


while True:

    q=input("Tú: ")

    if q=="salir":
        break

    lower=q.lower()

    if any(
        x in lower
        for x in [
            "devops",
            "qa",
            "arquitectura",
            "pipeline",
            "automatización",
            "ci/cd",
            "release"
        ]
    ):

        result=technical(q)

    else:

        result=strategist(q)

    print_result(result)
