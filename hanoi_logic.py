"""Logica de la Torre de Hanoi, independiente de la interfaz visual.

Cada torre es una lista usada como pila: append() coloca un disco arriba y
pop() retira el disco superior. Las rutas HTTP y la conversion a JSON quedan
fuera de este modulo para que GDevelop no controle las reglas del juego.
"""


class PartidaHanoi:
    """Guarda una partida y valida sus movimientos y niveles."""

    DISCOS_POR_NIVEL = {
        1: 3,
        2: 4,
        3: 5,
    }

    def __init__(self, jugador, personaje, nivel=1):
        self.jugador = jugador
        self.personaje = personaje
        self.movimientos_niveles_completados = 0
        self.total_estrellas = 0
        self.historial = []
        self.intento = 1
        self.nivel_sumado = False
        self.nivel = nivel
        self._configurar_nivel(nivel)

    def _configurar_nivel(self, nivel):
        """Inicializa las torres y contadores para el nivel solicitado."""
        if nivel not in self.DISCOS_POR_NIVEL:
            raise ValueError("El nivel debe ser 1, 2 o 3.")

        self.nivel = nivel
        self.discos = self.DISCOS_POR_NIVEL[nivel]
        self.torres = [
            list(range(self.discos, 0, -1)),
            [],
            [],
        ]
        self.movimientos = 0
        self.completado = False
        self.sin_movimientos = False
        self.estrellas = 0
        self.nivel_sumado = False
        self.intento = 1

        self.minimo = (2 ** self.discos) - 1
        self.extras = (self.minimo + 1) // 2
        self.limite = self.minimo + self.extras
        self.limite_dos_estrellas = self.minimo + (self.extras + 1) // 2

    def mover(self, origen, destino):
        """Intenta mover el disco superior y devuelve el resultado del intento."""
        if self.completado:
            return self._respuesta_invalida(
                "partida_terminada",
                "Este nivel ya termino. Avanza al siguiente nivel o reinicia.",
                origen,
                destino,
            )

        if type(origen) is not int or type(destino) is not int:
            return self._respuesta_invalida(
                "torre_invalida",
                "El origen y el destino deben ser numeros de torre.",
                origen,
                destino,
            )

        if origen < 0 or origen > 2 or destino < 0 or destino > 2:
            return self._respuesta_invalida(
                "torre_invalida",
                "Esa torre no existe. Elige una de las tres torres.",
                origen,
                destino,
            )

        if origen == destino:
            return self._respuesta_invalida(
                "mismo_destino",
                "Elige una torre diferente para soltar el disco.",
                origen,
                destino,
            )

        if not self.torres[origen]:
            return self._respuesta_invalida(
                "torre_vacia",
                "Esa torre esta vacia. Elige una torre con discos.",
                origen,
                destino,
            )

        disco = self.torres[origen][-1]
        if self.torres[destino] and self.torres[destino][-1] < disco:
            return self._respuesta_invalida(
                "disco_grande_sobre_pequeno",
                "No puedes poner un disco grande sobre uno mas pequeno.",
                origen,
                destino,
            )

        self.torres[origen].pop()
        self.torres[destino].append(disco)
        self.movimientos += 1
        movimiento = {
            "nivel": self.nivel,
            "intento": self.intento,
            "numero": self.movimientos,
            "origen": origen,
            "destino": destino,
            "disco": disco,
            "valido": True,
        }
        self.historial.append(movimiento)

        if self.torres[2] == list(range(self.discos, 0, -1)):
            self.completado = True
            self.estrellas = self._calcular_estrellas()
            self.movimientos_niveles_completados += self.movimientos
            self.total_estrellas += self.estrellas
            self.nivel_sumado = True

        elif self.movimientos > self.limite:
            # El intento se descarta y el nivel vuelve a su estado inicial.
            # Los movimientos de niveles ya completados permanecen en el total.
            siguiente_intento = self.intento + 1
            self._configurar_nivel(self.nivel)
            self.intento = siguiente_intento
            self.sin_movimientos = True
            return self._respuesta(
                valido=True,
                mensaje="Superaste el limite de movimientos. Intenta el nivel otra vez.",
                motivo="",
                disco=disco,
                origen=origen,
                destino=destino,
                altura_destino=0,
                sin_movimientos=True,
            )

        return self._respuesta(
            valido=True,
            mensaje="",
            motivo="",
            disco=disco,
            origen=origen,
            destino=destino,
            altura_destino=len(self.torres[destino]) - 1,
        )

    def reiniciar_nivel(self):
        """Reinicia el nivel actual sin alterar lo acumulado en niveles previos."""
        nivel_actual = self.nivel
        siguiente_intento = self.intento + 1
        if self.nivel_sumado:
            self.movimientos_niveles_completados -= self.movimientos
            self.total_estrellas -= self.estrellas
        self._configurar_nivel(nivel_actual)
        self.intento = siguiente_intento
        return self.estado()

    def avanzar_nivel(self):
        """Avanza al siguiente nivel solo si el actual fue completado."""
        if not self.completado:
            return {
                "valido": False,
                "mensaje": "Completa este nivel antes de avanzar.",
                "motivo": "nivel_no_completado",
            }

        if self.nivel == 3:
            return {
                "valido": False,
                "mensaje": "Ya completaste todos los niveles.",
                "motivo": "juego_terminado",
            }

        self._configurar_nivel(self.nivel + 1)
        return {"valido": True, **self.estado()}

    def estado(self):
        """Devuelve una copia simple del estado, lista para convertir a JSON."""
        if self.nivel_sumado:
            total_movimientos = self.movimientos_niveles_completados
        else:
            total_movimientos = (
                self.movimientos_niveles_completados + self.movimientos
            )

        return {
            "jugador": self.jugador,
            "personaje": self.personaje,
            "nivel": self.nivel,
            "discos": self.discos,
            "torre0": self.torres[0].copy(),
            "torre1": self.torres[1].copy(),
            "torre2": self.torres[2].copy(),
            "altura0": len(self.torres[0]),
            "altura1": len(self.torres[1]),
            "altura2": len(self.torres[2]),
            "movimientos": self.movimientos,
            "total_movimientos": total_movimientos,
            "minimo": self.minimo,
            "limite": self.limite,
            "completado": self.completado,
            "sin_movimientos": self.sin_movimientos,
            "estrellas": self.estrellas,
            "total_estrellas": self.total_estrellas,
        }

    def obtener_historial(self):
        """Entrega una copia del historial de movimientos de la partida."""
        return self.historial.copy()

    def _calcular_estrellas(self):
        if self.movimientos == self.minimo:
            return 3
        if self.movimientos <= self.limite_dos_estrellas:
            return 2
        if self.movimientos <= self.limite:
            return 1
        return 0

    def _respuesta_invalida(self, motivo, mensaje, origen, destino):
        return self._respuesta(
            valido=False,
            mensaje=mensaje,
            motivo=motivo,
            disco=0,
            origen=origen,
            destino=destino,
            altura_destino=0,
        )

    def _respuesta(
        self,
        valido,
        mensaje,
        motivo,
        disco,
        origen,
        destino,
        altura_destino,
        sin_movimientos=None,
    ):
        respuesta = {
            "valido": valido,
            "mensaje": mensaje,
            "motivo": motivo,
            "disco": disco,
            "origen": origen,
            "destino": destino,
            "altura_destino": altura_destino,
        }
        respuesta.update(self.estado())
        if sin_movimientos is not None:
            respuesta["sin_movimientos"] = sin_movimientos
        return respuesta


def resolver_hanoi(cantidad, origen=0, destino=2, auxiliar=1):
    """Devuelve recursivamente la secuencia minima de movimientos."""
    if cantidad < 1:
        return []

    movimientos = resolver_hanoi(cantidad - 1, origen, auxiliar, destino)
    movimientos.append({"origen": origen, "destino": destino})
    movimientos_siguientes = resolver_hanoi(cantidad - 1, auxiliar, destino, origen)
    for movimiento in movimientos_siguientes:
        movimientos.append(movimiento)
    return movimientos
