
from flask import Flask, request, jsonify
from psycopg import errors
from api.db import get_connection

app = Flask(__name__)


# Comprobar que la API está funcionando
@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"}), 200


# Obtener todas las incidencias
@app.route("/api/incidents", methods=["GET"])
def get_incidents():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT * FROM incidents
                ORDER BY created_at DESC
            """)
            incidents = cur.fetchall()

    return jsonify(incidents), 200


# Obtener una incidencia concreta
@app.route("/api/incidents/<int:incident_id>", methods=["GET"])
def get_incident(incident_id):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT * FROM incidents WHERE id = %s",
                (incident_id,)
            )
            incident = cur.fetchone()

    if incident is None:
        return jsonify({"error": "Incidencia no encontrada"}), 404

    return jsonify(incident), 200


# Crear una incidencia
@app.route("/api/incidents", methods=["POST"])
def create_incident():
    data = request.get_json(silent=True) or {}

    required = ["title", "priority"]

    if any(not data.get(field) for field in required):
        return jsonify({
            "error": "Los campos title y priority son obligatorios"
        }), 400

    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute("""
                    INSERT INTO incidents
                    (title, description, priority, status)
                    VALUES (%s, %s, %s, %s)
                    RETURNING *
                """, (
                    data["title"],
                    data.get("description", ""),
                    data["priority"],
                    data.get("status", "open")
                ))
                incident = cur.fetchone()

        return jsonify(incident), 201

    except errors.CheckViolation:
        return jsonify({"error": "Prioridad o estado no válido"}), 400


# Modificar una incidencia
@app.route("/api/incidents/<int:incident_id>", methods=["PUT"])
def update_incident(incident_id):
    data = request.get_json(silent=True) or {}

    allowed_fields = ["title", "description", "priority", "status"]
    updates = {key: value for key, value in data.items()
               if key in allowed_fields}

    if not updates:
        return jsonify({"error": "No hay campos válidos para actualizar"}), 400

    fields = list(updates.keys())
    values = list(updates.values())

    assignments = ", ".join(f"{field} = %s" for field in fields)

    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    f"""
                    UPDATE incidents
                    SET {assignments}, updated_at = CURRENT_TIMESTAMP
                    WHERE id = %s
                    RETURNING *
                    """,
                    (*values, incident_id)
                )
                incident = cur.fetchone()

        if incident is None:
            return jsonify({"error": "Incidencia no encontrada"}), 404

        return jsonify(incident), 200

    except errors.CheckViolation:
        return jsonify({"error": "Prioridad o estado no válido"}), 400


# Eliminar una incidencia
@app.route("/api/incidents/<int:incident_id>", methods=["DELETE"])
def delete_incident(incident_id):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "DELETE FROM incidents WHERE id = %s RETURNING id",
                (incident_id,)
            )
            deleted = cur.fetchone()

    if deleted is None:
        return jsonify({"error": "Incidencia no encontrada"}), 404

    return jsonify({"message": "Incidencia eliminada"}), 200


# Consultar comentarios de una incidencia
@app.route("/api/incidents/<int:incident_id>/comments", methods=["GET"])
def get_comments(incident_id):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT id FROM incidents WHERE id = %s",
                (incident_id,)
            )

            if cur.fetchone() is None:
                return jsonify({"error": "Incidencia no encontrada"}), 404

            cur.execute("""
                SELECT comments.*, users.name AS user_name
                FROM comments
                JOIN users ON comments.user_id = users.id
                WHERE comments.incident_id = %s
                ORDER BY comments.created_at
            """, (incident_id,))

            comments = cur.fetchall()

    return jsonify(comments), 200


# Añadir un comentario a una incidencia
@app.route("/api/incidents/<int:incident_id>/comments", methods=["POST"])
def create_comment(incident_id):
    data = request.get_json(silent=True) or {}

    if not data.get("user_id") or not data.get("comment"):
        return jsonify({
            "error": "Los campos user_id y comment son obligatorios"
        }), 400

    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute("""
                    INSERT INTO comments (incident_id, user_id, comment)
                    VALUES (%s, %s, %s)
                    RETURNING *
                """, (
                    incident_id,
                    data["user_id"],
                    data["comment"]
                ))

                comment = cur.fetchone()

        return jsonify(comment), 201

    except errors.ForeignKeyViolation:
        return jsonify({
            "error": "La incidencia o el usuario no existen"
        }), 404


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
