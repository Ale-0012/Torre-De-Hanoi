# Torre de Hanoi — Aventura en Hanoi

Proyecto GDevelop con lógica de juego en Python.

## Archivos

- `game.json` y `assets/`: proyecto visual de GDevelop.
- `hanoi_logic.py`: reglas, pilas, tres niveles, movimientos, puntuación e historial.
- `server.py`: API local HTTP/JSON para que GDevelop consulte la lógica de Python.
- `README_BACKEND.md`: detalle de las rutas y reglas del servidor.

## Iniciar la lógica de Python

Desde esta carpeta, ejecutar:

```text
py server.py
```

La API queda disponible en `http://127.0.0.1:5000`. Para comprobar que está activa, abrir `http://127.0.0.1:5000/salud`.

## Estado de la integración

La copia contiene las escenas `Inicio_Hanoi`, `Seleccion_Personaje`, `Seleccion_Personaje2` y `Nivel1`. El flujo visual permite llegar al nivel con el nombre y personaje seleccionados. El evento JavaScript de `Nivel1` crea una partida en Python y envía los intentos de movimiento a la API; Python devuelve su validación y GDevelop sincroniza los contadores. La validación de animación y el rechazo visual siguen implementados en los eventos originales de GDevelop, por lo que Python registra y valida los intentos, pero no controla por sí solo la animación.

La lógica Python define tres niveles (3, 4 y 5 discos); la escena visual jugable incluida es `Nivel1`, con 3 discos. El alcance y las limitaciones se describen en `DOCUMENTO_TECNICO.md` e `INFORME_PROYECTO.md`.

## Evidencias

Las capturas de pruebas están en `EVIDENCIAS/`. Incluyen la pantalla con el nombre y las opciones de personaje, el personaje elegido ya en el nivel, movimiento válido, movimiento inválido, reinicio, victoria y solicitudes recibidas por el servidor.

## Nota

Las partidas se conservan en memoria mientras el servidor está abierto. Este prototipo no usa una base de datos.
