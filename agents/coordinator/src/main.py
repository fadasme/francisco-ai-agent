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
            "experiencias",
            "proyecto",
            "proyectos",
            "casos",
            "clientes"
        ]
    ):
        return "experience"


    return "implementation"



def services_response():

    return {
        "response": """
# Servicios Nexera

- PMO y Value Management Office
- QA funcional y calidad de software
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
""",
        "sources":[
            "data/private/knowledge/pmo_methodology.md",
            "data/private/knowledge/devops_experience.md",
            "data/private/knowledge/qa_experience.md"
        ]
    }



def tools_response():

    return {
        "response": """
# Stack DevOps Nexera

# CI/CD
- Jenkins
- Azure DevOps
- GitHub Actions

# Calidad
- Sonarqube
- QA integrado DevOps
- Automatización funcional

# Repositorios
- Git
- Azure Repos
- GitHub

# Métricas
- Lead Time
- Deployment Frequency
- Change Failure Rate
- MTTR
""",
        "sources":[
            "data/private/knowledge/devops_experience.md"
        ]
    }



def experience_response():

    return {
        "response": """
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

# Capacidades transversales
- PMO
- QA
- DevOps
- Gobierno
- Automatización
- Mejora continua
""",
        "sources":[
            "data/private/knowledge/devops_experience.md",
            "data/private/profile/francisco_profile.md"
        ]
    }



def print_result(result):

    print("\nAgente:\n")
    print(result["response"])

    print("\nFuentes:")

    for source in result["sources"]:
        print("-",source)

    print()



while True:

    q=input("Tú: ")


    if q.lower()=="salir":
        break


    if q.lower()=="/memory":

        print(load())
        continue


    if q.lower()=="/clear":

        save({})
        print("Memoria limpiada")
        continue


    intent=detect_intent(q)

    update(
        "intent",
        intent
    )


    lower=q.lower()


    if "pmo" in lower:
        update("topic","PMO")

    if "qa" in lower:
        update("topic","QA")

    if "devops" in lower:
        update("topic","DevOps")


    if intent=="services":

        result=services_response()

    elif intent=="tools":

        result=tools_response()

    elif intent=="experience":

        result=experience_response()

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
            "release"
        ]
    ):

        result=technical(q)

    else:

        result=strategist(q)


    print_result(
        result
    )

