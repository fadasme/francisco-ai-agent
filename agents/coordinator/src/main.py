from agents.technical.src.main import handle as technical
from agents.strategist.src.main import handle as strategist
from agents.director.src.main import handle as director

from agents.shared.session_memory import (
    update,
    load,
    save
)


def detect_intent(q):

    lower=q.lower()

    if any(
        x in lower
        for x in [
            "servicio",
            "servicios",
            "qué hace",
            "que hace",
            "implementa",
            "ofrece"
        ]
    ):
        return "services"


    if any(
        x in lower
        for x in [
            "herramienta",
            "herramientas",
            "stack",
            "tecnología",
            "tecnologias"
        ]
    ):
        return "tools"


    if any(
        x in lower
        for x in [
            "experiencia",
            "proyecto",
            "casos"
        ]
    ):
        return "experience"


    return "implementation"



def services_response():

    return {
        "response": """
# Servicios Nexera

Nexera implementa servicios tecnológicos orientados a gestión, calidad, automatización y mejora continua.

# Líneas principales
- PMO y Value Management Office
- QA funcional y gestión de calidad
- DevOps y CI/CD
- Release Management
- Automatización
- Gobierno TI
- Roadmaps tecnológicos
- Mejora continua

# Enfoque
- Implementación gradual
- Quick wins
- Bajo costo inicial
- Escalabilidad
- Evitar sobreingeniería
- Foco negocio
""",
        "sources":[
            "data/private/knowledge/pmo_methodology.md",
            "data/private/knowledge/qa_experience.md",
            "data/private/knowledge/devops_experience.md",
            "data/private/knowledge/francisco_decisions.md"
        ]
    }



def tools_response():

    return {
        "response": """
# Stack DevOps Nexera

Herramientas utilizadas según contexto y madurez del cliente.

# CI/CD
- Jenkins
- Azure DevOps Pipelines
- GitHub Actions

# Calidad
- Sonarqube
- QA integrado DevOps
- Automatización funcional

# Repositorios
- Git
- Azure Repos
- GitHub

# Release
- Release Management
- Control cambios
- versionamiento

# Métricas
- Lead Time
- Deployment Frequency
- Change Failure Rate
- MTTR

# Enfoque Nexera
- Implementación gradual
- Automatización progresiva
- Quick wins
- Evitar sobreingeniería
"""
        ,
        "sources":[
            "data/private/knowledge/devops_experience.md",
            "data/private/knowledge/qa_experience.md",
            "data/private/knowledge/francisco_decisions.md"
        ]
    }



def print_result(result):

    print("\nAgente:\n")

    print(
        result["response"]
    )

    print("\nFuentes:")

    for source in result["sources"]:

        print("-",source)

    print()



while True:

    q=input("Tú: ")


    if q.lower()=="salir":
        break


    if q.lower()=="/memory":

        print(
            load()
        )

        continue


    if q.lower()=="/clear":

        save({})

        print(
            "Memoria limpiada"
        )

        continue


    intent=detect_intent(q)

    update(
        "intent",
        intent
    )


    lower=q.lower()


    if "pmo" in lower:

        update(
            "topic",
            "PMO"
        )


    if "qa" in lower:

        update(
            "topic",
            "QA"
        )


    if "devops" in lower:

        update(
            "topic",
            "DevOps"
        )


    if intent=="services":

        result=services_response()


    elif intent=="tools":

        result=tools_response()


    elif (
        "qa" in lower
        and
        "pmo" in lower
    ):

        result=director(q)


    elif any(
        x in lower
        for x in [
            "qa",
            "devops",
            "pipeline",
            "release",
            "arquitectura"
        ]
    ):

        result=technical(q)


    else:

        result=strategist(q)


    print_result(
        result
    )

