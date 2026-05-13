from langchain_ollama import ChatOllama
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    AIMessage
)

# =========================
# Modelo local
# =========================

llm = ChatOllama(
    model="qwen2.5:7b",
    temperature=0.7
)

# =========================
# Leer system prompt
# =========================

with open(
    "prompts/system_prompts/francisco_core_system_v1.md",
    "r",
    encoding="utf-8"
) as f:
    system_prompt = f.read()

# =========================
# Memoria conversación
# =========================

conversation_history = [
    SystemMessage(content=system_prompt)
]

print("\nFrancisco Communicator v0.2")
print("Memoria conversacional activa.")
print("Escribe 'salir' para terminar.\n")

# =========================
# Loop principal
# =========================

while True:

    user_input = input("Tú: ")

    if user_input.lower() == "salir":
        break

    # Agregar mensaje usuario
    conversation_history.append(
        HumanMessage(content=user_input)
    )

    # Invocar modelo
    response = llm.invoke(conversation_history)

    # Mostrar respuesta
    print(f"\nAgente:\n{response.content}\n")

    # Guardar respuesta IA
    conversation_history.append(
        AIMessage(content=response.content)
    )
