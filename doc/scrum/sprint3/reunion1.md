# Acta de reunión – Sprint Planning

**Proyecto:** Sistema de creación y gestión de Escape Rooms (EscapeHub)  
**Sprint:** Sprint 3  
**Tipo de reunión:** Sprint Planning  
**Fecha:** 15/11/2026  
**Asistentes:** Ferran y David  
**Duración aproximada:** 40 minutos  

---

## 1. Objetivo de la reunión

Planificar la implementación del modelo petición-respuesta mediante una API REST entre el prototipo web y la base de datos PostgreSQL definida en el Sprint 2. Se acuerdan los recursos, los endpoints, las responsabilidades, los entregables y los criterios de aceptación.

---

## 2. Objetivo del Sprint 3

Analizar y documentar los recursos necesarios para la aplicación, representarlos mediante diagramas UML (secuencia, actividad y estados) e implementar los servicios REST que permitan utilizarlos.

Como resultado se espera obtener:

- Un documento con la lista de recursos REST (URI, método, cuerpo y códigos de respuesta).
- Un documento con los diagramas UML necesarios.
- Un servidor que implemente los recursos sobre PostgreSQL.
- La interfaz web conectada al servidor.
- Pruebas que demuestren el funcionamiento.

---

## 3. Decisiones técnicas

- Backend en Python con **Flask** y **SQLAlchemy**, siguiendo el ejemplo en Python de la sesión 5.
- **PostgreSQL** del Sprint 2 como base de datos persistente.
- Frontend en HTML, CSS y JavaScript; comunicación por HTTP/JSON mediante `fetch`.
- Ampliación del modelo a **14 tablas**: las 5 del Sprint 2 (`usuarios`, `salas`, `sesiones`, `reservas`, `resultados`) más `retos`, `dependencias_reto`, `pistas`, `objetos`, `partidas`, `progreso_retos`, `intentos_reto`, `pistas_utilizadas` e `inventario_partida`.
- El servidor controla autenticación, roles, capacidad, disponibilidad y cancelaciones. Nunca se confía en el rol enviado por el cliente.
- El contrato de la API se documenta antes de programar, en `doc/api_rest.md`.
- Flask sirve también la interfaz web, de modo que web y API comparten origen y no hace falta configurar CORS.

---

## 4. Asignación de tareas

| Tarea | Responsable | Evidencia |
|---|---|---|
| Especificar recursos y endpoints REST | Ferran | `doc/api_rest.md` |
| Elaborar diagramas UML | Ferran | `doc/uml_sprint3.md` |
| Ampliación del modelo de datos | Ferran | `src/db/ampliacion_sprint3.sql` |
| Adaptar la interfaz a peticiones HTTP | Ferran | `src/index.html`, `src/js/`, `src/css/` |
| Informe semanal y acta de planificación | Ferran | `doc/scrum/sprint3/` |
| D1 – Configurar Flask y la conexión con PostgreSQL | David | `backend/` |
| D2 – API de salas y sesiones | David | `backend/app/rutas/` |
| D3 – API de usuarios y reservas | David | `backend/app/rutas/` |
| D4 – API del juego (retos, pistas, partidas, progreso, resultados) | David | `backend/app/rutas/` |
| D5 – Pruebas de la API y documentación de ejecución | David | `backend/tests/`, `backend/README.md` |
| Acta de seguimiento | David | `doc/scrum/sprint3/reunion2.md` |
| Sprint Review | Ferran y David | `doc/scrum/sprint3/review.md` |

Todas las tareas se registran como issues asociados al milestone `Sprint 3` de GitHub.

---

## 5. Riesgos y medidas

| Riesgo | Medida |
|---|---|
| Contrato inconsistente entre frontend y backend | Revisión cruzada esquema / contrato / `api.js` antes de integrar |
| `UNIQUE(sesion_id)` del Sprint 2 impide volver a reservar una sesión cancelada | Diseñar una migración que permita solo una reserva **activa** por sesión |
| Doble reserva simultánea de la misma sesión | Transacciones con bloqueo de fila e índice único en el servidor |
| Diferentes orígenes HTTP entre web y API | Servir la web desde Flask |
| Los hashes ficticios del seed no permiten iniciar sesión | Comando de demostración que asigne contraseñas de prueba desde `.env` |
| Falta de tiempo | Entregar primero recursos y UML; integrar funcionalidades de forma incremental |

---

## 6. Criterios de aceptación

- El contrato REST está documentado con métodos, URIs, formatos y errores.
- Los diagramas muestran interacciones y estados coherentes con el contrato.
- Los recursos principales se pueden consultar y modificar a través del servicio.
- Los cambios persisten en PostgreSQL.
- La API rechaza operaciones sin permisos o que violen las reglas de negocio.
- Los commits e issues reflejan el trabajo realmente terminado.

---

## 7. Acuerdos

1. Ferran redacta el contrato REST y los diagramas UML; David implementa el servidor siguiendo ese contrato.
2. Cualquier cambio en nombres de campos o rutas se acuerda entre los dos antes de programarlo.
3. Las contraseñas y claves se guardan en un archivo `.env` local que no se sube al repositorio.
4. Antes del Sprint Review se hace una reunión de seguimiento para revisar la integración.
5. En el Sprint Review se hará una demo completa: registro, reserva, partida y comprobación en PostgreSQL.
