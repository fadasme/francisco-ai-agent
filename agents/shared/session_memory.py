import json
from pathlib import Path

MEMORY_FILE = Path(
    "memory/shared/session_context.json"
)

def load():

    if not MEMORY_FILE.exists():
        return {}

    try:

        with open(
            MEMORY_FILE,
            "r"
        ) as f:

            return json.load(f)

    except:
        return {}


def save(data):

    with open(
        MEMORY_FILE,
        "w"
    ) as f:

        json.dump(
            data,
            f,
            indent=2,
            ensure_ascii=False
        )


def update(
    key,
    value
):

    data = load()

    data[key] = value

    save(data)
