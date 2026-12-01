# Plan de cierre — Torre de Hanói

Este plan sirve para completar el proyecto según la Guía de Evaluación del Parcial 3. Se trabaja sobre esta copia integrada; el ZIP original de la compañera se conserva sin cambios.

## A. Proyecto y estructura base

- [x] Mantener `game.json` y `assets/` del proyecto GDevelop.
- [x] Incluir la lógica Python en `hanoi_logic.py` y la API en `server.py`.
- [x] Conservar instrucciones de ejecución en los README.
- [ ] Confirmar en GDevelop que se abre la copia integrada correcta y que la vista previa comienza desde `Inicio_Hanoi`.
- [ ] Confirmar que el recorrido permite escribir el nombre, elegir personaje y entrar al nivel.

## B. Requisitos funcionales

- [x] Tres torres y discos representados en la escena visual.
- [x] Reglas de movimiento y mensajes para intentos inválidos en Python.
- [x] Contador de movimientos, mínimo teórico y detección de victoria.
- [x] Reinicio y avance de nivel disponibles en la lógica Python.
- [ ] Verificar el flujo completo desde la interfaz, sin saltarse tutorial ni selección.
- [ ] Confirmar que el reinicio de la interfaz deja la partida en un estado nuevo coherente con Python.

## C. Entregables de la guía

- [x] Código fuente GDevelop, Python y recursos incluidos en la carpeta integrada.
- [x] Documento técnico breve: `DOCUMENTO_TECNICO.md`.
- [x] Evidencias organizadas de movimiento válido, inválido, reinicio y finalización.
- [ ] Preparar la presentación y el recorrido de demostración.
- [ ] Acordar qué parte explicará cada integrante y revisar que todos comprendan las estructuras y reglas.

## D. Empaquetado final

- [x] Actualizar el ZIP final cuando las capturas estén listas.
- [x] Revisar que el ZIP incluya el proyecto, los recursos, el backend, los documentos y las evidencias.
- [x] Hacer una comprobación manual del recorrido y las reglas principales del nivel 1.

## Estado conocido

El servidor ya ha recibido solicitudes de creación de partidas y de movimientos desde GDevelop. Las respuestas HTTP `200` confirman que las rutas respondieron; para distinguir si cada movimiento fue válido se debe revisar el campo `valido` del JSON. La interfaz de GDevelop conserva sus eventos de validación y animación; Python también valida los intentos y devuelve el estado. La presentación visual disponible es `Nivel1`; Python contiene configuraciones para los niveles 1, 2 y 3.

La carpeta `EVIDENCIAS/` contiene capturas del nombre y las opciones de personaje, del primer personaje ya en el nivel, movimiento válido, inválido, reinicio, victoria y solicitudes de API. Revisar también `INFORME_PROYECTO.md` para el alcance y las limitaciones de la integración.
