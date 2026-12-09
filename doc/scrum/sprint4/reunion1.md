# Acta de reunión – Sprint Planning

**Proyecto:** Sistema de creación y gestión de Escape Rooms (EscapeHub)  
**Sprint:** Sprint 4  
**Tipo de reunión:** Sprint Planning  
**Fecha:** 09/12/2026  
**Hora:** 16:30 – 17:15  
**Asistentes:** Ferran y David  
**Duración aproximada:** 45 minutos  

---

## 1. Objetivo de la reunión

Planificar el último sprint del proyecto: estabilizar la aplicación, publicarla en Internet, añadir una modalidad de juego online y completar la documentación final. Se acuerdan las tareas, los responsables, los entregables y los criterios de aceptación.

---

## 2. Objetivo del Sprint 4

Finalizar la interfaz, la lógica cliente-servidor y la documentación, y dejar EscapeHub accesible desde una URL pública.

Como resultado se espera obtener:

- La aplicación desplegada en un servidor público con su base de datos en la nube.
- Una modalidad de juego online, separada de las reservas presenciales.
- Al menos dos aventuras online con sus retos creadas en producción.
- Datos de demostración actuales (sesiones y cuentas).
- La memoria final, el UML actualizado y las actas y la review del sprint.

---

## 3. Decisiones técnicas

- Despliegue en Render: Flask servido con Gunicorn a través de backend/wsgi.py, sin modo debug.
- Base de datos de producción en Neon (PostgreSQL en la nube) con conexión cifrada.
- DATABASE_URL, SECRET_KEY y RESPUESTA_SECRET se configuran como variables de entorno en Render; nunca se suben a GitHub.
- Modalidad online con rutas propias: GET /api/online/salas y POST /api/online/partidas. La partida online usa una sesión exclusiva y reutiliza las reglas del juego presencial (HMAC, pistas, inventario y progreso).
- La modalidad online requiere una migración SQL (columna sesiones.modalidad), que se ejecuta una sola vez en Neon.
- Las aventuras online se crean con comandos de Flask (demo-online y demo-habitacion) ejecutados contra Neon con la URL directa, no la pooled, y con la misma RESPUESTA_SECRET que Render.
- Las fechas del seed.sql pasan a ser relativas a CURRENT_DATE para que los datos de ejemplo no se queden antiguos.

---

## 4. Asignación de tareas

| Tarea | Responsable | Evidencia |
|---|---|---|
| Interfaz web definitiva y separación presencial / online | Ferran | src/index.html, src/js/, src/css/ |
| Rutas de la modalidad online | Ferran | backend/app/rutas/online.py |
| Migración online y despliegue en Render + Neon | Ferran | render.yaml, guia_despliegue_web |
| UML actualizado y memoria final | Ferran | doc/uml_sprint3.md, doc/scrum/sprint4/entrega_final |
| Validación de Flask / PostgreSQL y conexión con Neon | David | backend/ |
| Crear en producción las aventuras online (demo-online y demo-habitacion) | David | Salida de los comandos |
| Fechas relativas en seed.sql y generación de sesiones | David | src/db/seed.sql, consulta SQL |
| Cuenta de administrador para la demostración | David | Tabla usuarios (Neon) |
| Acta de seguimiento | David | doc/scrum/sprint4/reunion2.md |
| Prueba de extremo a extremo en la web pública | Ferran y David | Capturas |
| Sprint Review | Ferran y David | doc/scrum/sprint4/review.md |

Todas las tareas se registran como issues asociados al milestone Sprint 4 de GitHub.

---

## 5. Riesgos y medidas

| Riesgo | Medida |
|---|---|
| Subir claves o contraseñas al repositorio | Usar variables de entorno en Render y en la sesión de PowerShell; el .env no se sube |
| Ejecutar comandos contra la base de datos equivocada | Comprobar el host de DATABASE_URL (debe ser neon.tech) antes de ejecutar nada |
| Cambiar RESPUESTA_SECRET y que dejen de valer las soluciones | Usar siempre el mismo valor que Render y no cambiarlo mientras haya retos |
| Borrar los datos de producción | No ejecutar schema.sql, seed.sql ni reinicializar la base de datos de Neon |
| Sesiones del seed con fechas pasadas | Fechas relativas a CURRENT_DATE y generación de sesiones nuevas |
| Cambios locales que impidan actualizar el repositorio | Guardar los cambios con git stash antes de hacer git pull |
| Falta de tiempo antes de la entrega | Desplegar primero y añadir la modalidad online de forma incremental |

---

## 6. Criterios de aceptación

- La web y la API responden desde la URL pública de Render.
- Los datos se guardan y persisten en la base de datos de Neon.
- Un jugador puede registrarse, reservar una sesión presencial y jugar una partida.
- Un jugador puede jugar una aventura online y recuperar su progreso al volver a entrar.
- La API rechaza operaciones sin permisos o que violen las reglas de negocio.
- Ninguna clave ni contraseña aparece en GitHub.
- Los commits e issues reflejan el trabajo realmente terminado.

---

## 7. Acuerdos

- Ferran se encarga del frontend, la modalidad online, la migración y el despliegue; David valida el backend y crea los datos y las aventuras en producción.
- Cualquier cambio en nombres de campos, rutas o en el frontend se acuerda entre los dos antes de programarlo.
- Las claves de producción se comparten solo por privado y nunca se escriben en el repositorio.
- Dentro de dos días se hace una reunión de seguimiento para revisar el despliegue y las aventuras online.
- En el Sprint Review se hará una demo completa desde la web pública: registro, reserva, partida presencial y partida online.
