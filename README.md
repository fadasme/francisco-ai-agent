# Francisco AI Agent

Ecosistema local de agentes IA para representar el estilo profesional y técnico de Francisco Adasme.

## Objetivo

Construir un sistema modular de agentes especializado por responsabilidad:

- estrategia
- arquitectura
- calidad
- DevOps
- implementación técnica
- consolidación ejecutiva
- enrutamiento de consultas

La idea central es separar responsabilidades para evitar que un solo agente concentre demasiadas decisiones.

## Qué incluye

- coordinador de intención y enrutamiento
- agente director para síntesis ejecutiva
- agentes especializados por dominio
- memoria de sesión local
- recuperación de contexto con RAG
- interfaz web con Streamlit
- runner de regresión y demo de agentes

## Estructura de agentes

### `coordinator`

Detecta la intención del usuario y enruta la consulta al agente correcto.

Responsabilidades:

- clasificar intención
- identificar dominio
- decidir si la consulta va a un agente especializado
- mantener memoria de contexto
- exponer diagnósticos básicos del sistema

### `director`

Consolida las salidas de varios agentes y entrega una respuesta ejecutiva.

Responsabilidades:

- combinar estrategia, arquitectura, calidad, operación e implementación
- sintetizar una postura final
- unir fuentes relevantes

### `strategist`

Define foco, secuencia y prioridades.

Responsabilidades:

- priorización
- gobierno TI
- roadmap de alto nivel
- experiencia consultiva
- transformación tecnológica

No debe entrar en detalle técnico fino salvo para marcar dependencias o prioridades.

### `architect`

Diseña la solución.

Responsabilidades:

- arquitectura de soluciones
- componentes
- integración entre sistemas
- patrones de diseño
- tradeoffs
- escalabilidad

### `qa`

Valida calidad.

Responsabilidades:

- estrategia de pruebas
- casos de prueba funcionales
- casos de prueba unitarios
- criterios de aceptación
- cobertura
- riesgos de calidad
- automatización QA

### `devops`

Valida entrega y operación.

Responsabilidades:

- CI/CD
- pipelines
- releases
- despliegues
- observabilidad
- infraestructura
- rollback

### `technical`

Se enfoca en ejecución práctica.

Responsabilidades:

- implementación concreta
- pasos de desarrollo
- ajustes puntuales de solución
- integración práctica
- diagramas Mermaid
- generación de casos de prueba cuando se piden

No debe cargar con el peso principal de QA, DevOps o arquitectura.

### `frontend`

Se enfoca en la parte visual e interactiva del desarrollo.

Responsabilidades:

- interfaces de usuario
- componentes visuales
- formularios
- estado de interfaz
- responsividad
- accesibilidad
- experiencia de usuario

### `backend`

Se enfoca en la lógica del servidor y los contratos de datos.

Responsabilidades:

- APIs
- FastAPI
- lógica de negocio
- modelos de datos
- validación
- integración con servicios
- persistencia

## Enrutamiento

El `coordinator` usa reglas simples de intención para decidir a qué agente enviar la consulta.

Mapeo general:

- arquitectura -> `architect`
- calidad / pruebas -> `qa`
- DevOps / CI/CD / despliegues -> `devops`
- estrategia / roadmap / priorización -> `strategist`
- implementación práctica -> `technical`
- frontend / UI -> `frontend`
- backend / API -> `backend`
- síntesis ejecutiva -> `director`
- consultas mixtas o de revisión completa -> `director`

## Flujo recomendado

1. El usuario escribe una pregunta.
2. `coordinator` detecta intención y dominio.
3. Si corresponde, enruta a un agente especializado.
4. `director` puede consolidar varias visiones cuando hace falta una respuesta más completa.

## Principios de diseño

- un agente, una responsabilidad principal
- evitar solapamientos innecesarios
- priorizar respuestas útiles y accionables
- no mezclar estrategia, arquitectura, QA y DevOps en el mismo rol
- mantener el sistema fácil de testear

## Uso rápido

Ejecutar el coordinador:

```bash
python -m agents.coordinator.src.main
```

Ejecutar la interfaz web:

```bash
streamlit run web/app.py
```

Ejecutar el comunicador:

```bash
python -m agents.communicator.src.main
```

## Pruebas

```bash
python -m unittest discover -s tests -v
```

### Regresión funcional de agentes

También puedes correr el runner de regresión para ver cómo se comportan los agentes con consultas de ejemplo:

```bash
python scripts/tests/run_regression.py
```

Para ver una demo más visual de cada agente respondiendo una consulta de ejemplo:

```bash
python scripts/tests/run_agents_demo.py
```

Casos útiles para probar manualmente:

- `Necesito arquitectura para integrar sistemas`
- `Necesito frontend para la pantalla de login`
- `Necesito backend para una API de login`
- `Necesito QA para esta solución`
- `Necesito DevOps para CI/CD y despliegue`
- `Necesito una revisión completa de la solución`
- `¿Cómo estructuro una PMO?`
- `Necesito un diagrama Mermaid de la arquitectura`

## Notas

- El proyecto usa RAG con conocimiento local.
- El conocimiento, prompts y documentos cargados viven dentro del repositorio.
- La separación de agentes se hizo para reducir mezcla de responsabilidades y mejorar mantenibilidad.
- La interfaz Streamlit ejecuta el coordinador en un proceso aislado para preservar el estado de conversación.
- El sistema espera un entorno con el runtime y dependencias de LangChain/Ollama disponibles localmente.
