# Fase 14 - Registro de incidentes

## Incidente 1: API no disponible
- Simulación: detener servicedesk-api.
- Detección: alerta ServiceDeskAPIDown.
- Recuperación: iniciar servicedesk-api.
- Resultado:
- Tiempo de detección:
- Tiempo de recuperación:

## Incidente 2: Base de datos no disponible
- Simulación: detener PostgreSQL.
- Detección: fallo del health check de la API.
- Recuperación: iniciar PostgreSQL y comprobar la API.
- Resultado:
- Tiempo de detección:
- Tiempo de recuperación:

## Incidente 3: Uso elevado de CPU
- Simulación: prueba controlada de CPU en la VM.
- Detección: alerta ServiceDeskHighCPU.
- Recuperación: finalizar la prueba.
- Resultado:

## Incidente 4: Poco espacio en disco
- Simulación: comprobar el comportamiento del umbral de disco
  mediante una prueba controlada.
- Detección: alerta ServiceDeskHighDisk.
- Recuperación: retirar los datos temporales de prueba.
- Resultado:

