# Fase 13 - Definición de RPO y RTO

## 1. Objetivo

Definir los objetivos de recuperación del servicio ServiceDesk
ante una pérdida de información o una interrupción.

## 2. RPO (Recovery Point Objective)

El RPO representa la cantidad máxima de información que se
acepta perder, expresada en tiempo.

- Política de copias: una copia diaria.
- Frecuencia: todos los días a las 02:00.
- RPO objetivo: 24 horas.

La pérdida potencial de información dependerá del tiempo
transcurrido desde la última copia de seguridad válida.

## 3. RTO (Recovery Time Objective)

El RTO representa el tiempo máximo objetivo para recuperar
el servicio después de una interrupción.

- RTO objetivo: 30 minutos.
- Procedimiento: restaurar la base de datos desde una copia
  válida y comprobar el funcionamiento de la aplicación.

## 4. Medición real

Este apartado se completará durante las pruebas de recuperación.

- Fecha de la prueba:
- Hora de inicio:
- Hora de finalización:
- Tiempo real de recuperación:
- Última copia disponible:
- ¿Se recuperaron los datos correctamente?:
- ¿Se cumplieron los objetivos RPO y RTO?:
