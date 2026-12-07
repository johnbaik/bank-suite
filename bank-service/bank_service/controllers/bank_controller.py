from flask import Blueprint, Flask, jsonify, request, url_for

from bank_service.dtos.bank_request import BankRequest
from bank_service.dtos.bank_response import BankResponse
from bank_service.exceptions.validation_error import ValidationError
from bank_service.models.bank import Bank
from bank_service.repositories.bank_repository import BankRepository
from bank_service.services.bank_service import BankService
from bank_service.validators.bank_validator import BankValidator


# Reads the JSON body into a BankRequest; 400 if the body is not a JSON object (e.g. a list or null)
def _read_bank_request() -> BankRequest:
    data = request.get_json()
    if not isinstance(data, dict):
        raise ValidationError(["Request body must be a JSON object."])
    return BankRequest(name=data.get("name"), location=data.get("location"))


# REST API for banks, version 1: /api/v1/banks. Builds its service and registers its routes on the app.
def register_bank_controller(app: Flask) -> None:
    service = BankService(BankRepository())
    validator = BankValidator()
    blueprint = Blueprint("banks_v1", __name__, url_prefix="/api/v1/banks")

    # GET /api/v1/banks -> 200 + list
    @blueprint.get("")
    def get_all():
        banks = service.get_all()
        return jsonify([BankResponse(id=b.id, name=b.name, location=b.location) for b in banks])

    # GET /api/v1/banks/<id> -> 200 + bank (404 handled by the error handler)
    @blueprint.get("/<int:bank_id>")
    def get_by_id(bank_id: int):
        bank = service.get_by_id(bank_id)
        return jsonify(BankResponse(id=bank.id, name=bank.name, location=bank.location))

    # POST /api/v1/banks -> 201 + new id + Location header pointing to the new bank (400 if invalid)
    @blueprint.post("")
    def create():
        bank_request = _read_bank_request()
        validator.validate(bank_request)

        new_id = service.create(bank_request.name, bank_request.location)

        location = url_for(".get_by_id", bank_id=new_id)
        return jsonify({"id": new_id}), 201, {"Location": location}

    # PUT /api/v1/banks/<id> -> 200 + updated bank (replaces name and location; 400 if invalid)
    @blueprint.put("/<int:bank_id>")
    def update(bank_id: int):
        bank_request = _read_bank_request()
        validator.validate(bank_request)

        bank = service.update(Bank(id=bank_id, name=bank_request.name, location=bank_request.location))

        return jsonify(BankResponse(id=bank.id, name=bank.name, location=bank.location))

    # DELETE /api/v1/banks/<id> -> 204, no body
    @blueprint.delete("/<int:bank_id>")
    def delete(bank_id: int):
        service.delete(bank_id)
        return "", 204

    app.register_blueprint(blueprint)
