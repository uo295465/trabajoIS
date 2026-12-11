#!/bin/bash
set -euo pipefail

if [ "$#" -ne 2 ]; then
    echo "Uso: $0 <api|database> <stop|start|status>"
    exit 1
fi

COMPONENT="$1"
ACTION="$2"

case "$COMPONENT" in
    api)
        SERVICE="servicedesk-api"
        ;;
    database)
        SERVICE="postgresql"
        ;;
    *)
        echo "Componente no válido. Usa api o database."
        exit 1
        ;;
esac

case "$ACTION" in
    stop)
        echo "Deteniendo $SERVICE..."
        sudo systemctl stop "$SERVICE"
        ;;
    start)
        echo "Iniciando $SERVICE..."
        sudo systemctl start "$SERVICE"
        ;;
    status)
        sudo systemctl status "$SERVICE" --no-pager
        exit 0
        ;;
    *)
        echo "Acción no válida. Usa stop, start o status."
        exit 1
        ;;
esac

echo
echo "Estado actual:"
systemctl is-active "$SERVICE" || true
