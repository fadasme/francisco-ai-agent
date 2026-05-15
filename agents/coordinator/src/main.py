from agents.technical.src.main import handle as technical
from agents.strategist.src.main import handle as strategist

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
            "automatización"
        ]
    ):

        print(
            technical(q)
        )

    else:

        print(
            strategist(q)
        )
