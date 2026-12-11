#!/bin/bash

SERVICES=(
    postgresql
    nginx
    servicedesk-api
    prometheus
    prometheus-node-exporter
    prometheus-alertmanager
    grafana-server
    servicedesk-webhook
)

echo "======================================"
echo " COMPROBACIÓN DE SERVICIOS SERVICEDESK"
echo "======================================"

for SERVICE in "${SERVICES[@]}"; do
    ACTIVE=$(systemctl is-active "$SERVICE" 2>/dev/null || true)
    ENABLED=$(systemctl is-enabled "$SERVICE" 2>/dev/null || true)

    printf "%-30s Activo: %-12s Habilitado: %s\n" \
        "$SERVICE" "$ACTIVE" "$ENABLED"
done

echo
echo "Temporizador de copias de seguridad:"
systemctl is-active servicedesk-backup.timer || true
systemctl is-enabled servicedesk-backup.timer || true
