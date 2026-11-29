# Acta de reunión – Segunda reunión Scrum

**Proyecto:** Sistema de creación y gestión de Escape Rooms (EscapeHub)  
**Sprint:** Sprint 3  
**Tipo de reunión:** Reunión de seguimiento  
**Fecha:** 20/11/2026  
**Asistentes:** Ferran y David  
**Duración aproximada:** 35 minutos  

---

## 1. Objetivo de la reunión

Revisar el avance del Sprint 3 antes del Sprint Review: comprobar el estado de las tareas acordadas en la planificación, revisar que el contrato REST, el esquema de la base de datos y el cliente `api.js` son coherentes, y tomar las decisiones pendientes de la revisión cruzada.

---

## 2. Revisión del Sprint Planning

- Se mantiene Flask + SQLAlchemy + PostgreSQL.
- El contrato `doc/api_rest.md` se ha seguido en la implementación; las diferencias encontradas se recogen en `doc/revision_esquema_contrato_apijs.md`.
- Flask sirve la web y la API desde el mismo origen (`http://127.0.0.1:5000`).
- No hay cambios en el objetivo del sprint.

---

## 3. Estado de las tareas

| Tarea | Responsable | Estado |
|---|---|---|
| Contrato de la API REST | Ferran | Completada |
| Diagramas UML | Ferran | Completada |
| Ampliación del modelo de datos (9 tablas) | Ferran | Completada |
| Cliente de la API (`api.js`) e interfaz web | Ferran | Completada |
| D1 – Flask y conexión con PostgreSQL | David | Completada |
| D2 – API de salas y sesiones | David | Completada |
| D3 – API de usuarios y reservas | David | Completada |
| D4 – API del juego | David | Completada |
| D5 – Pruebas y documentación | David | En curso |
| Revisión cruzada esquema / contrato / `api.js` | David | Completada |
| Migración del modelo (decisiones A, B y C) | David | En curso |
| Prueba de integración desde el navegador | Ferran y David | Pendiente |
| Sprint Review | Ferran y David | Pendiente |

---

## 4. Trabajo realizado

### Ferran

- Ha documentado los recursos REST en `doc/api_rest.md` (URI, método, cuerpo, respuestas y códigos de error).
- Ha elaborado los diagramas UML de secuencia, actividad, estados, componentes y clases en `doc/uml_sprint3.md`.
- Ha ampliado el modelo de datos con las tablas del juego (`src/db/ampliacion_sprint3.sql`).
- Ha adaptado la interfaz web para trabajar con la API mediante `fetch` (`src/js/api.js`, `src/js/app.js`).

### David

- Ha configurado Flask, SQLAlchemy y la conexión con PostgreSQL (`backend/app/`).
- Ha implementado las rutas de autenticación, salas, sesiones, reservas, resultados, administración del juego y partidas (`backend/app/rutas/`).
- Ha implementado el login con token, el hash de contraseñas con sal y el bloqueo de la cuenta tras 3 intentos fallidos.
- Ha creado las pruebas automáticas con `pytest` contra una base de datos PostgreSQL de pruebas.
- Ha revisado la coherencia entre el esquema, el contrato y `api.js`, y ha preparado `src/db/migracion_sprint3.sql`.

---

## 5. Pruebas realizadas

- Ejecución de las pruebas automáticas del backend con `python -m pytest`.
- Peticiones manuales a la API desde el navegador para comprobar registro, login y listado de salas.
- Prueba de dos reservas simultáneas de la misma sesión: una se acepta y la otra recibe `409`.
- Comprobación en pgAdmin de que las contraseñas se guardan cifradas y nunca en claro.

---

## 6. Problemas detectados

- **Re-reservar una sesión cancelada:** la restricción `UNIQUE(sesion_id)` del Sprint 2 lo impide. Se resuelve con un índice único parcial sobre las reservas activas (decisión A).
- **Retos de tipo `OPCION` y `OBJETO`:** el modelo no guardaba las opciones ni el objeto requerido. Se añaden en la migración (decisiones B y C).
- **Usuarios de prueba:** los hashes ficticios del seed no permiten iniciar sesión. Se añade el comando `flask --app run demo`, que asigna la contraseña de `.env`.
- **Conexión en Windows:** `localhost` se quedaba esperando; se usa `127.0.0.1` con tiempo máximo de conexión.
- **`API_BASE` en `api.js`:** se cambia a la ruta relativa `/api`, ya que Flask sirve la web (decisión F).

---

## 7. Revisión de riesgos

| Riesgo | Situación |
|---|---|
| Contrato inconsistente | Controlado: revisión cruzada realizada |
| Re-reserva de sesiones canceladas | Resuelto con la migración A |
| Doble reserva concurrente | Resuelto: bloqueo de fila + índice único, probado |
| Diferentes orígenes HTTP | Resuelto: Flask sirve la web |
| Credenciales demo inválidas | Resuelto: comando `demo` |
| Falta de tiempo | Controlado: queda la integración y la review |

---

## 8. Acuerdos

1. Aprobar las decisiones A, B, C y F de la revisión cruzada y aplicar `migracion_sprint3.sql`.
2. Dejar para el siguiente sprint la revisión detallada de las reglas de tiempo, pistas y victoria (decisión E).
3. Hacer la prueba de integración completa desde el navegador antes del Sprint Review, con capturas de pgAdmin.
4. No subir `.env` ni el entorno `venv/` al repositorio.
5. Cerrar los issues terminados del milestone `Sprint 3` al finalizar la review.

---

## 9. Próximos pasos

| Tarea | Responsable |
|---|---|
| Aplicar la migración y terminar las pruebas automáticas | David |
| Prueba de integración desde el navegador con capturas | Ferran y David |
| Actualizar el informe semanal | Ferran |
| Subir esta acta al repositorio | David |
| Preparar y realizar el Sprint Review | Ferran y David |
