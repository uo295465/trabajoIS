#!/bin/bash

URL="https://127.0.0.1/api/health"

echo "Comprobando estado inicial..."
curl -k -fsS "$URL" || exit 1

echo "Deteniendo la API..."
sudo systemctl stop servicedesk-api

echo "Comprobando que la API está detenida..."
sleep 2

if curl -k -fsS --max-time 2 "$URL" >/dev/null 2>&1; then
    echo "ERROR: la API sigue respondiendo."
    sudo systemctl start servicedesk-api
    exit 1
fi

echo "Iniciando recuperación..."

INICIO=$(date +%s%N)

sudo systemctl start servicedesk-api

while true; do
    if curl -k -fsS --max-time 2 "$URL" >/dev/null 2>&1; then
        FIN=$(date +%s%N)
        break
    fi
    sleep 0.1
done

TIEMPO=$(awk "BEGIN {print ($FIN-$INICIO)/1000000000}")

echo "--------------------------------"
echo "RECUPERACIÓN COMPLETADA"
echo "Tiempo de recuperación: $TIEMPO segundos"
echo "--------------------------------"

echo "Estado final:"
sudo systemctl is-active servicedesk-api
