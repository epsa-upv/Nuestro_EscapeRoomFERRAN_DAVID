"""Modalidad online: crea una sesión exclusiva y arranca una partida individual.

No se aceptan usuario_id ni sesión_id del navegador. Se reutilizan las mismas
reglas de reto, HMAC, inventario, pistas y progreso del juego presencial.
Requiere migracion_online.sql (columna sesiones.modalidad).
"""
from flask import Blueprint, g, jsonify
from ..auth import jugador_requerido
from ..db import commit, ejecutar, todas, una, valor
from ..errores import conflicto, no_encontrado, regla
from .. import validacion as v
from .partidas import _detalle, _finalizar, SELECT

bp = Blueprint("online", __name__)


@bp.get("/online/salas")
def salas_online():
    """El catálogo de juego online solo incluye salas activas con retos."""
    return jsonify(todas("""SELECT sa.id, sa.nombre, sa.tematica, sa.dificultad,
                                sa.duracion_minutos,
                                (SELECT COUNT(*) FROM retos re WHERE re.sala_id=sa.id AND re.activo) AS total_retos
                         FROM salas sa WHERE sa.activa AND sa.nombre LIKE '% (ONLINE)'
                           AND EXISTS (SELECT 1 FROM retos re WHERE re.sala_id=sa.id AND re.activo)
                         ORDER BY sa.id"""))


@bp.post("/online/partidas")
@jugador_requerido
def jugar_online():
    """Un clic crea reserva virtual, sesión exclusiva y partida EN_CURSO.

    La reserva se almacena para cumplir el modelo relacional existente. La
    sesión es ONLINE y no aparece como una plaza presencial disponible.
    """
    sala_id = v.entero(v.cuerpo(), "sala_id", minimo=1)
    # Evita dos partidas simultáneas de la misma sala cuando hay doble clic.
    valor("SELECT pg_advisory_xact_lock(:namespace, :sala)", namespace=27061, sala=sala_id)
    sala = una("""SELECT id, duracion_minutos FROM salas
                  WHERE id = :id AND activa AND nombre LIKE '% (ONLINE)' FOR UPDATE""", id=sala_id)
    if sala is None:
        raise no_encontrado("La sala online no existe o no está activa")
    if not una("SELECT 1 AS x FROM retos WHERE sala_id=:s AND activo LIMIT 1", s=sala_id):
        raise regla("Esta sala aún no tiene retos online configurados")

    actual = una(SELECT + """ WHERE se.modalidad='ONLINE' AND p.sala_id=:s
                      AND r.usuario_id=:u AND p.estado='EN_CURSO'
                      ORDER BY p.id DESC LIMIT 1 FOR UPDATE OF p""",
                 s=sala_id, u=g.usuario["id"])
    if actual:
        if actual["segundos_jugados"] <= actual["duracion_minutos"] * 60:
            # Se recupera el progreso de una partida ya iniciada; no se reinicia.
            commit()
            return jsonify(_detalle(actual["id"]))
        # Al volver tras vencer el tiempo se cierra la anterior y se puede reiniciar.
        _finalizar(actual, 'AGOTADA')

    # Cada partida obtiene una sesión propia (el modelo de Sprint 2 limita
    # a una reserva por sesión). Tiempos distintos, sin colisiones por sala.
    sesion_id = None
    for offset in range(60, 360):
        fecha_hora = una("""SELECT CAST(t AS date) AS fecha, CAST(t AS time) AS hora
                           FROM (SELECT date_trunc('second', now() AT TIME ZONE 'Europe/Madrid')
                                 + make_interval(secs => :offset) AS t) x""", offset=offset)
        if una("""SELECT 1 AS x FROM sesiones WHERE sala_id=:s
                   AND fecha=:f AND hora_inicio=:h""", s=sala_id,
               f=fecha_hora["fecha"], h=fecha_hora["hora"]):
            continue
        sesion_id = valor("""INSERT INTO sesiones (sala_id, fecha, hora_inicio, estado, modalidad)
                              VALUES (:s, :f, :h, 'RESERVADA', 'ONLINE') RETURNING id""",
                          s=sala_id, f=fecha_hora["fecha"], h=fecha_hora["hora"])
        break
    if not sesion_id:
        raise conflicto("Hay demasiadas partidas simultáneas; inténtalo de nuevo")

    reserva_id = valor("""INSERT INTO reservas (usuario_id, sesion_id, numero_jugadores)
                          VALUES (:u, :s, 1) RETURNING id""",
                       u=g.usuario["id"], s=sesion_id)
    partida_id = valor("""INSERT INTO partidas (reserva_id, sesion_id, sala_id, estado, inicio)
                          VALUES (:r, :s, :sala, 'EN_CURSO', now()) RETURNING id""",
                       r=reserva_id, s=sesion_id, sala=sala_id)
    ejecutar("""INSERT INTO progreso_retos (partida_id, sala_id, reto_id, estado)
               SELECT :p, re.sala_id, re.id,
                 CASE WHEN EXISTS (SELECT 1 FROM dependencias_reto d
                    JOIN retos prereq ON prereq.id=d.prerequisito_id AND prereq.activo
                    WHERE d.reto_id=re.id)
                    THEN 'BLOQUEADO' ELSE 'DISPONIBLE' END
               FROM retos re WHERE re.sala_id=:s AND re.activo""", p=partida_id, s=sala_id)
    commit()
    return jsonify(_detalle(partida_id)), 201
