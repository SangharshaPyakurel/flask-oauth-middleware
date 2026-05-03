from flask import Blueprint, render_template, session,  jsonify
from app.auth.decorators import login_required  

main_bp = Blueprint("main", __name__)

@main_bp.route("/")
def login_page():
    if "user" in session:
        return render_template("dashboard.html", user=session["user"])
    return render_template("login.html")
@main_bp.route("/dashboard")
@login_required
def dashboard():
    return render_template("dashboard.html", user=session["user"])

@main_bp.get("/api/health")
def health():
    return jsonify({
        "success": True,
        "message": "API is healthy"
    })

@main_bp.get("/protected")
@login_required
def protected():
    return jsonify({
        "success": True,
        "message": "You are authenticated and can access this protected route",
        "user": session.get["user"]
    })