from functools import wraps
from flask import session, redirect, url_for, request, jsonify

def login_required(view_func):
    @wraps(view_func)
    def wrapper(*args, **kwargs):
        if "user" not in session:
            if request.accept_mimetypes.accept_json:
                return jsonify({
                    "sucess": False,
                    "message": "Authentication Required"
                }), 401
            return redirect(url_for("main.login_page"))
        return view_func(*args, **kwargs)
    
    return wrapper