# Acta de reunión – Seguimiento

**Proyecto:** Sistema de creación y gestión de Escape Rooms (EscapeHub)  
**Sprint:** Sprint 4  
**Tipo de reunión:** Reunión de seguimiento  
**Fecha:** 11/12/2026  
**Hora:** 17:00 – 17:40  
**Asistentes:** Ferran y David  
**Duración aproximada:** 40 minutos  

---

## 1. Objetivo de la reunión

Revisar el avance del Sprint 4, comprobar el despliegue y las aventuras online en la web pública, comentar las incidencias encontradas y acordar los últimos pasos antes del Sprint Review.

---

## 2. Estado de las tareas

| Tarea | Responsable | Estado |
|---|---|---|
| Interfaz web definitiva y separación presencial / online | Ferran | Completada |
| Rutas de la modalidad online | Ferran | Completada |
| Migración online ejecutada en Neon | Ferran | Completada |
| Despliegue en Render + Neon | Ferran | Completada |
| UML y memoria final | Ferran | Completada |
| Conexión del backend con Neon (URL directa) | David | Completada |
| Aventura «El Archivo Cifrado (ONLINE)» | David | Completada |
| Aventura «La habitación cerrada (ONLINE)» | David | Completada |
| Fechas relativas en seed.sql y sesiones nuevas | David | Completada |
| Cuenta de administrador para la demostración | David | Completada |
| Prueba de extremo a extremo en la web pública | Ferran y David | Completada |

---

## 3. Trabajo verificado

- La aplicación está publicada en https://escapehub-pa7v.onrender.com y la API responde bajo /api.
- flask --app run demo-online → «Sala 6; retos creados: 4; ya existía: False».
- flask --app run demo-habitacion → «Sala 7; retos creados: 4; ya existía: False».
- Las dos aventuras aparecen en el catálogo online y sus respuestas se validan correctamente con HMAC, lo que confirma que RESPUESTA_SECRET coincide con la de Render.
- Se generan sesiones disponibles para todas las salas activas sin duplicar las existentes.
- Las reservas presenciales y las partidas online aparecen por separado en la interfaz.

---

## 4. Incidencias

| Incidencia | Solución |
|---|---|
| El comando demo-online no existía: el git pull se había cancelado por un cambio local en app.js | Guardar el cambio con git stash y volver a hacer git pull |
| Al entrar en Neon con otra cuenta aparecía un proyecto vacío | Se identifica el proyecto correcto, creado por Ferran y con los datos de la aplicación |
| La URL copiada de Neon era la pooled | Se usa la URL directa (sin -pooler) para los comandos de mantenimiento |
| El .env local apuntaba a la base de datos local | Las variables de Neon y Render se ponen solo en la sesión de PowerShell, sin modificar el .env |
| «Mis reservas» aparecía vacía en una prueba | El código es correcto: se había elegido una sesión ya pasada o se usaba una cuenta ADMIN, que no puede reservar |
| El selector de sala se vaciaba al crear retos | Se guarda la sala antes del reset() del formulario y se vuelve a poner después |

---

## 5. Decisiones y compromisos

- Mantener la modalidad online como un tipo de partida separado de las reservas presenciales.
- No ejecutar schema.sql ni seed.sql, ni reinicializar la base de datos de producción.
- No cambiar RESPUESTA_SECRET mientras existan retos guardados.
- Renovar la contraseña de Neon y la SECRET_KEY de Render al terminar la fase de pruebas (Ferran).
- Incorporar las capturas de la web pública a la memoria final (Ferran y David).

---

## 6. Próximos pasos

| Tarea | Responsable |
|---|---|
| Preparar la demostración del Sprint Review desde la web pública | Ferran y David |
| Redactar el Sprint Review | Ferran y David |
| Revisar la memoria final y la presentación | Ferran y David |

---

## 7. Conclusión

El sprint avanza según lo previsto. La aplicación está desplegada, las dos aventuras online funcionan en producción y las incidencias encontradas están resueltas. El equipo está preparado para el Sprint Review.
