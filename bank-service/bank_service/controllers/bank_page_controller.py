import logging

from flask import Blueprint, Flask, redirect, render_template, request, url_for

from bank_service.dtos.bank_request import BankRequest
from bank_service.exceptions.not_found_error import NotFoundError
from bank_service.exceptions.validation_error import ValidationError
from bank_service.repositories.bank_repository import BankRepository
from bank_service.services.bank_service import BankService
from bank_service.validators.bank_validator import BankValidator

logger = logging.getLogger(__name__)


# HTML pages for banks: list, details and the "add bank" form. Builds its service and registers its routes on the app.
def register_bank_page_controller(app: Flask) -> None:
    service = BankService(BankRepository())
    validator = BankValidator()
    blueprint = Blueprint("bank_pages", __name__, url_prefix="/banks")

    # GET / -> redirect to the bank list
    @app.get("/")
    def home():
        return redirect(url_for("bank_pages.list_banks"))

    # GET /banks -> list of all banks
    @blueprint.get("")
    def list_banks():
        return render_template("banks/list.html", banks=service.get_all())

    # GET /banks/<id> -> details of one bank
    @blueprint.get("/<int:bank_id>")
    def bank_details(bank_id: int):
        return render_template("banks/detail.html", bank=service.get_by_id(bank_id))

    # GET /banks/new -> empty "add bank" form
    @blueprint.get("/new")
    def new_bank_form():
        return render_template("banks/new.html", form={})

    # POST /banks -> create the bank from the form, then redirect to its page (form shown again if invalid)
    @blueprint.post("")
    def create_bank():
        bank_request = BankRequest(name=request.form["name"], location=request.form["location"])
        validator.validate(bank_request)

        new_id = service.create(bank_request.name, bank_request.location)

        return redirect(url_for(".bank_details", bank_id=new_id))

    # Bank not found on these pages -> HTML 404 page instead of the API's JSON
    @blueprint.errorhandler(NotFoundError)
    def bank_not_found(error: NotFoundError):
        logger.warning("%s %s: %s", request.method, request.path, error)
        return render_template("not_found.html", message=str(error)), 404

    # Invalid form -> show the form again with the errors and what the user typed
    @blueprint.errorhandler(ValidationError)
    def invalid_form(error: ValidationError):
        logger.warning("%s %s: %s", request.method, request.path, error)
        return render_template("banks/new.html", errors=error.errors, form=request.form), 400

    app.register_blueprint(blueprint)
