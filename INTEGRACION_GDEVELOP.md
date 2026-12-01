# Integración de GDevelop con Python

## Estado que encontramos

El archivo `game.json` contiene cuatro escenas: `Inicio_Hanoi`, `Seleccion_Personaje`, `Seleccion_Personaje2` y `Nivel1`. El nivel de juego inicia tres discos y calcula sus movimientos dentro de los eventos de GDevelop. En este momento no hay solicitudes HTTP desde el juego hacia `server.py`.

La API y la lógica de tres niveles están en la carpeta del proyecto, pero incluir esos archivos todavía no conecta las dos partes.

## Flujo de conexión esperado

1. Al iniciar una partida, GDevelop envía jugador, personaje, nivel y cantidad de discos a `POST /partidas`.
2. Python crea el estado inicial y devuelve un identificador de partida, las tres torres y los contadores.
3. Al soltar un disco, GDevelop envía el índice de origen y el de destino a `POST /partidas/{id}/movimientos`.
4. GDevelop espera la respuesta de Python. Si `valido` es verdadero, actualiza la posición de los discos y los contadores con los datos recibidos. Si es falso, devuelve el disco a su posición anterior y muestra `mensaje`.
5. Al completar un nivel, GDevelop llama a `POST /partidas/{id}/siguiente`; al reiniciar, llama a `POST /partidas/{id}/reiniciar`.

## Correspondencia de torres

La API usa `0` para origen, `1` para auxiliar y `2` para destino. Si los objetos de torre del proyecto visual se numeran `1`, `2` y `3`, convertir cada índice restando uno antes de enviar la solicitud.

## Niveles del backend

| Nivel | Discos | Movimientos mínimos |
|---|---:|---:|
| 1 | 3 | 7 |
| 2 | 4 | 15 |
| 3 | 5 | 31 |

Los topes de movimientos y las estrellas se describen en `README_BACKEND.md`.

## Reglas para evitar inconsistencias

- La respuesta de Python debe decidir si el movimiento se acepta. No se debe contar un movimiento antes de recibir una respuesta válida.
- Si el servidor responde con error de conexión, mostrar un aviso y no presentar el movimiento como registrado.
- La petición es asíncrona: mientras se espera la respuesta, bloquear temporalmente otro arrastre.
- Para mantener las reglas en un solo lugar, los eventos visuales deben dejar de aceptar o rechazar movimientos por su cuenta cuando la integración esté activa.
- GDevelop permite agregar eventos de JavaScript; se puede usar `fetch` allí para llamar la API y procesar el JSON. La lógica de juego y las torres siguen perteneciendo a Python.

## Preparación para la demostración

1. Iniciar `python server.py` y mantener abierta la consola.
2. Confirmar `http://127.0.0.1:5000/salud`.
3. Ejecutar el proyecto GDevelop desde el mismo equipo donde corre Python.
4. Comprobar el inicio, un movimiento permitido, un movimiento rechazado, el reinicio y el paso entre niveles.

El servidor solo escucha en el mismo equipo (`127.0.0.1`). Para jugar desde otro equipo habría que cambiar la dirección de servicio y permitir acceso de red.
