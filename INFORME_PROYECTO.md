# Informe del proyecto — Torre de Hanói

## Propósito

Desarrollar una versión visual de la Torre de Hanói en GDevelop y una estructura base en Python que represente las torres como pilas, aplique las reglas y registre las partidas y sus movimientos.

## Organización

El proyecto separa la presentación y la lógica. GDevelop contiene las escenas, recursos gráficos, tutorial, selección de personaje y el nivel visual. `hanoi_logic.py` implementa la clase `PartidaHanoi` y las reglas; `server.py` ofrece una API HTTP/JSON local. Un evento JavaScript en `Nivel1` crea la partida y envía los intentos de movimiento al servidor.

## Estructuras y reglas

Cada torre en Python es una lista usada como pila: el último elemento representa el disco superior. Se retira con `pop()` y se coloca con `append()`. La lógica valida índices, origen y destino, disponibilidad de discos y el tamaño relativo antes de aceptar una jugada. La cantidad mínima teórica se calcula como `2^n - 1`.

## Comprobaciones realizadas

- Se completó el recorrido de la interfaz hasta `Nivel1` con un personaje seleccionado.
- Se guardó una captura de la pantalla de selección con el nombre escrito y las opciones visibles, y otra del primer personaje ya en el nivel.
- Un movimiento válido incrementó el contador a 1 y se envió a Python.
- Un intento de colocar el disco morado sobre el azul mostró el mensaje de movimiento inválido; el contador permaneció en 1.
- El botón de reinicio devolvió los tres discos a la torre inicial y el contador a 0.
- La partida de tres discos se completó en 11 movimientos y mostró la pantalla de victoria.
- La terminal del servidor registró solicitudes `POST /partidas` y `POST /partidas/{id}/movimientos`.

Las capturas están en `EVIDENCIAS/`; juntas documentan el nombre, las opciones y el primer personaje ya seleccionado en el nivel.

## Cómo ejecutar

1. Abrir una terminal en la carpeta del proyecto y ejecutar `py server.py`.
2. Dejar el servidor abierto y abrir `game.json` en GDevelop.
3. Iniciar la vista previa desde `Inicio_Hanoi`, seguir el tutorial, ingresar nombre, seleccionar personaje y entrar a `Nivel1`.
4. Observar la terminal para ver las solicitudes de la API.

La API local funciona en `http://127.0.0.1:5000`; `http://127.0.0.1:5000/salud` permite consultar su estado.

## Alcance y limitaciones

La escena jugable en GDevelop es el nivel 1, de tres discos. Python tiene configuraciones para niveles de tres, cuatro y cinco discos, pero los niveles 2 y 3 no tienen escenas jugables en GDevelop. GDevelop conserva la validación que determina el resultado visual de los movimientos; Python vuelve a validar y mantiene su propio estado, pero todavía no autoriza la animación. Por esta razón, la integración sirve para demostrar comunicación y lógica duplicada, no una arquitectura donde el servidor controla el juego. Las partidas viven en memoria y se reinician al cerrar el servidor.

## Conclusión

La entrega reúne el proyecto GDevelop, una lógica de Hanoi implementada en Python, un servidor local y evidencia de las reglas principales del nivel visual. Para una siguiente mejora se recomienda hacer que la animación espere la respuesta de Python, conectar el reinicio y avance de nivel a la API, y ampliar las escenas jugables si el equipo debe presentar más niveles.
