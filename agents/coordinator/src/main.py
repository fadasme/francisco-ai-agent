from agents.technical.src.main import handle as technical
from agents.strategist.src.main import handle as strategist
from agents.director.src.main import handle as director

from agents.shared.session_memory import update, load, save
from agents.shared.health import check


def detect_intent(q):
    lower = q.lower().strip()

    if lower in [
        "hola",
        "buenas",
        "buenos días",
        "buenos dias",
        "buenas tardes",
        "buenas noches"
    ]:
        return "smalltalk"

    if any(x in lower for x in ["servicio", "servicios", "ofrece", "implementa"]):
        return "services"

    if any(x in lower for x in ["herramienta", "herramientas", "stack", "tecnología", "tecnologias"]):
        return "tools"

    if any(x in lower for x in ["experiencia", "casos", "clientes", "proyectos"]):
        return "experience"

    return "implementation"


def detect_depth(q):
    lower = q.lower()

    if any(
        x in lower
        for x in [
            "detalle",
            "detallado",
            "explicame",
            "explícame",
            "completo",
            "roadmap",
            "plan",
            "paso a paso",
            "necesito saber"
        ]
    ):
        return "deep"

    return "normal"


def needs_clarification(q):
    lower = q.lower().strip()

    explicit_topics = [
        "qa",
        "devops",
        "pmo",
        "release",
        "assessment",
        "ia",
        "agente",
        "agentes",
        "servicio",
        "servicios"
    ]

    if any(topic in lower for topic in explicit_topics):
        return False

    memory = load()
    topic = memory.get("topic", "")

    if topic:
        return False

    ambiguous_patterns = [
        "cuánto recurso",
        "cuanto recurso",
        "cuantos recursos",
        "cuántos recursos",
        "que recursos",
        "qué recursos",
        "cuanto demora",
        "cuánto demora",
        "cuanto tarda",
        "cuánto tarda",
        "cuanto tiempo",
        "cuánto tiempo",
        "cuanto cuesta",
        "cuánto cuesta",
        "como funciona",
        "cómo funciona",
        "como se implementa",
        "cómo se implementa",
        "que necesito",
        "qué necesito",
        "que etapas",
        "qué etapas",
        "cuantas personas",
        "cuántas personas",
        "cuanto equipo",
        "cuánto equipo"
    ]

    for pattern in ambiguous_patterns:
        if pattern in lower:
            return True

    words = lower.split()

    if len(words) <= 4:
        return True

    return False


def clarification_response():
    return {
        "response": """
Necesito un poco más de contexto para responder con precisión.

¿Sobre qué servicio o tema quieres consultar?

1. PMO
2. QA
3. DevOps
4. Release Management
5. Assessment
6. IA y Agentes

Ejemplos:

¿Cuántos recursos necesita QA?

¿Cuánto demora implementar DevOps?

¿Qué herramientas usa PMO?

¿Qué entregables tiene un Assessment?
""",
        "sources": []
    }


def smalltalk_response():
    return {
        "response": """
Hola Nexera.

Estoy operativo.

Puedes preguntarme:

- Servicios Nexera
- PMO
- QA
- DevOps
- herramientas
- experiencias
- implementaciones
""",
        "sources": []
    }


def controlled_services_response():
    return {
        "response": """
# Servicios Nexera

Nexera implementa servicios tecnológicos orientados a gestión, calidad, automatización e IA aplicada.

# Líneas de servicio

- PMO y Value Management Office
- QA funcional y calidad software
- DevOps y CI/CD
- Release Management
- Automatización
- Gobierno TI
- Roadmaps tecnológicos
- IA y Agentes

# Enfoque

- implementación gradual
- quick wins
- foco negocio
- bajo costo inicial
- evitar sobreingeniería
""",
        "sources": [
            "data/private/knowledge/services.md"
        ]
    }


def update_topic_from_query(q):
    lower = q.lower()

    if "qa" in lower:
        update("topic", "QA")

    if "devops" in lower:
        update("topic", "DevOps")

    if "pmo" in lower:
        update("topic", "PMO")

    if "release" in lower:
        update("topic", "Release Management")

    if "assessment" in lower:
        update("topic", "Assessment")

    if "ia" in lower or "agente" in lower or "agentes" in lower:
        update("topic", "IA y Agentes")


def route(q):
    if needs_clarification(q):
        return clarification_response()

    intent = detect_intent(q)
    depth = detect_depth(q)

    update("intent", intent)
    update("depth", depth)

    update_topic_from_query(q)

    lower = q.lower()

    if intent == "smalltalk":
        return smalltalk_response()

    if intent == "services" and depth == "normal":
        return controlled_services_response()

    if intent == "services":
        return strategist(q)

    if intent == "tools":
        return technical(q)

    if intent == "experience":
        return strategist(q)

    if "qa" in lower and "pmo" in lower:
        return director(q)

    if any(
        x in lower
        for x in [
            "qa",
            "devops",
            "pipeline",
            "release"
        ]
    ):
        return technical(q)

    memory = load()
    topic = memory.get("topic", "")

    if topic:
        contextual_query = f"""
Contexto activo:
{topic}

Pregunta:
{q}
"""
        if topic in ["QA", "DevOps", "Release Management", "Assessment"]:
            return technical(contextual_query)

        return strategist(contextual_query)

    return strategist(q)


def print_result(result):
    print("\nAgente:\n")
    print(result["response"])

    if result["sources"]:
        print("\nFuentes:")
        for s in result["sources"]:
            print("-", s)


def main():
    while True:
        q = input("Tú: ")

        if q.lower() == "salir":
            break

        if q.lower() == "/health":
            print("\nNexera AI Health\n")
            print(check())
            continue

        if q.lower() == "/memory":
            print(load())
            continue

        if q.lower() == "/clear":
            save({})
            print("Memoria limpiada")
            continue

        result = route(q)
        print_result(result)


if __name__ == "__main__":
    main()

