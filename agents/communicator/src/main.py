import json
from pathlib import Path

from langchain_ollama import ChatOllama
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    AIMessage
)

from agents.shared.rag_service import search_context

MEMORY_FILE = Path("memory/conversations/session_history.json")
MAX_HISTORY_MESSAGES = 20

llm = ChatOllama(
    model="qwen2.5:7b",
    temperature=0.7
)

with open(
    "prompts/system_prompts/francisco_core_system_v1.md",
    "r",
    encoding="utf-8"
) as f:
    system_prompt = f.read()


def message_to_dict(message):
    if isinstance(message, HumanMessage):
        return {
            "role": "human",
            "content": message.content
        }

    if isinstance(message, AIMessage):
        return {
            "role": "ai",
            "content": message.content
        }

    return None


def dict_to_message(item):

    if item["role"] == "human":
        return HumanMessage(
            content=item["content"]
        )

    if item["role"] == "ai":
        return AIMessage(
            content=item["content"]
        )

    return None


def load_history():

    if not MEMORY_FILE.exists():
        return []

    try:

        with open(
            MEMORY_FILE,
            "r",
            encoding="utf-8"
        ) as f:

            data = json.load(f)

        messages=[]

        for item in data:

            msg=dict_to_message(item)

            if msg:
                messages.append(msg)

        return messages[-MAX_HISTORY_MESSAGES:]

    except Exception:

        return []


def save_history(messages):

    MEMORY_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    serializable=[]

    for msg in messages:

        item=message_to_dict(msg)

        if item:
            serializable.append(item)

    with open(
        MEMORY_FILE,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            serializable[-MAX_HISTORY_MESSAGES:],
            f,
            ensure_ascii=False,
            indent=2
        )


conversation_history = [
    SystemMessage(
        content=system_prompt
    )
]

conversation_history.extend(
    load_history()
)

print("\nFrancisco Communicator v0.6")
print("RAG + Persistencia + Fuentes")
print("Escribe salir\n")


while True:

    user_input = input("Tú: ")

    if user_input.lower() == "salir":

        save_history(
            conversation_history
        )

        print(
            "\nMemoria guardada\n"
        )

        break

    rag_result = search_context(
        user_input
    )

    context = rag_result["context"]
    sources = rag_result["sources"]

    enhanced_input = f"""
INSTRUCCIONES:

- Usa contexto documental como verdad.
- No inventes.
- Sé breve.
- Prioriza información recuperada.

CONTEXTO:

{context}

PREGUNTA:

{user_input}
"""

    conversation_history.append(
        HumanMessage(
            content=enhanced_input
        )
    )

    response = llm.invoke(
        conversation_history
    )

    print(
        f"\nAgente:\n{response.content}\n"
    )

    print("Fuentes:")

    for source in sources:
        print("-", source)

    print()

    conversation_history.append(
        AIMessage(
            content=response.content
        )
    )

    save_history(
        conversation_history
    )

