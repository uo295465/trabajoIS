#!/bin/bash
set -euo pipefail

DB_NAME="servicedesk"

if [ "$#" -ne 1 ]; then
    echo "Uso: $0 <archivo_backup.dump>"
    exit 1
fi

BACKUP_FILE="$1"

if [ ! -f "$BACKUP_FILE" ]; then
    echo "ERROR: No existe el archivo de backup."
    exit 1
fi

echo "Base de datos: $DB_NAME"
echo "Backup: $BACKUP_FILE"
echo "ATENCIÓN: se eliminarán los datos actuales de esta base."
read -r -p "¿Deseas continuar? (escribir SI): " CONFIRM

if [ "$CONFIRM" != "SI" ]; then
    echo "Restauración cancelada."
    exit 0
fi

dropdb --if-exists "$DB_NAME"
createdb "$DB_NAME"

pg_restore \
    --no-owner \
    --dbname="$DB_NAME" \
    "$BACKUP_FILE"

echo "Restauración completada correctamente."
