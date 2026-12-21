from flask import Blueprint

pta3_bp = Blueprint("pta3", __name__, static_folder="../static", static_url_path="/static")

from app.systems.pta3.routes import pokedex