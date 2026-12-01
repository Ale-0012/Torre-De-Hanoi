# Torre de Hanoi

Backend en Python para la logica del juego y su conexion HTTP con GDevelop.

## Archivos

- `hanoi_logic.py`: torres como pilas, reglas, niveles, puntuacion, historial y solucion recursiva.
- `server.py`: rutas HTTP y conversion de solicitudes y respuestas JSON.

La API utiliza solo la biblioteca estandar de Python; no requiere instalar Flask u otros paquetes.

## Iniciar el servidor

Desde esta carpeta, ejecutar:

```text
python server.py
```

La direccion local es `http://127.0.0.1:5000`. El servidor debe estar encendido mientras GDevelop lo consulta.

## Niveles

| Nivel | Discos | Minimo | Limite | 3 estrellas | 2 estrellas hasta | 1 estrella hasta |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 3 | 7 | 11 | 7 movimientos | 9 movimientos | 11 movimientos |
| 2 | 4 | 15 | 23 | 15 movimientos | 19 movimientos | 23 movimientos |
| 3 | 5 | 31 | 47 | 31 movimientos | 39 movimientos | 47 movimientos |

Las torres se identifican como `0` (origen), `1` (auxiliar) y `2` (destino). Cada torre se devuelve como una lista desde abajo hacia arriba; el ultimo elemento es el disco superior. Los discos van del `1` (mas pequeno) al mayor.

## Rutas

| Metodo | Ruta | Uso |
|---|---|---|
| GET | `/salud` | Comprueba que el servidor responde. |
| POST | `/partidas` | Crea una partida. Recibe jugador, personaje, nivel y discos. |
| GET | `/partidas/{id}` | Devuelve el estado actual. |
| POST | `/partidas/{id}/movimientos` | Intenta mover un disco; recibe `origen` y `destino`. |
| POST | `/partidas/{id}/reiniciar` | Reinicia el nivel actual. |
| POST | `/partidas/{id}/siguiente` | Avanza al siguiente nivel ya que el contrato no definia esta ruta. |
| GET | `/partidas/{id}/historial` | Devuelve los movimientos validos de la sesion, con nivel e intento. |

La ruta `/siguiente` se agrega para que GDevelop pueda continuar los niveles 1, 2 y 3 usando el mismo identificador de partida y conservar los totales de la sesion. El equipo visual debe agregarla al contrato compartido.

## Crear partida

Solicitud a `POST /partidas`:

```json
{"jugador":"Ana","personaje":"Merli","nivel":1,"discos":3}
```

Los personajes aceptados son `Merli`, `Ren`, `Boris`, `Pip`, `Aria` y `Nia`. Los discos son fijos por nivel: 3, 4 y 5.

## Mover un disco

Solicitud a `POST /partidas/1/movimientos`:

```json
{"origen":0,"destino":2}
```

La respuesta informa `valido`, `mensaje`, `motivo`, `disco`, `origen`, `destino`, `altura_destino`, `torre0`, `torre1`, `torre2`, contadores, minimo, limite, finalizacion y estrellas. Los movimientos invalidos no alteran las torres ni cuentan. Todas las respuestas son JSON y usan HTTP 200; GDevelop debe revisar `valido` y `sin_movimientos` para decidir si anima o muestra un mensaje.

## Estado y almacenamiento

Las torres son listas de Python usadas como pilas: `append()` coloca arriba y `pop()` retira el ultimo disco. El servidor conserva las partidas y su historial en memoria mientras esta encendido. Al detenerlo, las partidas se pierden; la base de datos no forma parte de esta primera version.

El servidor permite solicitudes CORS para que la vista previa local de GDevelop pueda conectarse. La direccion `127.0.0.1` solo sirve cuando GDevelop y Python corren en el mismo equipo.
