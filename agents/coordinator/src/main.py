from agents.technical.src.main import handle as technical
from agents.strategist.src.main import handle as strategist
from agents.director.src.main import handle as director

from agents.shared.session_memory import update, load, save
from agents.shared.health import check


def detect_intent(q):
    lower = q.lower().strip()

    if lower in ["hola", "buenas", "buenos días", "buenos dias", "buenas tardes", "buenas noches"]:
        return "smalltalk"

    if any(x in lower for x in ["servicio", "servicios", "qué hace", "que hace", "implementa", "ofrece"]):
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
            "en profundidad"
        ]
    ):
        return "deep"

    return "normal"


def smalltalk_response():
    return {
        "response": """
Hola, Nexera.

Estoy operativo. Puedes consultarme sobre:
- servicios Nexera
- PMO
- QA
- DevOps
- herramientas
- experiencia
- implementación de soluciones
""",
        "sources": []
    }


def services_response(depth="normal"):
    if depth == "deep":
        response = """
# Servicios Nexera - Detalle

Nexera implementa servicios tecnológicos orientados a gestión, calidad, automatización y mejora continua.

# Líneas principales

## PMO y Value Management Office
- Gobierno de proyectos.
- Seguimiento ejecutivo.
- Priorización de iniciativas.
- Roadmaps tecnológicos.
- KPIs y control de avance.

## QA y Calidad de Software
- QA funcional.
- Gestión de calidad.
- Automatización progresiva.
- Integración QA en procesos DevOps.
- Métricas de calidad.

## DevOps y CI/CD
- Jenkins.
- Azure DevOps.
- Pipelines.
- Release Management.
- Métricas DORA.

## Automatización
- Reducción de trabajo manual.
- Quick wins.
- Escalamiento gradual.

# Enfoque Nexera
- Implementación gradual.
- Bajo costo inicial.
- Foco en valor de negocio.
- Evitar sobreingeniería.
- Mantenibilidad.
"""
    else:
        response = """
# Servicios Nexera

- PMO y Value Management Office
- QA funcional y calidad de software
- DevOps y CI/CD
- Release Management
- Automatización
- Gobierno TI
- Roadmaps tecnológicos
- Mejora continua
"""

    return {
        "response": response,
        "sources": [
            "data/private/knowledge/pmo_methodology.md",
            "data/private/knowledge/devops_experience.md",
            "data/private/knowledge/qa_experience.md"
        ]
    }


def tools_response(depth="normal"):
    if depth == "deep":
        response = """
# Stack DevOps Nexera - Detalle

# CI/CD
- Jenkins: automatización de pipelines.
- Azure DevOps Pipelines: gestión integrada de repositorios, builds y releases.
- GitHub Actions: alternativa liviana para automatización.

# Calidad
- Sonarqube: análisis de calidad de código.
- QA integrado DevOps: validación continua.
- Automatización funcional: pruebas repetibles y trazables.

# Repositorios
- Git.
- Azure Repos.
- GitHub.

# Release Management
- Control de versiones.
- Gestión de cambios.
- Trazabilidad de despliegues.
- Paso controlado a producción.

# Métricas
- Lead Time.
- Deployment Frequency.
- Change Failure Rate.
- MTTR.

# Criterio Nexera
- Partir simple.
- Automatizar lo crítico.
- Medir antes de escalar.
- Evitar sobreingeniería.
"""
    else:
        response = """
# Stack DevOps Nexera

# CI/CD
- Jenkins
- Azure DevOps
- GitHub Actions

# Calidad
- Sonarqube
- QA integrado DevOps
- Automatización funcional

# Métricas
- Lead Time
- Deployment Frequency
- Change Failure Rate
- MTTR
"""

    return {
        "response": response,
        "sources": [
            "data/private/knowledge/devops_experience.md"
        ]
    }


def experience_response(depth="normal"):
    if depth == "deep":
        response = """
# Experiencia Nexera - Detalle

# Banco Pichincha
- Journey to Cloud.
- Coordinación técnica.
- Prácticas DevOps.
- Automatización.
- Gestión de capacidades técnicas.

# OnnetFibra
- Equipo QA.
- Release Management.
- Assessment DevOps.
- Evaluación de procesos.
- Mejora continua.

# Workmate
- Automatización SaaS.
- Buenas prácticas en pipelines.
- Infraestructura.
- Mejora de prácticas técnicas.

# Capacidades transversales
- PMO.
- QA.
- DevOps.
- Gobierno TI.
- Automatización.
- Release Management.
- Mejora continua.

# Enfoque aplicado
- Implementación real.
- Quick wins.
- Bajo costo inicial.
- Escalamiento gradual.
"""
    else:
        response = """
# Experiencia Nexera

# Banco Pichincha
- Journey to Cloud
- Coordinación técnica
- DevOps
- Automatización

# OnnetFibra
- Equipo QA
- Release Management
- Assessment DevOps

# Workmate
- Automatización SaaS
- Buenas prácticas pipelines
- Infraestructura
"""

    return {
        "response": response,
        "sources": [
            "data/private/knowledge/devops_experience.md",
            "data/private/profile/francisco_profile.md"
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

    if intent == "services":
        return services_response(depth)

    if intent == "tools":
        return tools_response(depth)

    if intent == "experience":
        return experience_response(depth)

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
