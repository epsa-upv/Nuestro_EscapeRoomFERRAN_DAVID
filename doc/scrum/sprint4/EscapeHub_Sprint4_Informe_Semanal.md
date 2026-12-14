# Informe semanal — Sprint 4

**Proyecto:** EscapeHub — Sistema de creación y gestión de Escape Rooms  
**Equipo:** Ferran y David  
**Periodo:** Sprint 4 (seguimiento documentado el 09/12/2026)  
**Fecha de revisión:** 09/12/2026 (Sprint Review)

## 1. Objetivo

Finalizar y estabilizar EscapeHub, publicar la aplicación y su base de datos en la nube, incorporar una modalidad de juego online independiente de las reservas presenciales y completar la documentación de la entrega.

## 2. Trabajo planificado y seguimiento

| Trabajo | Responsable | Estado | Evidencia |
|---|---|---|---|
| Interfaz definitiva y separación de modalidades presencial y online | Ferran | Completado | `src/index.html`, `src/js/`, `src/css/` |
| Rutas de la modalidad online | Ferran | Completado | `backend/app/rutas/online.py` |
| Migración para distinguir sesiones online y presenciales | Ferran | Completado | Migración SQL aplicada en Neon (`sesiones.modalidad`) |
| Despliegue público con Render y Neon | Ferran | Completado | `https://escapehub-pa7v.onrender.com/`, configuración de Gunicorn |
| Actualización de UML y memoria final | Ferran | Documentado en la entrega | Documentación del proyecto y memoria final |
| Validación de Flask y PostgreSQL en producción | David | Completado | `backend/`, conexión a Neon |
| Creación de la aventura *El Archivo Cifrado (ONLINE)* | David | Completado | `demo-online`: sala 6, 4 retos creados |
| Creación de la aventura *La habitación cerrada (ONLINE)* | David | Completado | `demo-habitacion`: sala 7, 4 retos creados |
| Actualización de datos de demostración y sesiones | David | Indicada como completada en la Sprint Review | `src/db/seed.sql` y comprobaciones de sesiones |
| Preparación de la cuenta de demostración | David | Indicada como completada en la Sprint Review | Usuarios de prueba en Neon |
| Comprobación de los flujos presencial y online | Ferran y David | Indicada como completada en la Sprint Review | Demostración descrita en `doc/scrum/sprint4/review.md` |
| Actas, seguimiento y Sprint Review | Ferran y David | Completado | `doc/scrum/sprint4/` |

## 3. Actividad de Ferran

- Finalización de la interfaz y separación visual de las partidas presenciales y las partidas online.
- Incorporación de la opción de iniciar una aventura online directamente desde la web, sin seleccionar una reserva presencial.
- Adaptación de los flujos del frontend para mostrar los retos y retomar el progreso de una partida.
- Integración de las rutas de la modalidad online y preparación de la migración necesaria para diferenciar tipos de sesión.
- Configuración y despliegue de EscapeHub en Render, utilizando Flask con Gunicorn y PostgreSQL alojado en Neon.
- Actualización de los diagramas y de la documentación final del proyecto.

## 4. Actividad de David

- Comprobación de la conexión del backend Flask/SQLAlchemy con la base de datos PostgreSQL de Neon.
- Ejecución de los comandos de Flask para cargar dos aventuras jugables en producción, con cuatro retos cada una.
- Configuración de las respuestas de los retos mediante la misma `RESPUESTA_SECRET` utilizada en Render, para mantener la validación HMAC.
- Actualización de los datos de demostración para evitar sesiones con fechas antiguas, según la documentación del sprint.
- Preparación de datos y cuentas necesarios para la demostración y revisión del funcionamiento del backend.
- Participación en las comprobaciones y en la documentación de seguimiento.

## 5. Reuniones

- **Sprint Planning:** 09/12/2026, de 16:30 a 17:15, según el acta de planificación.
- **Seguimiento:** se acordó realizar una revisión posterior del despliegue y de las aventuras online; no se indica en la información aportada la fecha ni el acta de su celebración.
- **Sprint Review:** 09/12/2026, según el documento de revisión facilitado.

## 6. Problemas y soluciones

- **Despliegue inicial fallido en Render:** Gunicorn no encontraba el módulo WSGI por un error en el nombre del archivo. Se corrigió a `wsgi.py` y el servicio pasó a estado `Live`.
- **Restricción de Render Free:** el plan gratuito no permite utilizar la consola Shell. David ejecutó los comandos de carga de aventuras desde su ordenador, conectado a Neon.
- **Sesiones de demostración desactualizadas:** se acordó utilizar fechas relativas a `CURRENT_DATE` y generar sesiones actuales.
- **Necesidad de juego completamente online:** se incorporó el inicio inmediato sin reserva presencial y una zona de juego separada, reutilizando la lógica existente de retos, pistas, objetos y progreso.
- **Consistencia de las respuestas:** los retos cargados desde Flask requieren la misma `RESPUESTA_SECRET` que el servidor desplegado para verificar los hashes HMAC.
- **Selector de sala en el formulario de retos:** se detectó que el reinicio del formulario también vaciaba el selector; se identificó la corrección necesaria para conservar la sala seleccionada.
- **Seguridad de credenciales:** al haberse compartido claves de conexión durante la configuración, se acordó renovar la contraseña de Neon y `SECRET_KEY` después de las pruebas, sin cambiar `RESPUESTA_SECRET` mientras haya retos creados con ella.

## 7. Resultado y pruebas

**Despliegue:** EscapeHub está accesible en `https://escapehub-pa7v.onrender.com/`, con Flask y Gunicorn en Render y PostgreSQL en Neon. La migración de la modalidad online se ejecutó correctamente.

**Aventuras online:** *El Archivo Cifrado (ONLINE)* y *La habitación cerrada (ONLINE)* fueron creadas en producción con cuatro retos cada una. Los comandos devolvieron, respectivamente, los identificadores de sala 6 y 7.

**Demostración funcional:** la Sprint Review proporcionada indica como verificados el registro e inicio de sesión, la consulta y reserva de sesiones, la creación de partidas, la resolución de retos con pistas e inventario, la persistencia del progreso y el control de permisos. Estas comprobaciones constan como realizadas en el documento de revisión.

**Pruebas automatizadas:** se mantienen como referencia las 73 pruebas superadas del backend durante el Sprint 3, con la evidencia indicada en `doc/scrum/sprint3/img/01_pruebas_73_passed.png`. No se aporta en este informe una nueva ejecución automatizada específica de la modalidad online.

## 8. Próximas acciones

- Incorporar a la entrega las capturas y resultados de las pruebas realizadas en producción, especialmente de una partida online completa.
- Comprobar que la memoria y la presentación reflejan las dos modalidades y el despliegue público.
- Rotar las credenciales de Neon y `SECRET_KEY` que se compartieron durante la configuración, manteniendo la compatibilidad de las respuestas HMAC.
- Revisar, si se aborda tras la entrega, las mejoras aún señaladas en la documentación: exportación CSV, medición del rendimiento y edición o borrado de pistas y objetos.
