"""API HTTP de la Torre de Hanoi para conectar Python con GDevelop.

Usa solo la biblioteca estandar de Python. Ejecutar este archivo inicia el
servidor local en http://127.0.0.1:5000.
"""

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit

from hanoi_logic import PartidaHanoi


HOST = "127.0.0.1"
PUERTO = 5000
PERSONAJES = {"Merli", "Ren", "Boris", "Pip", "Aria", "Nia"}

partidas = {}
siguiente_id = 1


def respuesta_error(motivo, mensaje):
    return {
        "valido": False,
        "motivo": motivo,
        "mensaje": mensaje,
    }


class ManejadorHanoi(BaseHTTPRequestHandler):
    """Atiende las rutas acordadas en el contrato de integracion."""

    def _enviar_json(self, datos):
        contenido = json.dumps(datos, ensure_ascii=False).encode("utf-8")
        # Se conserva HTTP 200 incluso para movimientos invalidos, como indica
        # el contrato; el campo "valido" explica el resultado del movimiento.
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(contenido)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()
        self.wfile.write(contenido)

    def _leer_json(self):
        try:
            largo = int(self.headers.get("Content-Length", "0"))
            contenido = self.rfile.read(largo)
            if not contenido:
                return {}, None
            datos = json.loads(contenido.decode("utf-8"))
            if not isinstance(datos, dict):
                return {}, "El cuerpo JSON debe ser un objeto."
            return datos, None
        except (ValueError, UnicodeDecodeError, json.JSONDecodeError):
            return {}, "El cuerpo de la solicitud no contiene JSON valido."

    def _buscar_partida(self, identificador):
        try:
            numero_id = int(identificador)
        except ValueError:
            return None, None
        return numero_id, partidas.get(numero_id)

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Content-Length", "0")
        self.end_headers()

    def do_GET(self):
        ruta = urlsplit(self.path).path.strip("/").split("/")

        if ruta == [""]:
            self._enviar_json(
                {
                    "activo": True,
                    "mensaje": "API de la Torre de Hanoi. La vista del juego esta en GDevelop.",
                    "salud": "/salud",
                }
            )
            return

        if ruta == ["salud"]:
            self._enviar_json({"activo": True, "mensaje": "Servidor listo."})
            return

        if len(ruta) >= 2 and ruta[0] == "partidas":
            identificador, partida = self._buscar_partida(ruta[1])
            if partida is None:
                self._enviar_json(
                    respuesta_error(
                        "partida_no_encontrada",
                        "No encontre tu partida. Vuelve a empezar el nivel.",
                    )
                )
                return

            if len(ruta) == 2:
                self._enviar_json({"id": identificador, **partida.estado()})
                return

            if len(ruta) == 3 and ruta[2] == "historial":
                self._enviar_json(
                    {"id": identificador, "movimientos": partida.obtener_historial()}
                )
                return

        self._enviar_json(respuesta_error("ruta_no_encontrada", "La ruta no existe."))

    def do_POST(self):
        global siguiente_id

        ruta = urlsplit(self.path).path.strip("/").split("/")
        datos, error_json = self._leer_json()
        if error_json:
            self._enviar_json(respuesta_error("datos_invalidos", error_json))
            return

        if ruta == ["partidas"]:
            self._crear_partida(datos)
            return

        if len(ruta) == 3 and ruta[0] == "partidas":
            identificador, partida = self._buscar_partida(ruta[1])
            if partida is None:
                self._enviar_json(
                    respuesta_error(
                        "partida_no_encontrada",
                        "No encontre tu partida. Vuelve a empezar el nivel.",
                    )
                )
                return

            accion = ruta[2]
            if accion == "movimientos":
                resultado = partida.mover(datos.get("origen"), datos.get("destino"))
                self._enviar_json({"id": identificador, **resultado})
                return

            if accion == "reiniciar":
                self._enviar_json(
                    {"id": identificador, **partida.reiniciar_nivel()}
                )
                return

            if accion == "siguiente":
                resultado = partida.avanzar_nivel()
                resultado["id"] = identificador
                resultado.update(partida.estado())
                self._enviar_json(resultado)
                return

        self._enviar_json(respuesta_error("ruta_no_encontrada", "La ruta no existe."))

    def _crear_partida(self, datos):
        global siguiente_id

        jugador = datos.get("jugador")
        personaje = datos.get("personaje")
        nivel = datos.get("nivel")
        discos = datos.get("discos")

        if not isinstance(jugador, str) or not jugador.strip():
            self._enviar_json(
                respuesta_error("datos_invalidos", "Escribe el nombre del jugador.")
            )
            return

        if personaje not in PERSONAJES:
            self._enviar_json(
                respuesta_error(
                    "datos_invalidos",
                    "Elige uno de los personajes disponibles.",
                )
            )
            return

        if type(nivel) is not int or nivel not in PartidaHanoi.DISCOS_POR_NIVEL:
            self._enviar_json(
                respuesta_error("datos_invalidos", "El nivel debe ser 1, 2 o 3.")
            )
            return

        discos_esperados = PartidaHanoi.DISCOS_POR_NIVEL[nivel]
        if type(discos) is not int or discos != discos_esperados:
            self._enviar_json(
                respuesta_error(
                    "datos_invalidos",
                    "La cantidad de discos no coincide con el nivel elegido.",
                )
            )
            return

        identificador = siguiente_id
        siguiente_id += 1
        partida = PartidaHanoi(jugador.strip(), personaje, nivel)
        partidas[identificador] = partida
        self._enviar_json({"id": identificador, **partida.estado()})

    def log_message(self, formato, *args):
        """Mantiene un registro simple de solicitudes en la consola."""
        print("[API Hanoi] " + (formato % args))


def iniciar_servidor():
    servidor = ThreadingHTTPServer((HOST, PUERTO), ManejadorHanoi)
    print("Servidor Torre de Hanoi en http://{}:{}".format(HOST, PUERTO))
    print("Presiona Ctrl+C para detenerlo.")
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        print("\nServidor detenido.")
    finally:
        servidor.server_close()


if __name__ == "__main__":
    iniciar_servidor()
