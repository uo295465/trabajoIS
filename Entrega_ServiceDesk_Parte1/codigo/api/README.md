# Documentación de la API REST – ServiceDesk

## 1. Descripción

La API REST de ServiceDesk está desarrollada con Python y Flask. Permite gestionar incidencias y comentarios mediante peticiones HTTP. Los datos se almacenan en PostgreSQL.

La API escucha inicialmente en `127.0.0.1:5000`.

## 2. Endpoints de incidencias

| Método | Endpoint | Descripción |
|---|---|---|
| GET | `/api/incidents` | Consultar todas las incidencias |
| GET | `/api/incidents/{id}` | Consultar una incidencia |
| POST | `/api/incidents` | Crear una incidencia |
| PUT | `/api/incidents/{id}` | Modificar una incidencia |
| DELETE | `/api/incidents/{id}` | Eliminar una incidencia |

### Crear incidencia

Petición: `POST /api/incidents`

Ejemplo de cuerpo JSON:

```json
{
  "title": "Error de conexión",
  "description": "No se puede acceder al servidor",
  "priority": "high"
}
```

### Modificar incidencia

Petición: `PUT /api/incidents/{id}`

Ejemplo:

```json
{
  "status": "in_progress"
}
```

## 3. Endpoints de comentarios

| Método | Endpoint | Descripción |
|---|---|---|
| GET | `/api/incidents/{id}/comments` | Consultar comentarios |
| POST | `/api/incidents/{id}/comments` | Añadir un comentario |

Ejemplo de petición:

```json
{
  "user_id": 1,
  "comment": "Estamos revisando la incidencia"
}
```

## 4. Comprobación del servicio

| Método | Endpoint | Descripción |
|---|---|---|
| GET | `/api/health` | Comprobar el estado de la API |

## 5. Códigos HTTP

- `200 OK`: operación realizada correctamente.
- `201 Created`: recurso creado correctamente.
- `400 Bad Request`: datos incorrectos o incompletos.
- `404 Not Found`: recurso no encontrado.

## 6. Tecnologías utilizadas

- Python 3.14.4.
- Flask 3.1.3.
- Psycopg 3.3.10.
- PostgreSQL 18.7.
- JSON como formato de intercambio de información.

## 7. Pruebas realizadas

Las operaciones se han probado utilizando curl desde la máquina virtual. Se ha comprobado la consulta, creación, modificación y eliminación de incidencias, así como la consulta y creación de comentarios.
