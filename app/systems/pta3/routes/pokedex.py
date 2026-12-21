from flask import render_template
from flask_login import login_required

from app.systems.pta3.routes import pta3_bp

@pta3_bp.route("/pokedex")
@login_required
def pokedex_page():
    return render_template("pta3/pokedex.html")

@pta3_bp.route("/pokedex/<slug>")
@login_required
def pokemon_detail_page(slug):
    return render_template("pta3/pokemon_detail.html", slug=slug)