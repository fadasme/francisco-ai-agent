from agents.technical.src.main import handle as technical
from agents.strategist.src.main import handle as strategist


def handle(query):

    strat = strategist(query)
    tech = technical(query)

    response = f"""
# Resumen ejecutivo
Implementar QA dentro de una PMO clínica requiere combinar gobierno de proyectos, foco en proyectos activos, calidad temprana, automatización progresiva y métricas de seguimiento.

# Modelo recomendado
- PMO habilitante tipo Value Management Office.
- QA integrado desde etapas tempranas.
- Gobierno liviano con KPIs.
- Automatización gradual.
- Roadmap con quick wins.

# Fases
1. Levantamiento de proyectos activos.
2. Diagnóstico de calidad y madurez QA/DevOps.
3. Definición del modelo operativo PMO + QA.
4. Priorización de quick wins.
5. Implementación de KPIs y tableros.
6. Roadmap de escalamiento.

# Capacidades técnicas a integrar
- QA funcional.
- Automatización progresiva.
- Release Management.
- Jenkins.
- Sonarqube.
- DORA Metrics.

# Riesgos
- Sobreingeniería.
- Falta de foco en valor de negocio.
- Automatizar sin criterio.
- KPIs mal definidos.
- Resistencia al cambio.

# Próximos pasos
1. Definir cartera de proyectos activos.
2. Levantar situación actual QA/DevOps.
3. Identificar quick wins.
4. Diseñar modelo de gobierno.
5. Definir roadmap PMO + QA.
"""

    sources = list(
        dict.fromkeys(
            strat["sources"] + tech["sources"]
        )
    )

    return {
        "response": response,
        "sources": sources
    }
