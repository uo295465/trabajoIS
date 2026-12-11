# Fase 9 — Prueba de carga 2

## Configuración

- Herramienta: ApacheBench 2.3.
- URL: `https://127.0.0.1/api/health`
- Peticiones totales: 300.
- Concurrencia: 3.
- Keep-Alive: activado.

## Resultados

| Indicador | Resultado |
|---|---:|
| Peticiones completadas | 300 |
| Peticiones fallidas | 0 |
| Peticiones por segundo | 45,04 |
| Tiempo medio por petición | 66,603 ms |
| Tiempo medio considerando concurrencia | 22,201 ms |
| Latencia mínima | 26 ms |
| Latencia máxima | 105 ms |
| Percentil 95 | 82 ms |
| Duración total | 6,660 s |

## Interpretación

La prueba finalizó correctamente, sin peticiones fallidas. Se obtuvo una media de 45,04 peticiones por segundo.

Respecto a la primera prueba, el rendimiento en peticiones por segundo se mantuvo prácticamente constante, aunque aumentó la latencia media y el percentil 95.

Los resultados muestran un comportamiento estable para esta carga, pero no permiten determinar todavía el punto de saturación.

