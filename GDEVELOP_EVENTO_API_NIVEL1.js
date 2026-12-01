/*
  Código para un evento JavaScript de GDevelop en la escena Nivel1.

  Ubicación del evento:
  Después del evento "Repetir para cada instancia de torre" que determina
  la variable Destino y antes de la sección "Solo se mueve a una torre distinta".

  La lógica visual actual continúa funcionando. Este bloque crea una partida
  en Python y envía cada intento de movimiento a la API para que Python también
  aplique sus reglas y mantenga sus contadores.
*/

const variablesEscena = runtimeScene.getVariables();
const variablesGlobales = runtimeScene.getGame().getVariables();

// Conserva el estado de conexión mientras la escena Nivel1 está activa.
if (!runtimeScene._hanoiApi) {
  runtimeScene._hanoiApi = {
    iniciada: false,
    idPartida: null,
    creandoPartida: false,
    procesandoMovimiento: false,
    soltadoAnterior: false,
    colaMovimientos: []
  };
}

const apiHanoi = runtimeScene._hanoiApi;
const direccionApi = "http://127.0.0.1:5000";

// Crea una sola partida al entrar a Nivel1.
if (!apiHanoi.iniciada) {
  apiHanoi.iniciada = true;
  apiHanoi.creandoPartida = true;

  const nombreJugador = variablesGlobales.get("nombreJugador").getAsString();
  const personajeEnMinuscula = variablesGlobales
    .get("PersonajeElegido")
    .getAsString();
  const personaje = personajeEnMinuscula
    ? personajeEnMinuscula.charAt(0).toUpperCase() + personajeEnMinuscula.slice(1)
    : "";

  fetch(direccionApi + "/partidas", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      jugador: nombreJugador,
      personaje: personaje,
      nivel: 1,
      discos: 3
    })
  })
    .then((respuesta) => respuesta.json())
    .then((datos) => {
      if (!datos.id) {
        throw new Error(datos.mensaje || "Python no pudo crear la partida.");
      }

      apiHanoi.idPartida = datos.id;
      apiHanoi.creandoPartida = false;
      variablesEscena.get("Movimientos").setNumber(datos.movimientos);
      variablesEscena.get("Minimo").setNumber(datos.minimo);
      variablesEscena.get("Limite").setNumber(datos.limite);
      console.log("Partida de Hanoi creada en Python:", datos);
    })
    .catch((error) => {
      apiHanoi.creandoPartida = false;
      console.error("No se pudo conectar con Python:", error);
    });
}

// Detecta el inicio de cada suelta una sola vez y guarda el intento.
const discoSoltado = variablesEscena.get("Soltado").getAsBoolean();

if (discoSoltado && !apiHanoi.soltadoAnterior) {
  const torreOrigen = variablesEscena.get("Origen").getAsNumber();
  const torreDestino = variablesEscena.get("Destino").getAsNumber();

  // GDevelop usa torres 1, 2 y 3; Python usa índices 0, 1 y 2.
  apiHanoi.colaMovimientos.push({
    origen: torreOrigen - 1,
    destino: torreDestino - 1
  });
}

apiHanoi.soltadoAnterior = discoSoltado;

// Envía los intentos en orden para que el estado de Python no se desincronice.
if (
  apiHanoi.idPartida !== null &&
  !apiHanoi.procesandoMovimiento &&
  apiHanoi.colaMovimientos.length > 0
) {
  apiHanoi.procesandoMovimiento = true;
  const movimiento = apiHanoi.colaMovimientos.shift();

  fetch(
    direccionApi +
      "/partidas/" +
      apiHanoi.idPartida +
      "/movimientos",
    {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(movimiento)
    }
  )
    .then((respuesta) => respuesta.json())
    .then((datos) => {
      if (typeof datos.valido !== "boolean") {
        throw new Error(datos.mensaje || "Python devolvió una respuesta inesperada.");
      }

      // Sincroniza los contadores con la respuesta de Python.
      variablesEscena.get("Movimientos").setNumber(datos.movimientos);
      variablesEscena.get("Minimo").setNumber(datos.minimo);
      variablesEscena.get("Limite").setNumber(datos.limite);

      if (datos.valido) {
        console.log("Python aceptó el movimiento:", datos);
      } else {
        console.log("Python rechazó el movimiento:", datos.mensaje);
      }
    })
    .catch((error) => {
      console.error("Falló la solicitud de movimiento a Python:", error);
    })
    .finally(() => {
      apiHanoi.procesandoMovimiento = false;
    });
}
