# Informe semanal — Sprint 3

**Proyecto:** EscapeHub — Sistema de creación y gestión de Escape Rooms  
**Equipo:** Ferran y David  
**Periodo:** 04/11/2026 – 18/11/2026  
**Fecha de cierre:** 23/11/2026 (Sprint Review)

## 1. Objetivo

Identificar los recursos de la aplicación, documentar sus interfaces REST y sus interacciones mediante UML e implementar servicios capaces de trabajar con PostgreSQL.

## 2. Trabajo planificado y seguimiento

| Trabajo | Responsable | Estado | Evidencia |
|---|---|---|---|
| Contrato REST de la API | Ferran | Completado | `doc/api_rest.md` |
| Diagramas UML (secuencia, actividad, estados, componentes, clases) | Ferran | Completado | `doc/uml_sprint3.md` |
| Ampliación del modelo de datos (9 tablas) | Ferran | Completado | `src/db/ampliacion_sprint3.sql` |
| Frontend con `fetch` | Ferran | Completado | `src/` |
| Pruebas de flujos de la interfaz | Ferran y David | Completado | `doc/scrum/sprint3/review.md` (§6) |
| Flask + conexión SQLAlchemy | David | Completado | `backend/app/` |
| Endpoints REST y validaciones | David | Completado | `backend/app/rutas/` |
| Pruebas de API (73) | David | Completado | `backend/tests/` |
| Revisión cruzada y migración (A, B, C) | David | Completado | `doc/revision_esquema_contrato_apijs.md`, `src/db/migracion_sprint3.sql` |
| 2 actas y Sprint Review | Ambos | Completado | `doc/scrum/sprint3/` |

## 3. Actividad de Ferran

- Definición del contrato REST: rutas, recursos, cuerpos JSON, respuestas y errores.
- Elaboración de diagramas de secuencia, actividad, estados, componentes y clases.
- Ampliación del modelo de datos con las tablas del juego.
- Implementación de la interfaz HTTP y de los flujos de jugador y administrador.
- Acta de planificación y este informe.

## 4. Actividad de David

- Configuración de Flask, SQLAlchemy y la conexión con PostgreSQL.
- Implementación de los endpoints de autenticación, salas, sesiones, reservas, resultados, administración del juego y partidas.
- Login con token, hash de contraseñas con sal y bloqueo tras 3 intentos fallidos.
- Reservas con transacción y bloqueo de fila para evitar dobles reservas.
- 73 pruebas automáticas con `pytest` contra PostgreSQL.
- Revisión cruzada esquema / contrato / `api.js` y migración del modelo.
- Comando de datos de demostración y documentación de ejecución (`backend/README.md`).
- Acta de seguimiento.

## 5. Reuniones

- Sprint Planning: 15/11/2026 (`reunion1.md`)
- Reunión de seguimiento: 20/11/2026 (`reunion2.md`)
- Sprint Review: 23/11/2026 (`review.md`)

## 6. Problemas y soluciones

- **Re-reserva de sesiones canceladas:** `UNIQUE(sesion_id)` lo impedía; se sustituye por un índice que solo permite una reserva activa por sesión.
- **Hashes ficticios del seed:** no permitían iniciar sesión; se añade el comando `flask --app run demo`.
- **Doble reserva simultánea:** se evita con `SELECT … FOR UPDATE` e índice único; probado con dos peticiones a la vez.
- **Conexión a PostgreSQL en Windows:** se usa `127.0.0.1` en lugar de `localhost`.

## 7. Resultado y pruebas

**Endpoints probados:** todos los del contrato (autenticación, salas, sesiones, reservas, resultados, retos, pistas, objetos, dependencias y partidas) mediante 73 pruebas automáticas, todas superadas.  
**Flujos completos probados:** registro y login, bloqueo de cuenta, creación de sala, reserva y cancelación, partida completa con uso de pistas y resultado guardado en PostgreSQL.  
**Limitaciones al cierre:** las reglas detalladas de tiempo, pistas y victoria (decisión E) se revisan en el siguiente sprint; la edición y el borrado de pistas y objetos desde el panel de administración quedan pendientes.

## 8. Próximas acciones

- Revisar las reglas del juego (decisión E).
- Probar desde la interfaz una partida completa con retos `OPCION` y `OBJETO`.
- Edición y borrado de pistas y objetos desde el panel de administración.
- Nombre de equipo personalizable al crear la partida.
