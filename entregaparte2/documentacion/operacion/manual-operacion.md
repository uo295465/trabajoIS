# Manual de operación de ServiceDesk

## 1. Arquitectura

- Aplicación web: Nginx.
- API: Flask + Gunicorn.
- Base de datos: PostgreSQL.
- Monitorización: Prometheus.
- Métricas del sistema: Node Exporter.
- Visualización: Grafana.
- Gestión de alertas: Alertmanager.
- Notificaciones: Webhook local.

## 2. Comprobación del estado

Ejecutar:

    ./scripts/operation/check-services.sh

## 3. Comprobación de la API

    curl -k https://localhost/api/health

La respuesta esperada es HTTP 200 y estado ok.

## 4. Consulta de registros

API:

    sudo journalctl -u servicedesk-api -n 50

Nginx:

    sudo tail -n 50 /var/log/nginx/error.log

PostgreSQL:

    sudo journalctl -u postgresql -n 50

Prometheus:

    sudo journalctl -u prometheus -n 50

## 5. Monitorización

- Prometheus: puerto 9090.
- Grafana: puerto 3000.
- Node Exporter: puerto 9100.
- Alertmanager: puerto 9093.

Los servicios de monitorización se consultan mediante acceso local o túnel SSH.

## 6. Copias de seguridad

Script:

    ./scripts/backup/backup-database.sh

Directorio:

    /var/backups/servicedesk/

Frecuencia: diaria a las 02:00.

Retención: 7 copias.

## 7. Recuperación

La restauración se realiza mediante:

    ./scripts/backup/restore-database.sh <archivo_backup.dump>

Este procedimiento requiere confirmación porque sustituye
el contenido actual de la base de datos.

## 8. Gestión de incidentes

Consultar:

    docs/operacion/registro-incidentes.md

Script de simulación:

    ./scripts/incidents/simulate-service-incident.sh

## 9. Objetivos de recuperación

Consultar:

    docs/operacion/rpo-rto.md
