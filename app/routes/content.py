from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required



content_bp = Blueprint("content", __name__)

@content_bp.route("/content")
@login_required
def library():
    return render_template("content/library.html")