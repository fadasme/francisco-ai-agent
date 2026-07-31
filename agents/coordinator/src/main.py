from pathlib import Path
import re

from agents.architect.src.main import handle as architect
from agents.backend.src.main import handle as backend
from agents.frontend.src.main import handle as frontend
from agents.devops.src.main import handle as devops
from agents.qa.src.main import handle as qa
from agents.technical.src.main import handle as technical
from agents.strategist.src.main import handle as strategist
from agents.director.src.main import handle as director
from agents.shared.session_memory import update, load, save
from agents.shared.health import check

UPLOAD_DIR = Path("data/private/knowledge/uploads")


def has_any(text, items):
    return any(x in text for x in items)


def has_ui_term(text):
    return re.search(r"\bui\b", text) is not None


def detect_domain(q):
    lower = q.lower()
    if "arquitect" in lower or "architecture" in lower:
        return "Architecture"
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
    if "frontend" in lower or has_ui_term(lower) or "interfaz" in lower or "pantalla" in lower:
        return "Frontend"
    if "backend" in lower or "api" in lower or "endpoint" in lower or "endpoints" in lower:
        return "Backend"
    if has_any(lower, ["ia", "ai", "agente", "agentes", "ollama", "openclaw", "llm", "rag"]):
        return "IA y Agentes"
    return ""


def detect_intent(q):
    lower = q.lower().strip()

    if lower in ["hola", "buenas", "buenos días", "buenos dias", "buenas tardes", "buenas noches"]:
        return "smalltalk"

    if has_any(lower, [
        "resume el documento", "resumir documento", "qué contiene el documento",
        "que contiene el documento", "analiza documento", "analizar documento",
        "documento cargado", "documento subido", "último documento", "ultimo documento"
    ]):
        return "document_query"

    if has_any(lower, [
        "diagrama", "diagrama mermaid", "mermaid", "grafico", "gráfico",
        "haz un esquema", "esquema visual", "mapa visual", "flujo visual",
        "dibuja", "dibujame", "representa visualmente"
    ]):
        return "diagram"

    if has_any(lower, ["arquitectura", "patrones", "integración", "componentes", "tradeoffs"]):
        return "architecture"

    if has_any(lower, ["frontend", "interfaz", "pantalla", "pantallas", "react", "streamlit"]) or has_ui_term(lower):
        return "frontend"

    if has_any(lower, ["backend", "api", "apis", "endpoint", "endpoints", "fastapi", "persistencia"]):
        return "backend"

    if has_any(lower, ["qa", "calidad", "testing", "pruebas", "cobertura", "automatización qa"]):
        return "qa"

    if has_any(lower, ["devops", "ci/cd", "pipeline", "pipelines", "release", "despliegue", "observabilidad"]):
        return "devops"

    if has_any(lower, [
        "caso de prueba", "casos de prueba", "prueba funcional", "pruebas funcionales",
        "prueba unitaria", "pruebas unitarias", "test case", "unit test",
        "caso unitario", "criterios de aceptación", "criterios de aceptacion"
    ]):
        return "test_case"

    if has_any(lower, [
        "revisión completa", "revision completa", "visión completa", "vision completa",
        "revisión de la solución", "revision de la solución", "revision de la solucion",
        "análisis completo", "analisis completo", "evaluación completa", "evaluacion completa"
    ]):
        return "director"

    if has_any(lower, ["herramienta", "herramientas", "stack", "tecnología", "tecnologias"]):
        return "tools"

    if has_any(lower, ["experiencia", "casos", "clientes", "proyectos"]):
        return "experience"

    if has_any(lower, ["servicio", "servicios", "ofrece", "implementa"]):
        if detect_domain(q):
            return "implementation"
        return "services"

    return "implementation"


def detect_depth(q):
    lower = q.lower()
    if has_any(lower, [
        "detalle", "detallado", "explicame", "explícame", "completo", "roadmap",
        "plan", "paso a paso", "necesito saber", "de que se trata",
        "de qué se trata", "qué incluye", "que incluye"
    ]):
        return "deep"
    return "normal"


def needs_clarification(q):
    lower = q.lower().strip()
    intent = detect_intent(q)

    if detect_domain(q):
        return False
    if intent in ["diagram", "test_case", "services", "smalltalk", "document_query"]:
        return False
    if load().get("topic", ""):
        return False

    ambiguous = [
        "cuánto recurso", "cuanto recurso", "cuantos recursos", "cuántos recursos",
        "que recursos", "qué recursos", "cuanto demora", "cuánto demora",
        "cuanto tarda", "cuánto tarda", "cuanto tiempo", "cuánto tiempo",
        "cuanto cuesta", "cuánto cuesta", "como funciona", "cómo funciona",
        "como se implementa", "cómo se implementa", "que necesito", "qué necesito",
        "que etapas", "qué etapas", "cuantas personas", "cuántas personas",
        "cuanto equipo", "cuánto equipo"
    ]

    if has_any(lower, ambiguous):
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
7. Arquitectura
8. Frontend
9. Backend
""",
        "sources": []
    }


def smalltalk_response():
    return {
        "response": """
Hola Nexera.

Estoy operativo.

Puedes preguntarme sobre servicios, documentos cargados, diagramas, arquitectura, frontend, backend, casos de prueba, PMO, QA, DevOps, Release Management e IA.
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
- Arquitectura de soluciones
- Frontend y UI
- Backend y APIs
- DevOps y CI/CD
- Release Management
- Automatización
- Gobierno TI
- Roadmaps tecnológicos
- IA y Agentes
- Generación de casos de prueba funcionales y unitarios
- Diagramas técnicos y flujos en Mermaid
- Análisis de documentos cargados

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
- Implementación gradual con quick wins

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


def controlled_architecture_response():
    return {
        "response": """
# Servicio Arquitectura Nexera

## Qué es

Servicio orientado a diseñar soluciones técnicas con foco en integración, mantenibilidad, escalabilidad y evolución progresiva.

## Qué incluye

- Definición de componentes
- Integración entre sistemas
- Evaluación de tradeoffs
- Patrones de diseño
- Decisiones de escalabilidad

## Enfoque Nexera

- diseño pragmático
- bajo acoplamiento
- claridad de límites
- evolución incremental
- evitar sobreingeniería
""",
        "sources": [
            "data/private/knowledge/services.md",
            "data/private/knowledge/services/ai_agents.md"
        ]
    }


def controlled_qa_response():
    return {
        "response": """
# Servicio QA Nexera

## Qué es

Servicio orientado a validar calidad funcional y técnica con foco en cobertura, riesgos y automatización progresiva.

## Qué incluye

- Estrategia de pruebas
- Casos de prueba funcionales
- Casos de prueba unitarios
- Criterios de aceptación
- Automatización QA
- Riesgos de calidad

## Enfoque Nexera

- calidad temprana
- validación práctica
- cobertura útil
- automatización progresiva
- foco en valor de negocio
""",
        "sources": [
            "data/private/knowledge/services/qa.md",
            "data/private/knowledge/qa_experience.md",
            "data/private/knowledge/cases/onnetfibra.md"
        ]
    }


def diagram_response(body, sources=None):
    return {"response": body, "sources": sources or []}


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
    K --> KU[Uploads / Documentos Cargados]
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
    DOCS --> UP[Uploads]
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


def extract_document_name(q):
    lower = q.lower()

    if not UPLOAD_DIR.exists():
        return None

    files = sorted(
        UPLOAD_DIR.glob("*.md"),
        key=lambda p: p.stat().st_mtime,
        reverse=True
    )

    for file in files:
        if file.stem.lower() in lower:
            return file

    tokens = q.replace("?", " ").replace(",", " ").split()

    for token in tokens:
        token = token.strip().lower()

        if not token:
            continue

        for file in files:
            if token in file.stem.lower():
                return file

    if has_any(lower, ["último documento", "ultimo documento", "documento cargado", "documento subido"]):
        if files:
            return files[0]

    return None


def read_document_content(file):
    try:
        return file.read_text(encoding="utf8")
    except Exception:
        return ""


def clean_document_text(text):
    text = text.replace("# Documento", "")
    text = text.replace("# Contenido", "")
    text = text.replace("# Metadata", "\n# Metadata")
    return text.strip()


def simple_document_summary(text):
    cleaned = clean_document_text(text)

    if not cleaned:
        return ""

    body = cleaned.split("# Metadata")[0].strip()
    body = body.replace("\n", " ")
    words = body.split()

    return " ".join(words[:260])


def controlled_document_summary_response(q):
    file = extract_document_name(q)

    if not file:
        return {
            "response": """
# Documento no encontrado

No encontré un documento cargado que coincida con la consulta.

Puedes revisar los documentos disponibles con:

```bash
ls data/private/knowledge/uploads
```
""",
            "sources": []
        }

    text = read_document_content(file)
    summary = simple_document_summary(text)

    if not summary:
        return {
            "response": f"""
# Documento encontrado

Archivo:

{file}

No tiene contenido suficiente extraído para generar un resumen.

Posibles causas:
- PDF escaneado
- extracción de texto vacía
- requiere OCR
""",
            "sources": [str(file)]
        }

    return {
        "response": f"""
# Resumen del documento

## Documento

{file.name}

## Resumen ejecutivo

{summary}

## Observación

Este resumen fue generado directamente desde el archivo cargado en uploads, sin pasar por RAG ni por servicios Nexera.
""",
        "sources": [str(file)]
    }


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

    if intent == "document_query":
        return controlled_document_summary_response(q)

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
        if "nexera" in lower and has_any(lower, ["ai", "ia", "agente", "agentes", "arquitectura"]):
            return controlled_nexera_ai_diagram_response()
        return controlled_general_services_diagram_response()

    if intent == "test_case":
        return technical(build_test_case_query(q))

    if intent == "director":
        return director(q)

    if intent == "services" and depth == "normal":
        if domain == "Frontend":
            return frontend(q)
        if domain == "Backend":
            return backend(q)
        if domain == "Architecture":
            return controlled_architecture_response()
        if domain == "QA":
            return controlled_qa_response()
        if domain == "DevOps":
            return controlled_devops_response()
        return controlled_services_response()

    if domain == "DevOps" and has_any(lower, ["de qué se trata", "de que se trata", "qué es", "que es", "servicio devops"]):
        return controlled_devops_response()

    if domain == "Frontend" and has_any(lower, ["de qué se trata", "de que se trata", "qué es", "que es", "servicio frontend"]):
        return frontend(q)

    if domain == "Backend" and has_any(lower, ["de qué se trata", "de que se trata", "qué es", "que es", "servicio backend"]):
        return backend(q)

    if domain == "Architecture" and has_any(lower, ["de qué se trata", "de que se trata", "qué es", "que es", "servicio arquitectura"]):
        return controlled_architecture_response()

    if domain == "QA" and has_any(lower, ["de qué se trata", "de que se trata", "qué es", "que es", "servicio qa"]):
        return controlled_qa_response()

    if domain:
        contextual_query = build_domain_query(q, domain, depth)

        if domain == "Frontend":
            return frontend(contextual_query)

        if domain == "Backend":
            return backend(contextual_query)

        if domain == "Architecture":
            return architect(contextual_query)

        if domain == "QA":
            return qa(contextual_query)

        if domain == "DevOps":
            return devops(contextual_query)

        if domain in ["Release Management", "Assessment", "IA y Agentes"]:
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

    topic = load().get("topic", "")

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
