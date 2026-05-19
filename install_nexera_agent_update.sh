#!/bin/bash
set -e

echo "Instalando actualización Nexera AI Agent..."

if [ ! -d "agents/coordinator/src" ]; then
  echo "ERROR: ejecuta este script desde la raíz del proyecto francisco-ai-agent"
  exit 1
fi

cp nexera_agent_update/coordinator_main.py agents/coordinator/src/main.py
cp nexera_agent_update/technical_main.py agents/technical/src/main.py

echo "Validando instalación..."
grep -n "controlled_nexera_ai_diagram_response" agents/coordinator/src/main.py
grep -n "def route" agents/coordinator/src/main.py
grep -n "DIAGRAMAS" agents/technical/src/main.py

echo "OK. Archivos instalados correctamente."
