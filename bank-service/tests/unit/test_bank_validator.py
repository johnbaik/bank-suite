import pytest

from bank_service.dtos.bank_request import BankRequest
from bank_service.exceptions.validation_error import ValidationError
from bank_service.validators.bank_validator import BankValidator

# BankValidator: name and location must not be missing or blank


def it_accepts_a_name_and_location():
    # ARRANGE
    bank_request = BankRequest(name="Barclays", location="London")

    # ACT & ASSERT (no error raised)
    BankValidator().validate(bank_request)


@pytest.mark.parametrize("name", ["", "   ", None])
def it_rejects_a_blank_or_missing_name(name):
    # ARRANGE
    bank_request = BankRequest(name=name, location="London")

    # ACT
    with pytest.raises(ValidationError) as error:
        BankValidator().validate(bank_request)

    # ASSERT
    assert error.value.errors == ["Name is required."]


@pytest.mark.parametrize("location", ["", "   ", None])
def it_rejects_a_blank_or_missing_location(location):
    # ARRANGE
    bank_request = BankRequest(name="Barclays", location=location)

    # ACT
    with pytest.raises(ValidationError) as error:
        BankValidator().validate(bank_request)

    # ASSERT
    assert error.value.errors == ["Location is required."]


@pytest.mark.parametrize("name", [5, ["Barclays"]])
def it_rejects_a_name_that_is_not_text(name):
    # ARRANGE
    bank_request = BankRequest(name=name, location="London")

    # ACT
    with pytest.raises(ValidationError) as error:
        BankValidator().validate(bank_request)

    # ASSERT
    assert error.value.errors == ["Name must be text."]


@pytest.mark.parametrize("location", [5, ["London"]])
def it_rejects_a_location_that_is_not_text(location):
    # ARRANGE
    bank_request = BankRequest(name="Barclays", location=location)

    # ACT
    with pytest.raises(ValidationError) as error:
        BankValidator().validate(bank_request)

    # ASSERT
    assert error.value.errors == ["Location must be text."]


def it_accepts_a_name_and_location_of_exactly_100_characters():
    # ARRANGE
    bank_request = BankRequest(name="N" * 100, location="L" * 100)

    # ACT & ASSERT (no error raised)
    BankValidator().validate(bank_request)


def it_rejects_a_name_longer_than_100_characters():
    # ARRANGE
    bank_request = BankRequest(name="N" * 101, location="London")

    # ACT
    with pytest.raises(ValidationError) as error:
        BankValidator().validate(bank_request)

    # ASSERT
    assert error.value.errors == ["Name must be at most 100 characters."]


def it_rejects_a_location_longer_than_100_characters():
    # ARRANGE
    bank_request = BankRequest(name="Barclays", location="L" * 101)

    # ACT
    with pytest.raises(ValidationError) as error:
        BankValidator().validate(bank_request)

    # ASSERT
    assert error.value.errors == ["Location must be at most 100 characters."]


def it_reports_all_errors_together():
    # ARRANGE
    bank_request = BankRequest(name="", location="")

    # ACT
    with pytest.raises(ValidationError) as error:
        BankValidator().validate(bank_request)

    # ASSERT
    assert error.value.errors == ["Name is required.", "Location is required."]
