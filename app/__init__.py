from flask import Flask
from app.config import Config
from app.extensions import db, migrate, login_manager, csrf





def create_app(test_config=None):
    app = Flask(__name__)

    app.config.from_object(Config)
    if test_config is not None:
        app.config.update(test_config)


    db.init_app(app)
    migrate.init_app(app, db)
    csrf.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = "auth.login"

    from app.models import User, Ruleset, Campaign, CampaignMembership, Character, ContentSource, ContentEntry, ContentVersion
    from app.systems import PokemonSpecies, PokemonFamily
    
    

    @login_manager.user_loader
    def load_user(user_id):
        return db.session.get(User, int(user_id))

    #Routes Blueprints
    from app.routes import auth_bp, dashboard_bp, content_bp
    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(content_bp)

    #Systems Blueprints
    from app.systems.pta3.routes import pta3_bp
    app.register_blueprint(pta3_bp, url_prefix="/pta3")

    #API Blueprints
    from app.api import api_v1
    app.register_blueprint(api_v1)


    return app