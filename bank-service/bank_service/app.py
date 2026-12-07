from dotenv import load_dotenv
from flask import Flask

from bank_service.controllers.bank_controller import register_bank_controller
from bank_service.controllers.bank_page_controller import register_bank_page_controller
from bank_service.logging_config import configure_logging
from bank_service.middleware.error_handler import register_error_handlers


# Builds the Flask app (Flask finds this function by its name when running "flask --app bank_service.app run")
def create_app() -> Flask:
    load_dotenv()  # reads .env when running locally; existing environment variables win
    configure_logging()

    app = Flask(__name__)

    register_error_handlers(app)
    register_bank_controller(app)
    register_bank_page_controller(app)

    return app
