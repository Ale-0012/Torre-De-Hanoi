# Documento técnico breve — Torre de Hanói

## 1. Descripción

El proyecto implementa el juego de la Torre de Hanói con una interfaz creada en GDevelop y una lógica de partida desarrollada en Python. La interfaz permite recorrer las pantallas iniciales, escribir el nombre, seleccionar un personaje y jugar el nivel visual disponible. El servidor Python expone una API HTTP/JSON para crear partidas, consultar su estado e historial, validar movimientos, reiniciar el nivel y avanzar cuando se completa.

## 2. Estructura del proyecto

- `game.json` y `assets/`: escenas, objetos, interfaz, animaciones y recursos visuales de GDevelop.
- `hanoi_logic.py`: clase `PartidaHanoi`, configuración de niveles, reglas, contadores e historial.
- `server.py`: servidor HTTP local que recibe solicitudes JSON y las procesa con `PartidaHanoi`.
- `GDEVELOP_EVENTO_API_NIVEL1.js`: copia legible del evento JavaScript que conecta la escena `Nivel1` con la API.
- `README.md` y `README_BACKEND.md`: instrucciones para abrir el juego y ejecutar el servidor.

## 3. Estructuras de datos

Cada torre se representa con una lista de Python usada como pila. El último elemento de la lista representa el disco superior. `append()` coloca un disco en una torre y `pop()` retira el disco que está arriba. Esta representación permite consultar el tope y aplicar las reglas sin mover discos que estén debajo de otros.

La clase `PartidaHanoi` conserva las tres torres, el nivel, los movimientos, los intentos, el estado de finalización, las estrellas y el historial de movimientos. Las respuestas del servidor copian las listas de las torres para devolver su estado en formato JSON.

## 4. Reglas y validaciones

Antes de aplicar un movimiento, Python comprueba que la partida no haya terminado, que los índices de las torres sean válidos, que origen y destino sean distintos, que la torre de origen no esté vacía y que el disco superior no se coloque sobre uno más pequeño. Si una regla falla, devuelve `valido: false`, un motivo y un mensaje; las torres y el contador permanecen sin cambios.

Al completar el traslado de todos los discos a la torre de destino, la partida se marca como completada y se calcula la puntuación. El mínimo teórico se calcula con `2^n - 1`.

## 5. Niveles y contadores

La lógica Python define tres configuraciones: nivel 1 con 3 discos, nivel 2 con 4 y nivel 3 con 5. Sus mínimos teóricos son 7, 15 y 31 movimientos. La escena visual disponible actualmente en GDevelop es `Nivel1`, con 3 discos. La presentación visual de los niveles 2 y 3 aún no está incorporada.

## 6. Comunicación entre GDevelop y Python

Al entrar en `Nivel1`, el evento JavaScript toma las variables globales `nombreJugador` y `PersonajeElegido`, crea una partida mediante `POST /partidas` y guarda el identificador recibido. Al soltar un disco, envía los índices de origen y destino a `POST /partidas/{id}/movimientos`. GDevelop traduce sus torres 1, 2 y 3 a los índices Python 0, 1 y 2. La terminal mostró respuestas HTTP `200` para solicitudes de creación y movimiento; el código de estado indica que la ruta atendió la solicitud, y el campo JSON `valido` informa si la jugada cumplió las reglas.

En la integración actual, los eventos originales de GDevelop todavía realizan localmente la validación visual y la animación. Python también valida los intentos recibidos y su respuesta actualiza los contadores. Por ello, la respuesta de Python aún no autoriza la animación. Las partidas se conservan en memoria mientras el servidor está activo; el proyecto no usa base de datos.

## 7. Ejecución

1. Desde la carpeta del proyecto, iniciar el servidor en Windows con `py server.py` y dejar abierta la terminal.
2. Abrir `game.json` en GDevelop e iniciar la vista previa desde `Inicio_Hanoi`.
3. Seguir las pantallas del juego, ingresar el nombre, seleccionar un personaje y continuar hasta `Nivel1`.
4. La API local se ejecuta en `http://127.0.0.1:5000`; su estado se consulta en `/salud`.

## 8. Pruebas y evidencias

Se guardaron en `EVIDENCIAS/` capturas de un movimiento válido (contador en 1), un movimiento inválido (mensaje visible y contador sin incremento), el reinicio (discos en la torre inicial y contador en 0), la victoria en 11 movimientos y la terminal con solicitudes de creación y movimiento recibidas por Python. Falta una captura del inicio que muestre el nombre escrito y el personaje seleccionado. Las evidencias de API confirman que GDevelop envía solicitudes al servidor; para presentar el resultado de una jugada debe revisarse también `valido` en el JSON, no solo el estado HTTP `200`.

## 9. Alcance y limitaciones

Este prototipo demuestra la lógica de pilas, las reglas de Hanoi y la comunicación HTTP/JSON entre GDevelop y Python. Los eventos de GDevelop mantienen la validación y la animación visual, mientras Python vuelve a validar los intentos y sincroniza los contadores. La respuesta de Python todavía no decide si GDevelop acepta la animación. Las rutas de reinicio y siguiente nivel existen en el servidor, pero no están conectadas desde los controles de la interfaz. Los niveles 2 y 3 están configurados en Python, pero no tienen escenas visuales jugables en GDevelop. Las partidas se almacenan en memoria y se pierden al detener el servidor.
