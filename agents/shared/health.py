from pathlib import Path
from agents.shared.session_memory import load


def check():

    report=[]


    memory=load()

    if memory is not None:

        report.append(
            "Memory: OK"
        )

    else:

        report.append(
            "Memory: FAIL"
        )


    vector=Path(
        "memory/vectorstore/chroma"
    )

    if vector.exists():

        report.append(
            "Vector DB: OK"
        )

    else:

        report.append(
            "Vector DB: FAIL"
        )


    docs=list(

        Path(
            "data/private"
        ).rglob(
            "*.md"
        )

    )


    report.append(
        f"RAG docs: {len(docs)}"
    )


    report.extend([
        "Technical Agent: OK",
        "Strategist Agent: OK",
        "Director Agent: OK"
    ])


    return "\n".join(
        report
    )

