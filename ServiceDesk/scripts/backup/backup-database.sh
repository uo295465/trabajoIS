
#!/bin/bash
set -euo pipefail

BACKUP_DIR="/var/backups/servicedesk"
DB_NAME="servicedesk"
TIMESTAMP=$(date +"%Y%m%d_%H%M%S")
BACKUP_FILE="$BACKUP_DIR/${DB_NAME}_${TIMESTAMP}.dump"

# Crear copia de seguridad
pg_dump -Fc -d "$DB_NAME" -f "$BACKUP_FILE"

# Comprobar que la copia puede leerse
pg_restore --list "$BACKUP_FILE" > /dev/null

# Conservar únicamente las 7 copias más recientes
find "$BACKUP_DIR" -maxdepth 1 -type f \
    -name "${DB_NAME}_*.dump" \
    -printf '%T@ %p\n' |
    sort -rn |
    tail -n +8 |
    cut -d' ' -f2- |
    while IFS= read -r file; do
        rm -f -- "$file"
    done

echo "Backup completado: $BACKUP_FILE"
