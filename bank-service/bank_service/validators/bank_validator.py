from bank_service.dtos.bank_request import BankRequest
from bank_service.exceptions.validation_error import ValidationError

# Same as VARCHAR(100) in the banks table
MAX_LENGTH = 100


# Adds a message to errors if the value is missing, blank, not text, or too long
def _check(value, field: str, errors: list[str]) -> None:
    if value is None or (isinstance(value, str) and not value.strip()):
        errors.append(f"{field} is required.")
    elif not isinstance(value, str):
        errors.append(f"{field} must be text.")
    elif len(value) > MAX_LENGTH:
        errors.append(f"{field} must be at most {MAX_LENGTH} characters.")


# Checks a BankRequest before it reaches the service
class BankValidator:

    # Raises ValidationError with every problem found; does nothing if the request is valid
    def validate(self, bank_request: BankRequest) -> None:
        errors: list[str] = []

        _check(bank_request.name, "Name", errors)
        _check(bank_request.location, "Location", errors)

        if errors:
            raise ValidationError(errors)
