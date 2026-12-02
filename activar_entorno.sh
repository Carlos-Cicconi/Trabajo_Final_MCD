#!/bin/bash
# Script rápido para activar el entorno virtual del proyecto
PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")" && pwd)"
source "$PROJECT_DIR/venv_tesis/bin/activate"
cd "$PROJECT_DIR"
echo "✅ Entorno activado. Estás en: $(pwd)"
echo "   Python: $(python --version)"
echo "   Para desactivar: deactivate"
