from agents.technical.src.main import handle as technical
from agents.strategist.src.main import handle as strategist
from agents.director.src.main import handle as director

from agents.shared.session_memory import update, load, save
from agents.shared.health import check


def detect_intent(q):
    lower = q.lower().strip()

    if lower in ["hola", "buenas", "buenos días", "buenos dias", "buenas tardes", "buenas noches"]:
        return "smalltalk"

    if any(x in lower for x in ["servicio", "servicios", "qué hace", "que hace", "ofrece"]):
        return "services"

    if any(x in lower for x in ["herramienta", "herramientas", "stack", "tecnología", "tecnologias"]):
        return "tools"

    if any(x in lower for x in ["experiencia", "experiencias", "proyecto", "proyectos", "casos", "clientes"]):
        return "experience"

    return "implementation"


def detect_depth(q):
    lower = q.lower()

    if any(
        x in lower
        for x in [
            "profundiza",
            "detalle",
            "detallado",
            "explícame",
            "explicame",
            "paso a paso",
            "roadmap",
            "propuesta",
            "plan",
            "completo",
            "en profundidad",
            "necesito saber",
            "cómo",
            "como",
            "incluye",
            "entregables",
            "beneficios"
        ]
    ):
        return "deep"

    return "normal"


def smalltalk_response():
    return {
        "response": """
Hola, Nexera.

Estoy operativo. Puedes consultarme sobre:
- Servicios Nexera
- PMO
- QA
- DevOps
- herramientas
- experiencia
- implementación de soluciones
""",
        "sources": []
    }


def controlled_services_response():
    return {
        "response": """
# Servicios Nexera

Nexera implementa servicios tecnológicos orientados a gestión, calidad, automatización e IA aplicada.

# Líneas de servicio
- PMO y Value Management Office.
- QA funcional y calidad de software.
- DevOps y CI/CD.
- Release Management.
- Automatización de procesos.
- Gobierno TI y seguimiento ejecutivo.
- Roadmaps tecnológicos.
- Agentes IA, RAG y automatización con LLMs.

# Enfoque
- Implementación gradual.
- Quick wins.
- Bajo costo inicial.
- Escalabilidad.
- Evitar sobreingeniería.
- Foco en valor de negocio.
""",
        "sources": [
            "data/private/knowledge/services.md",
            "data/private/knowledge/pmo_methodology.md",
            "data/private/knowledge/qa_experience.md",
            "data/private/knowledge/devops_experience.md"
        ]
    }


def route(q):
    intent = detect_intent(q)
    depth = detect_depth(q)

    update("intent", intent)
    update("depth", depth)

    lower = q.lower()

    if intent == "smalltalk":
        return smalltalk_response()

    if "pmo" in lower:
        update("topic", "PMO")

    if "qa" in lower:
        update("topic", "QA")

    if "devops" in lower:
        update("topic", "DevOps")

    # HÍBRIDO:
    # Catálogo general de servicios → respuesta controlada
    if intent == "services" and depth == "normal":
        return controlled_services_response()

    # Detalle de servicios → RAG + agente
    if intent == "services" and depth == "deep":
        contextual_query = f"""
Tipo consulta:
Detalle de servicios Nexera

Pregunta:
{q}

Reglas:
- Usar base documental.
- Reinterpretar información.
- No inventar servicios.
- Explicar beneficios, entregables, metodología y casos de uso.
"""
        return strategist(contextual_query)

    # Herramientas → RAG técnico
    if intent == "tools":
        contextual_query = f"""
Tipo consulta:
Herramientas y stack tecnológico

Pregunta:
{q}

Reglas:
- Usar base documental.
- No inventar herramientas.
- Explicar para qué sirve cada herramienta.
"""
        return technical(contextual_query)

    # Experiencia → RAG estricto
    if intent == "experience":
        contextual_query = f"""
Tipo consulta:
Experiencia Nexera

Pregunta:
{q}

Reglas:
- No inventar clientes.
- No inventar proyectos.
- Usar solo experiencia documentada.
- Si falta información, decirlo explícitamente.
"""
        return strategist(contextual_query)

    contextual_query = f"""
Nivel de profundidad:
{depth}

Pregunta:
{q}
"""

    if "qa" in lower and "pmo" in lower:
        return director(contextual_query)

    if any(x in lower for x in ["qa", "devops", "pipeline", "release"]):
        return technical(contextual_query)

    return strategist(contextual_query)


def print_result(result):
    print("\nAgente:\n")
    print(result["response"])

    if result["sources"]:
        print("\nFuentes:")
        for source in result["sources"]:
            print("-", source)

    print()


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
