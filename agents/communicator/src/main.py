from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage, HumanMessage

# Modelo local
llm = ChatOllama(
    model="qwen2.5:7b",
    temperature=0.7
)

# Leer system prompt
with open(
    "prompts/system_prompts/francisco_core_system_v1.md",
    "r",
    encoding="utf-8"
) as f:
    system_prompt = f.read()

print("\nFrancisco Communicator v0.1")
print("Escribe 'salir' para terminar.\n")

while True:
    user_input = input("Tú: ")

    if user_input.lower() == "salir":
        break

    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=user_input)
    ]

    response = llm.invoke(messages)

    print(f"\nAgente:\n{response.content}\n")
