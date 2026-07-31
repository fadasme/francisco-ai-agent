from agents.architect.src.main import handle as architect
from agents.devops.src.main import handle as devops
from agents.qa.src.main import handle as qa
from agents.strategist.src.main import handle as strategist
from agents.technical.src.main import handle as technical


def handle(query):

    strat = strategist(query)
    arch = architect(query)
    quality = qa(query)
    ops = devops(query)
    tech = technical(query)

    response = f"""
# Resumen ejecutivo
{strat["response"].strip()}

# Arquitectura
{arch["response"].strip()}

# Calidad
{quality["response"].strip()}

# Operación
{ops["response"].strip()}

# Implementación técnica
{tech["response"].strip()}
"""

    sources = list(
        dict.fromkeys(
            strat["sources"] + arch["sources"] + quality["sources"] + ops["sources"] + tech["sources"]
        )
    )

    return {
        "response": response,
        "sources": sources
    }
