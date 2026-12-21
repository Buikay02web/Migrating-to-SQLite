
from flask import jsonify


def format_response(success, message, data=None, status_code=200):
    response = {
        "success": success,
        "message": message,
        "data": data
    }

    return jsonify(response), status_code


def success_response(message="Request successful", data=None, status_code=200):
    return format_response(True, message, data, status_code)


def not_found_response(message="Resource not found"):
    return format_response(False, message, None, 404)


def bad_request_response(message="Invalid request"):
    return format_response(False, message, None, 400)
