# EscapeHub — SPRINT4 · Sprint Review

**Fecha:** 09/12/2026 · **Asistentes:** Ferran y David · **Estado:** Revisión realizada.

## Objetivos del sprint

Finalización de interfaz, lógica cliente-servidor y documentación:

- Interfaz web definitiva, con la modalidad presencial (reservas) separada de la nueva modalidad online.
- Lógica cliente-servidor estable: Flask + SQLAlchemy con PostgreSQL, y el frontend siempre a través de la API REST.
- Aplicación desplegada en Internet: **Render** (Flask + Gunicorn) con la base de datos en **Neon** (PostgreSQL en la nube).
- Dos aventuras online creadas en producción: *El Archivo Cifrado (ONLINE)* y *La habitación cerrada (ONLINE)*, con 4 retos cada una.
- Datos de demostración actualizados (sesiones con fechas actuales) y documentación final.

## Demostración

Realizada desde la web pública `https://escapehub-pa7v.onrender.com`:

1. **Registro y login.** Se registra un jugador nuevo y se inicia sesión. La contraseña se guarda con hash y sal, y la cuenta se bloquea tras 3 intentos fallidos. ✔
2. **Salas y sesiones.** Catálogo con las salas presenciales y las online. Las sesiones disponibles se filtran por sala y fecha (la fecha es obligatoria). ✔
3. **Reserva y cancelación.** Se reserva una sesión presencial y aparece en "Mis reservas". Se cancela respetando la regla de 24 horas. Las sesiones pasadas no se pueden reservar. ✔
4. **Creación e inicio de partida.** Partida presencial creada desde una reserva activa e iniciada dentro de la ventana permitida (desde 15 minutos antes). La partida online se crea e inicia con un solo clic, en una sesión exclusiva. ✔
5. **Retos, pistas e inventario.** Retos de las salas online resueltos con validación HMAC en el servidor. Se usan pistas con penalización y se recogen y usan objetos del inventario. ✔
6. **Resultado, persistencia y permisos.** La partida termina como SUPERADA y se guarda el resultado. Al salir y volver a entrar se conserva el progreso. Una cuenta ADMIN no puede reservar ni jugar, y un jugador no puede usar el panel de administración. ✔

## Evidencias

- **URL pública:** https://escapehub-pa7v.onrender.com
- **Base de datos:** Neon (PostgreSQL), con la migración online aplicada.
- **Aventuras online creadas en producción:**
  - `flask --app run demo-online` → `Sala 6; retos creados: 4; ya existía: False`
  - `flask --app run demo-habitacion` → `Sala 7; retos creados: 4; ya existía: False`
- **Tests:** 73 pruebas automáticas del backend (`python -m pytest`) superadas sobre la base de datos de pruebas `escapehub_test`. La captura está en `doc/scrum/sprint3/img/01_pruebas_73_passed.png`.
- **Capturas de la integración:** en `doc/scrum/sprint3/img/` (registro, contraseña cifrada, bloqueo, sala creada, reservas y partida superada).
- **Seguridad:** `DATABASE_URL`, `SECRET_KEY` y `RESPUESTA_SECRET` están en las variables de entorno de Render. El `.env` no se sube a GitHub.

## Resultado y observaciones del profesor

**Resultado del equipo:** se cumple el objetivo del Sprint 4. EscapeHub funciona en producción con las modalidades presencial y online, y la documentación está completa.

**Observaciones del profesor:** [Rellenar después de la revisión.]

## Trabajo pendiente

| Pendiente | Responsable |
|---|---|
| Renovar la contraseña de Neon y la `SECRET_KEY` de Render, y actualizar `DATABASE_URL` en Render. La `RESPUESTA_SECRET` **no** se cambia. | Ferran |
| Comprobar en producción el arreglo del selector de sala al crear retos (que el `reset()` no borre la sala) | Ferran |
| Repetir `python -m pytest` con la versión final y anotar la fecha y el resultado | David |
| Añadir capturas de la web pública y de la modalidad online a la memoria final | Ferran y David |
| Revisar las cuentas y contraseñas de demostración antes de la entrega | Ferran y David |
| Preparar la exposición final | Ferran y David |
