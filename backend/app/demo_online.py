"""Aventura digital autoguiada y repetible: `flask --app run demo-online`.

No cambia contraseñas ni destruye datos. Se guarda con HMAC desde el backend.
"""
import click
from .db import commit, ejecutar, una, valor
from .juego import hash_respuesta, funciones

NOMBRE = 'El Archivo Cifrado (ONLINE)'


def cargar_aventura_online():
    sala = una('SELECT id FROM salas WHERE nombre=:n', n=NOMBRE)
    if sala and una('SELECT id FROM retos WHERE sala_id=:s LIMIT 1', s=sala['id']):
        return {'sala_id': sala['id'], 'retos_creados': 0, 'existente': True}
    if sala:
        sala_id = sala['id']
    else:
        sala_id = valor("""INSERT INTO salas
              (nombre, tematica, dificultad, duracion_minutos, capacidad, activa)
              VALUES (:n, 'MISTERIO DIGITAL', 'MEDIA', 40, 4, TRUE) RETURNING id""", n=NOMBRE)

    def reto(orden, titulo, descripcion, tipo, respuesta=None, requisito=None, objeto=None):
        cols = 'sala_id, orden, titulo, descripcion, tipo, respuesta_hash'
        vals = ':s, :o, :t, :d, :tipo, :h'
        params = dict(s=sala_id, o=orden, t=titulo, d=descripcion, tipo=tipo,
                      h=hash_respuesta(respuesta) if respuesta else None)
        if funciones()['objeto_requerido']:
            cols += ', objeto_requerido_id'
            vals += ', :obj'
            params['obj'] = objeto
        reto_id = valor(f'INSERT INTO retos ({cols}) VALUES ({vals}) RETURNING id', **params)
        if requisito:
            ejecutar('INSERT INTO dependencias_reto (sala_id, reto_id, prerequisito_id) VALUES (:s,:r,:p)',
                     s=sala_id, r=reto_id, p=requisito)
        return reto_id

    def pista(reto_id, pista_texto):
        ejecutar('INSERT INTO pistas (reto_id, orden, contenido, penalizacion_segundos) VALUES (:r, 1, :t, 30)',
                 r=reto_id, t=pista_texto)

    # Todos los acertijos tienen sus pistas y datos en la pantalla, sin material físico.
    a = reto(1, 'El mensaje invertido',
             'En la terminal aparece el mensaje «EVALL». Para abrir el primer archivo, escribe esa palabra al revés.',
             'TEXTO', 'LLAVE')
    pista(a, 'Empieza por la última letra y acaba por la primera.')
    b = reto(2, 'El código de acceso',
             'El teclado digital muestra la secuencia 2, 4, 8, 16. ¿Qué número sigue? Introduce solo el número.',
             'CODIGO', '32', requisito=a)
    pista(b, 'Cada número es el doble del anterior.')
    c = reto(3, 'El archivo misterioso',
             'En los registros lees: «El único planeta rojo del sistema solar». ¿De cuál se trata?',
             'OPCION' if funciones()['opciones'] else 'TEXTO', 'Marte', requisito=b)
    if funciones()['opciones']:
        for orden, opt in enumerate(('Venus', 'Marte', 'Júpiter'), 1):
            ejecutar('INSERT INTO opciones_reto (reto_id, orden, texto) VALUES (:r,:o,:t)', r=c, o=orden, t=opt)
    pista(c, 'Está asociado al dios romano de la guerra.')
    count = 3
    f = funciones()
    if f['objeto_requerido'] and f['desbloqueo_objetos']:
        llave = valor('''INSERT INTO objetos (sala_id, nombre, descripcion, reto_desbloqueo_id)
                        VALUES (:s, 'Tarjeta digital', 'Una tarjeta virtual para abrir la última puerta.', :r)
                        RETURNING id''', s=sala_id, r=c)
        reto(4, 'La puerta final',
             'Has descifrado los archivos. Recoge la «Tarjeta digital» del inventario y úsala para abrir la puerta.',
             'OBJETO', requisito=c, objeto=llave)
        count += 1
    commit()
    return {'sala_id': sala_id, 'retos_creados': count, 'existente': False}


def registrar_demo_online(app):
    @app.cli.command('demo-online')
    def demo_online():
        """Crear la sala ONLINE jugable, sin modificar datos existentes."""
        resultado = cargar_aventura_online()
        click.echo(f"Sala {resultado['sala_id']}; retos creados: {resultado['retos_creados']}; "
                   f"ya existía: {resultado['existente']}")
