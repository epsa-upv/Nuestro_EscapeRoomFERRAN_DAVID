"""Aventura online ambientada en una habitación/aula, sin material obligatorio.

Ejecutar una vez con las credenciales de Neon y RESPUESTA_SECRET de Render:
    flask --app run demo-habitacion

No modifica El Archivo Cifrado ni partidas ya iniciadas. Idempotente.
"""
import click

from .db import commit, ejecutar, una, valor
from .juego import funciones, hash_respuesta

NOMBRE = "La habitación cerrada (ONLINE)"


def cargar_habitacion():
    sala = una("SELECT id FROM salas WHERE nombre=:nombre", nombre=NOMBRE)
    if sala and una("SELECT id FROM retos WHERE sala_id=:id LIMIT 1", id=sala["id"]):
        return {"sala_id": sala["id"], "retos_creados": 0, "existente": True}

    sala_id = sala["id"] if sala else valor("""
        INSERT INTO salas (nombre, tematica, dificultad, duracion_minutos, capacidad, activa)
        VALUES (:nombre, 'MISTERIO EN CASA Y EN CLASE', 'MEDIA', 35, 4, TRUE)
        RETURNING id
    """, nombre=NOMBRE)
    compat = funciones()

    def reto(orden, titulo, descripcion, tipo, respuesta=None, requisito=None, objeto=None):
        columnas = "sala_id, orden, titulo, descripcion, tipo, respuesta_hash"
        valores = ":s, :o, :titulo, :descripcion, :tipo, :hash"
        parametros = dict(s=sala_id, o=orden, titulo=titulo, descripcion=descripcion,
                          tipo=tipo, hash=hash_respuesta(respuesta) if respuesta else None)
        if compat["objeto_requerido"]:
            columnas += ", objeto_requerido_id"
            valores += ", :obj"
            parametros["obj"] = objeto
        reto_id = valor(f"INSERT INTO retos ({columnas}) VALUES ({valores}) RETURNING id", **parametros)
        if requisito:
            ejecutar("""INSERT INTO dependencias_reto (sala_id, reto_id, prerequisito_id)
                       VALUES (:s, :r, :p)""", s=sala_id, r=reto_id, p=requisito)
        return reto_id

    def pista(reto_id, descripcion):
        ejecutar("""INSERT INTO pistas (reto_id, orden, contenido, penalizacion_segundos)
                   VALUES (:r, 1, :descripcion, 30)""", r=reto_id, descripcion=descripcion)

    # Cada escena invita a interactuar con el entorno real, pero proporciona
    # una pista textual completa para que un alumno pueda jugar sin material.
    a = reto(1, "La puerta del aula", """Estás encerrado en una habitación. Busca una puerta cerca de ti
(o imagina la de una clase). En la puerta del juego hay una nota: «La primera clave es el número de letras de PUERTA».
¿Cuál es el código de la cerradura? Escribe solo el número.""", "CODIGO", "6")
    pista(a, "Cuenta las letras de P-U-E-R-T-A.")

    tipo_b = "OPCION" if compat["opciones"] else "TEXTO"
    b = reto(2, "El pupitre abandonado", """Mira tu mesa o un pupitre cercano. El mensaje dice:
«Necesito un objeto con una mina de grafito que sirva para escribir la contraseña».
¿Qué objeto debes buscar? Si no lo tienes a mano, puedes deducirlo de la descripción.""",
             tipo_b, "Lápiz", requisito=a)
    if compat["opciones"]:
        for orden, opt in enumerate(("Goma", "Lápiz", "Regla"), 1):
            ejecutar("INSERT INTO opciones_reto (reto_id, orden, texto) VALUES (:r, :o, :texto)",
                     r=b, o=orden, texto=opt)
    pista(b, "Puede tener una mina de grafito y una goma en el extremo.")

    c = reto(3, "Las ventanas de la clase", """Busca una ventana en tu habitación o en el aula.
Si no hay, dibuja tres ventanas imaginarias en un papel. Cada una tiene cuatro cristales.
Para abrir la siguiente puerta, ¿cuántos cristales hay entre las tres ventanas? Escribe el número.""",
             "CODIGO", "12", requisito=b)
    pista(c, "Multiplica las tres ventanas por sus cuatro cristales: 3 × 4.")

    total = 3
    if compat["objeto_requerido"] and compat["desbloqueo_objetos"]:
        llave_id = valor("""INSERT INTO objetos (sala_id, nombre, descripcion, reto_desbloqueo_id)
                           VALUES (:s, 'Tarjeta de salida',
                           'Tarjeta virtual encontrada tras resolver las ventanas.', :reto)
                           RETURNING id""", s=sala_id, reto=c)
        reto(4, "Abre la última puerta", """Has descubierto la puerta de salida.
Recoge la «Tarjeta de salida» en el apartado de objetos disponibles, y úsala desde el reto para escapar.
No hace falta ningún objeto real.""", "OBJETO", requisito=c, objeto=llave_id)
        total = 4
    commit()
    return {"sala_id": sala_id, "retos_creados": total, "existente": False}


def registrar_demo_habitacion(app):
    @app.cli.command("demo-habitacion")
    def demo_habitacion():
        """Crea una aventura online de habitación/aula sin borrar datos."""
        resultado = cargar_habitacion()
        click.echo(f"Sala {resultado['sala_id']}; retos creados: {resultado['retos_creados']}; "
                   f"ya existía: {resultado['existente']}")
