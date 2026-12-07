import logging

from flask import Flask, jsonify, request
from werkzeug.exceptions import HTTPException

from bank_service.exceptions.not_found_error import NotFoundError
from bank_service.exceptions.validation_error import ValidationError

logger = logging.getLogger(__name__)


# Error response in Problem Details format (RFC 7807)
def _problem(status: int, title: str, detail: str):
    response = jsonify({"type": "about:blank", "title": title, "status": status, "detail": detail})
    response.status_code = status
    response.content_type = "application/problem+json"
    return response


# Global exception handling
def register_error_handlers(app: Flask) -> None:

    # Our NotFoundError -> 404
    @app.errorhandler(NotFoundError)
    def handle_not_found(error: NotFoundError):
        logger.warning("%s %s: %s", request.method, request.path, error)
        return _problem(404, "Not Found", str(error))

    # Our ValidationError -> 400 with the problems found
    @app.errorhandler(ValidationError)
    def handle_validation_error(error: ValidationError):
        logger.warning("%s %s: %s", request.method, request.path, error)
        return _problem(400, "Bad Request", str(error))

    # Flask's own HTTP errors (unknown URL 404, wrong method 405, bad JSON 400, ...) keep their status
    @app.errorhandler(HTTPException)
    def handle_http_error(error: HTTPException):
        logger.warning("%s %s: %s", request.method, request.path, error)
        return _problem(error.code, error.name, error.description)

    # Anything else -> 500 with a generic message; the error and stack trace go only to the log
    @app.errorhandler(Exception)
    def handle_unexpected_error(error: Exception):
        logger.exception("%s %s: %s", request.method, request.path, error)
        return _problem(500, "Internal Server Error", "An unexpected error occurred.")
