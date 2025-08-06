# auth.py
from functools import wraps
from flask import request, jsonify

API_TOKEN = "secret-token-321987"

def api_authenticate(func):
    @wraps(func)
    def decorated(*args, **kwargs):
        auth_token = request.headers.get("X-API-KEY")
        if auth_token != API_TOKEN:
            return jsonify({"message": "Unauthorized"}), 401
        return func(*args, **kwargs)
    return decorated