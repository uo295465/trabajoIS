import os

DB_CONFIG = {
    "host": os.getenv("DB_HOST", "127.0.0.1"),
    "port": os.getenv("DB_PORT", "5432"),
    "dbname": os.getenv("DB_NAME", "servicedesk"),
    "user": os.getenv("DB_USER", "servicedesk_user"),
    "password": os.getenv("DB_PASSWORD")
}
