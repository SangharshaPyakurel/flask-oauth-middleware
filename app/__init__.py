from flask import Flask
from dotenv import load_dotenv
from app.config import Config 
from .extensions import oauth

def create_app():
    load_dotenv()
    app = Flask(__name__)
    app.config.from_object(Config)
    oauth.init_app(app)
    register_outh_clients(app)
    register_blueprints(app)
    return app
def register_outh_clients(app):
    if app.config["GOOGLE_CLIENT_ID"] and app.config["GOOGLE_CLIENT_SECRET"]:
        oauth.register(
            name="google",
            client_id=app.config["GOOGLE_CLIENT_ID"],
            client_secret=app.config["GOOGLE_CLIENT_SECRET"],
            server_metadata_url="https://accounts.google.com/.well-known/openid-configuration",
            client_kwargs={
                "scope": "openid email profile"
            },
        )
    if app.config["GITHUB_CLIENT_ID"] and app.config["GITHUB_CLIENT_SECRET"]:
        oauth.register(
            name="github",
            client_id=app.config["GITHUB_CLIENT_ID"],
            client_secret=app.config["GITHUB_CLIENT_SECRET"],
            access_token_url="https://github.com/login/oauth/access_token",
            authorize_url="https://github.com/login/oauth/authorize",
            api_base_url="https://api.github.com/",
            userinfo_endpoint="https://api.github.com/user",
            client_kwargs={
                "scope": "read:user user:email"
            },
        )
def register_blueprints(app):
    from app.auth.routes import auth_bp
    from app.main.routes import main_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(main_bp)