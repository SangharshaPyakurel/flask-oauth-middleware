from flask import Blueprint, redirect, url_for, session, jsonify
from app.extensions import oauth
from authlib.integrations.base_client.errors import OAuthError
from app.extensions import oauth

auth_bp = Blueprint("auth", __name__, url_prefix="/auth")

SUPPORTED_PROVIDERS = ["google", "github"]

@auth_bp.route("/login/<provider>")
def login(provider):
    if provider not in SUPPORTED_PROVIDERS:
        return jsonify({
            "success": False,
            "message": "Unsupported provider"
        }), 400
    client = oauth.create_client(provider)
    if client is None:
        return jsonify({
            "success": False,
            "message": "OAuth client not configured"
        }), 500
    redirect_uri = url_for("auth.callback", provider=provider, _external=True)
    # CREATE CALLBACK URL
    return client.authorize_redirect(redirect_uri)
    # return client.authorize_redirect(
    # redirect_uri,
    # prompt="select_account")

# provider redirect user here after login.
@auth_bp.route("/callback/<provider>")
def callback(provider):
    if provider not in SUPPORTED_PROVIDERS:
        return jsonify({
            "success": False,
            "message": "Unsupported provider"
        }), 400
    client = oauth.create_client(provider)
    if client is None:
        return jsonify({
            "success": False,
            "message": "OAuth client not configured"
        }), 500
    try:
        token = client.authorize_access_token()   # READ AUTHORIZATION CODE FROM CALLBACK URL
        if provider == "google":
            user = get_google_user(token)
        elif provider == "github":
            user = get_github_user(token)
        else:
            return jsonify({
                "success": False,
                "message": "Unsupported provider"
            }), 400
        session.permanent = True
        session["user"] = user
        return redirect(url_for("main.dashboard"))
    except OAuthError as error:
        return jsonify({
            "success": False,
            "message": "OAuth authentication failed",
            "error": error.error
        }),400
    except Exception as error:
        return jsonify({
            "success": False,
            "message": "Unexpected Authentication Error",
            "error": str(error)
        }), 500

@auth_bp.route("/me")
def me():
    user = session.get("user")
    if not user:
        return jsonify({
            "success": False,
            "message": "Not Authenticated"
        }), 401
    return jsonify({
        "success": True,
        "user": user
    }) 


@auth_bp.route("/logout")
def logout():
    session.clear()
    # return jsonify({
    #     "success": True,
    #     "message": "Logged out successfully"
    # })
    return redirect(url_for("main.login_page"))

def get_google_user(token):
    user_info = token.get("userinfo")
    if not user_info:
        raise ValueError("Google user info not found in token") 
    return{
        "provider": "google",
        "id": user_info.get("sub"),
        "name": user_info.get("name"),
        "email": user_info.get("email"),
        "picture": user_info.get("picture")
    }

def get_github_user(client):
    github_user = client.get("user").json()
    emails = client.get("user/emails").json()

    primary_email = next(
        (
            email.get("email")
            for email in emails
            if email.get("primary") and email.get("verified")
        ),
        None
    )

    return {
        "provider": "github",
        "id": github_user.get("id"),
        "email": primary_email,
        "name": github_user.get("name") or github_user.get("login"),
        "picture": github_user.get("avatar_url"),
    }