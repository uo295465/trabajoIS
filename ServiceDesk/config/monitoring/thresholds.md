
# Fase 6 - Definición de umbrales

## 1. Uso de CPU
- Condición: uso superior al 90 %.
- Duración: 3 minutos.
- Justificación: detectar una utilización excesiva y sostenida del procesador, evitando alertas por picos puntuales.

## 2. Uso de disco
- Condición: espacio ocupado superior al 85 %.
- Duración: inmediata.
- Justificación: mantener al menos un 15 % de espacio disponible para evitar problemas de almacenamiento.

## 3. Disponibilidad de la API
- Condición: métrica up = 0.
- Duración: 1 minuto.
- Justificación: detectar interrupciones persistentes del servicio y evitar alertas por fallos puntuales de monitorización.

## 4. Tasa de errores HTTP
- Condición: más del 5 % de las peticiones producen errores HTTP.
- Duración: 5 minutos.
- Justificación: detectar un aumento significativo de errores sin reaccionar ante fallos aislados.
