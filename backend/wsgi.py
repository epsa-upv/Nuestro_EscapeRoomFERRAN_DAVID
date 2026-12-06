"""Entrada WSGI para un servidor de producción como Gunicorn."""
from dotenv import load_dotenv
load_dotenv()
from app import create_app
app = create_app()
