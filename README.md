# Nuestro_EscapeRoomFERRAN_DAVID

# EscapeHub — Sistema de creación y gestión de Escape Rooms

Proyecto de **Ingeniería del Software** (UPV, Campus d'Alcoi, curso 2026/27).  
**Equipo:** Ferran y David · **Metodología:** Scrum (un milestone de GitHub por sprint).

Los jugadores se registran, reservan sesiones y juegan partidas resolviendo retos con pistas. El administrador gestiona salas, sesiones, retos, pistas, objetos y resultados.

## Arquitectura

```text
Navegador (HTML + CSS + JS)  ──fetch / JSON──►  Flask (/api)  ──SQLAlchemy──►  PostgreSQL
```

Flask sirve la web y la API desde el mismo origen: todo se abre en <http://127.0.0.1:5000>.

## Estructura del repositorio

```text
backend/            Servidor Flask (API REST) y pruebas automáticas
src/                Interfaz web (index.html, css/, js/)
src/db/             Scripts SQL: esquema, datos de prueba, ampliación y migración
doc/ers/            Especificación de requisitos y casos de uso
doc/                Modelo de datos, contrato REST, diagramas UML y notas del backend
doc/scrum/          Actas, informes semanales y Sprint Reviews de cada sprint
docker-compose.yml  Base de datos PostgreSQL lista para usar
```

## Puesta en marcha rápida

1. **Base de datos:** `docker compose up -d` (o con pgAdmin, ver `backend/README.md`).
2. **Servidor** (PowerShell, en `backend/`):
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   copy .env.example .env      # cambia las claves; con Docker usa el puerto 5433
   flask --app run demo --sesion-ahora
   python run.py
   ```
3. Abrir <http://127.0.0.1:5000>.

Pruebas: `python -m pytest` dentro de `backend/` (73 pruebas).

## Documentación por sprint

| Sprint | Contenido | Documentos |
|---|---|---|
| 1 | Requisitos (ERS), casos de uso y prototipo | `doc/ers/`, `doc/scrum/sprint1/` |
| 2 | Modelo de datos y tablas SQL | `doc/modelo_datos.md`, `src/db/schema.sql`, `doc/scrum/sprint2/` |
| 3 | Recursos REST, diagramas UML e implementación | `doc/api_rest.md`, `doc/uml_sprint3.md`, `doc/backend_sprint3.md`, `backend/`, `doc/scrum/sprint3/` |
