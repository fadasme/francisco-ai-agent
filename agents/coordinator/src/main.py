from agents.technical.src.main import handle as technical
from agents.strategist.src.main import handle as strategist
from agents.director.src.main import handle as director

from agents.shared.session_memory import update, load, save
from agents.shared.health import check


def detect_domain(q):
    lower = q.lower()

    if "devops" in lower:
        return "DevOps"
    if "qa" in lower or "calidad" in lower or "testing" in lower:
        return "QA"
    if "pmo" in lower or "value management" in lower or "vmo" in lower:
        return "PMO"
    if "release" in lower or "liberacion" in lower or "liberación" in lower:
        return "Release Management"
    if "assessment" in lower:
        return "Assessment"
    if any(x in lower for x in ["ia", "ai", "agente", "agentes", "ollama", "openclaw", "llm", "rag"]):
        return "IA y Agentes"
    return ""


def detect_intent(q):
    lower = q.lower().strip()

    if lower in ["hola", "buenas", "buenos días", "buenos dias", "buenas tardes", "buenas noches"]:
        return "smalltalk"

    if any(x in lower for x in ["diagrama", "diagrama mermaid", "arquitectura", "flujo", "roadmap visual", "dibuja", "grafico", "gráfico", "haz un esquema", "esquema visual", "mapa visual"]):
        return "diagram"

    if any(x in lower for x in ["caso de prueba", "casos de prueba", "prueba funcional", "pruebas funcionales", "prueba unitaria", "pruebas unitarias", "test case", "unit test", "caso unitario", "criterios de aceptación", "criterios de aceptacion"]):
        return "test_case"

    if any(x in lower for x in ["herramienta", "herramientas", "stack", "tecnología", "tecnologias"]):
        return "tools"

    if any(x in lower for x in ["experiencia", "casos", "clientes", "proyectos"]):
        return "experience"

    if any(x in lower for x in ["servicio", "servicios", "ofrece", "implementa"]):
        if detect_domain(q):
            return "implementation"
        return "services"

    return "implementation"


def detect_depth(q):
    lower = q.lower()
    if any(x in lower for x in ["detalle", "detallado", "explicame", "explícame", "completo", "roadmap", "plan", "paso a paso", "necesito saber", "de que se trata", "de qué se trata", "qué incluye", "que incluye"]):
        return "deep"
    return "normal"


def needs_clarification(q):
    lower = q.lower().strip()
    domain = detect_domain(q)
    intent = detect_intent(q)

    if domain:
        return False

    if intent in ["diagram", "test_case", "services", "smalltalk"]:
        return False

    memory = load()
    if memory.get("topic", ""):
        return False

    ambiguous_patterns = [
        "cuánto recurso", "cuanto recurso", "cuantos recursos", "cuántos recursos",
        "que recursos", "qué recursos", "cuanto demora", "cuánto demora",
        "cuanto tarda", "cuánto tarda", "cuanto tiempo", "cuánto tiempo",
        "cuanto cuesta", "cuánto cuesta", "como funciona", "cómo funciona",
        "como se implementa", "cómo se implementa", "que necesito", "qué necesito",
        "que etapas", "qué etapas", "cuantas personas", "cuántas personas",
        "cuanto equipo", "cuánto equipo"
    ]

    for pattern in ambiguous_patterns:
        if pattern in lower:
            return True

    return len(lower.split()) <= 4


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
""",
        "sources": []
    }


def smalltalk_response():
    return {
        "response": """
Hola Nexera.

Estoy operativo.

Puedes preguntarme sobre:

- Servicios Nexera
- PMO
- QA
- DevOps
- Release Management
- herramientas
- experiencias
- implementaciones
- diagramas Mermaid
- generación de casos de prueba funcionales o unitarios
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
- Generación de casos de prueba funcionales y unitarios
- Diagramas técnicos y flujos en Mermaid

# Enfoque

- implementación gradual
- quick wins
- foco negocio
- bajo costo inicial
- evitar sobreingeniería
- automatización progresiva
""",
        "sources": ["data/private/knowledge/services.md"]
    }


def controlled_devops_response():
    return {
        "response": """
# Servicio DevOps Nexera

## Qué es

Servicio orientado a implementar prácticas DevOps, automatización, CI/CD, Release Management y mejora continua.

El foco no es solo instalar herramientas. El objetivo es mejorar la forma en que los equipos construyen, prueban, liberan y operan software, reduciendo trabajo manual y aumentando trazabilidad.

## Qué incluye

- Assessment DevOps
- CI/CD
- Release Management
- Journey to Cloud
- Observabilidad
- Automatización progresiva
- Integración QA + DevOps
- Métricas DORA

## Herramientas y prácticas

- Jenkins
- Azure DevOps
- GitHub Actions
- Sonarqube
- Git
- Jira
- Lead Time
- Deployment Frequency
- Change Failure Rate
- MTTR

## Beneficios

- Menor trabajo manual
- Mayor trazabilidad
- Despliegues más controlados
- Mejor visibilidad del proceso
- Reducción de riesgos en liberaciones
- Implementación gradual con quick wins

## Enfoque Nexera

- implementación real
- automatización gradual
- foco negocio
- evitar sobreingeniería
- bajo costo inicial
- mantenibilidad

## Experiencia relacionada

- Banco Pichincha: Journey to Cloud, coordinación técnica, prácticas DevOps y automatización.
- Workmate: buenas prácticas de pipelines, automatización SaaS e infraestructura.
- OnnetFibra: Assessment DevOps, Release Management y equipo QA.
""",
        "sources": [
            "data/private/knowledge/services/devops.md",
            "data/private/knowledge/devops_experience.md",
            "data/private/knowledge/cases/banco_pichincha.md",
            "data/private/knowledge/cases/workmate.md",
            "data/private/knowledge/cases/onnetfibra.md"
        ]
    }


def diagram_response(body, sources=None):
    return {
        "response": body,
        "sources": sources or []
    }


def controlled_nexera_ai_diagram_response():
    return diagram_response("""
# Diagrama

```mermaid
flowchart TD

    U[Usuario] --> UI[App Web Streamlit]
    UI --> C[Coordinator Agent]

    C --> S[Strategist Agent]
    C --> T[Technical Agent]
    C --> D[Director Agent]

    S --> R[RAG Service]
    T --> R
    D --> R

    R --> V[(Chroma Vector DB)]
    R --> K[Base de Conocimiento]

    K --> KS[Servicios Nexera]
    K --> KC[Casos y Experiencia]
    K --> KP[Propuestas y Cotizaciones]
    K --> KM[Metodologías]

    C --> M[Session Memory]
    C --> H[Health Diagnostics]

    S --> O[Respuesta Ejecutiva]
    T --> O[Respuesta Técnica]
    D --> O[Respuesta Sintetizada]

    O --> UI
```
""")


def controlled_qa_diagram_response():
    return diagram_response("""
# Diagrama

```mermaid
flowchart TD

    R[Requerimientos] --> A[Análisis QA]
    A --> E[Estrategia de Pruebas]

    E --> F[Pruebas Funcionales]
    E --> N[Pruebas No Funcionales]
    E --> AU[Automatización QA]

    F --> CP[Casos de Prueba]
    CP --> EM[Ejecución Manual]

    AU --> AUTO[Scripts Automatizados]
    AUTO --> TOOLS[Selenium / Playwright]

    TOOLS --> CI[Pipeline CI/CD]
    CI --> SQ[Sonarqube]
    CI --> REP[Reportes QA]

    EM --> DEF[Gestión de Defectos]
    REP --> DASH[Dashboard de Calidad]
    DEF --> DASH

    DASH --> GONOGO[Go / No Go]
    GONOGO --> REL[Release]
```
""", ["data/private/knowledge/services/qa.md", "data/private/knowledge/qa_experience.md"])


def controlled_devops_diagram_response():
    return diagram_response("""
# Diagrama

```mermaid
flowchart TD

    DEV[Desarrollo] --> GIT[Repositorio Git]
    GIT --> CI[Pipeline CI/CD]

    CI --> BUILD[Build]
    BUILD --> TEST[Pruebas Automatizadas]
    TEST --> SQ[Sonarqube]

    SQ --> ART[Artefacto / Paquete]
    ART --> DEPLOY[Despliegue]

    DEPLOY --> QA[Ambiente QA]
    DEPLOY --> UAT[Ambiente UAT]
    DEPLOY --> PROD[Producción]

    PROD --> OBS[Observabilidad]
    OBS --> MET[DORA Metrics]

    MET --> LT[Lead Time]
    MET --> DF[Deployment Frequency]
    MET --> CFR[Change Failure Rate]
    MET --> MTTR[MTTR]

    OBS --> IMP[Mejora Continua]
    IMP --> DEV
```
""", ["data/private/knowledge/services/devops.md", "data/private/knowledge/devops_experience.md"])


def controlled_pmo_diagram_response():
    return diagram_response("""
# Diagrama

```mermaid
flowchart TD

    INI[Iniciativas / Proyectos] --> LEV[Levantamiento]
    LEV --> DIAG[Diagnóstico]
    DIAG --> PRI[Priorización]

    PRI --> GOV[Modelo de Gobierno]
    GOV --> RACI[Matriz RACI]
    GOV --> COM[Comités y Seguimiento]

    PRI --> ROAD[Roadmap]
    ROAD --> KPI[KPIs]
    KPI --> DASH[Dashboard Ejecutivo]

    DASH --> DEC[Toma de Decisiones]
    DEC --> VAL[Gestión de Valor]
    VAL --> MEJ[Mejora Continua]

    MEJ --> INI
```
""", ["data/private/knowledge/services/pmo.md", "data/private/knowledge/pmo_methodology.md"])


def controlled_release_diagram_response():
    return diagram_response("""
# Diagrama

```mermaid
flowchart TD

    CAM[Solicitud de Cambio] --> EVAL[Evaluación]
    EVAL --> PLAN[Planificación Release]

    PLAN --> CAL[Calendario de Releases]
    CAL --> COOR[Coordinación Equipos]

    COOR --> PRE[Preparación Despliegue]
    PRE --> VAL[Validaciones QA / Negocio]
    VAL --> GONOGO[Go / No Go]

    GONOGO --> DEP[Despliegue]
    DEP --> MON[Monitoreo Post Release]
    MON --> INC[Gestión Incidentes]

    INC --> RETRO[Lecciones Aprendidas]
    RETRO --> CAL
```
""", ["data/private/knowledge/services/release_management.md"])


def controlled_ai_agents_diagram_response():
    return diagram_response("""
# Diagrama

```mermaid
flowchart TD

    U[Usuario] --> UI[Interfaz Web / Terminal]
    UI --> C[Coordinator Agent]

    C --> INT[Detección de Intención]
    INT --> STR[Strategist Agent]
    INT --> TEC[Technical Agent]
    INT --> DIR[Director Agent]

    STR --> RAG[RAG Service]
    TEC --> RAG
    DIR --> RAG

    RAG --> CH[(Chroma Vector DB)]
    CH --> DOCS[Documentos / Knowledge Base]

    DOCS --> SERV[Servicios]
    DOCS --> CASES[Casos]
    DOCS --> EXP[Experiencia]
    DOCS --> PROP[Propuestas]

    C --> MEM[Session Memory]
    C --> HEALTH[Health Check]

    STR --> RESP[Respuesta]
    TEC --> RESP
    DIR --> RESP

    RESP --> UI
```
""", ["data/private/knowledge/services/ai_agents.md"])


def controlled_general_services_diagram_response():
    return diagram_response("""
# Diagrama

```mermaid
flowchart TD

    NX[Nexera] --> PMO[PMO / Value Management Office]
    NX --> QA[QA y Calidad]
    NX --> DEV[DevOps y CI/CD]
    NX --> REL[Release Management]
    NX --> IA[IA y Agentes]
    NX --> AUTO[Automatización]

    PMO --> PMO1[Gobierno]
    PMO --> PMO2[Roadmaps]
    PMO --> PMO3[KPIs]

    QA --> QA1[Testing Funcional]
    QA --> QA2[Testing No Funcional]
    QA --> QA3[Automatización QA]

    DEV --> DEV1[Assessment DevOps]
    DEV --> DEV2[CI/CD]
    DEV --> DEV3[Observabilidad]

    REL --> REL1[Calendario Releases]
    REL --> REL2[Go / No Go]
    REL --> REL3[Post Release]

    IA --> IA1[RAG]
    IA --> IA2[Agentes]
    IA --> IA3[Ollama / OpenClaw]

    AUTO --> A1[Quick Wins]
    AUTO --> A2[Procesos]
    AUTO --> A3[Mejora Continua]
```
""", ["data/private/knowledge/services.md"])


def update_topic_from_query(q):
    domain = detect_domain(q)
    if domain:
        update("topic", domain)


def build_domain_query(q, domain, depth):
    return f"""
Dominio:
{domain}

Nivel de profundidad:
{depth}

Pregunta:
{q}

Instrucciones:
- Responder sobre el dominio indicado.
- No responder catálogo general de servicios salvo que el usuario pregunte por todos los servicios.
- Usar el conocimiento específico del dominio.
- Explicar qué es, qué incluye, herramientas, beneficios, experiencia y enfoque cuando aplique.
- No inventar información no documentada.
"""


def build_test_case_query(q):
    return f"""
Tipo de tarea:
Generación de caso de prueba

Consulta:
{q}

Instrucciones:
- Si el usuario solo pregunta si se puede generar un caso de prueba, responder que sí y pedir datos mínimos.
- Si el usuario entrega un problema concreto, generar el caso de prueba.
- Si el usuario pide prueba funcional, generar caso funcional.
- Si el usuario pide prueba unitaria, generar caso unitario.
- Si no especifica tipo, pedir si lo quiere funcional o unitario.
- No inventar reglas de negocio no entregadas.
- Incluir precondiciones, datos de prueba, pasos, resultado esperado, criterios de aceptación y casos borde cuando corresponda.
"""


def build_diagram_query(q):
    return f"""
Tipo de tarea:
Generación de diagrama Mermaid

Consulta:
{q}

Instrucciones:
- Generar código Mermaid.
- Usar flowchart TD salvo que el usuario pida otro tipo.
- Usar subgraph cuando ayude a ordenar.
- Usar nombres claros y ejecutivos.
- No agregar explicación fuera del diagrama salvo que el usuario lo pida.
"""


def route(q):
    if needs_clarification(q):
        return clarification_response()

    intent = detect_intent(q)
    depth = detect_depth(q)
    domain = detect_domain(q)

    update("intent", intent)
    update("depth", depth)
    update_topic_from_query(q)

    lower = q.lower()

    if intent == "smalltalk":
        return smalltalk_response()

    if intent == "diagram":
        if domain == "QA":
            return controlled_qa_diagram_response()
        if domain == "DevOps":
            return controlled_devops_diagram_response()
        if domain == "PMO":
            return controlled_pmo_diagram_response()
        if domain == "Release Management":
            return controlled_release_diagram_response()
        if domain == "IA y Agentes":
            return controlled_ai_agents_diagram_response()
        if "nexera" in lower and any(x in lower for x in ["ai", "ia", "agente", "agentes", "arquitectura"]):
            return controlled_nexera_ai_diagram_response()
        return controlled_general_services_diagram_response()

    if intent == "test_case":
        return technical(build_test_case_query(q))

    if intent == "services" and depth == "normal":
        return controlled_services_response()

    if domain == "DevOps" and any(x in lower for x in ["de qué se trata", "de que se trata", "qué es", "que es", "servicio devops"]):
        return controlled_devops_response()

    if domain:
        contextual_query = build_domain_query(q, domain, depth)
        if domain in ["QA", "DevOps", "Release Management", "Assessment", "IA y Agentes"]:
            return technical(contextual_query)
        return strategist(contextual_query)

    if intent == "services":
        return strategist(q)
    if intent == "tools":
        return technical(q)
    if intent == "experience":
        return strategist(q)
    if "qa" in lower and "pmo" in lower:
        return director(q)

    memory = load()
    topic = memory.get("topic", "")

    if topic:
        contextual_query = f"""
Contexto activo:
{topic}

Pregunta:
{q}
"""
        if topic in ["QA", "DevOps", "Release Management", "Assessment", "IA y Agentes"]:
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
