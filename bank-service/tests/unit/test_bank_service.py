from unittest.mock import Mock

import pytest

from bank_service.exceptions.not_found_error import NotFoundError
from bank_service.models.bank import Bank
from bank_service.services.bank_service import BankService

# BankService with a fake repository

BARCLAYS = Bank(id=1, name="Barclays", location="London")


def it_returns_all_banks_from_the_repository(repository: Mock):
    # ARRANGE
    repository.get_all.return_value = [BARCLAYS]

    # ACT
    banks = BankService(repository).get_all()

    # ASSERT
    assert banks == [BARCLAYS]


def it_returns_the_bank_with_the_given_id(repository: Mock):
    # ARRANGE
    repository.get_by_id.return_value = BARCLAYS

    # ACT
    bank = BankService(repository).get_by_id(1)

    # ASSERT
    assert bank == BARCLAYS


def it_throws_not_found_when_the_bank_does_not_exist(repository: Mock):
    # ARRANGE
    repository.get_by_id.return_value = None

    # ACT & ASSERT
    with pytest.raises(NotFoundError, match="Bank 9 not found"):
        BankService(repository).get_by_id(9)


def it_returns_the_new_id_when_creating_a_bank(repository: Mock):
    # ARRANGE
    repository.create.return_value = 5

    # ACT
    new_id = BankService(repository).create("BNP", "Paris")

    # ASSERT
    assert new_id == 5
    repository.create.assert_called_once_with("BNP", "Paris")


def it_returns_the_bank_when_the_update_succeeds(repository: Mock):
    # ARRANGE
    repository.update.return_value = True

    # ACT
    bank = BankService(repository).update(BARCLAYS)

    # ASSERT
    assert bank == BARCLAYS


def it_throws_not_found_when_updating_a_bank_that_does_not_exist(repository: Mock):
    # ARRANGE
    repository.update.return_value = False

    # ACT & ASSERT
    with pytest.raises(NotFoundError):
        BankService(repository).update(Bank(id=9, name="X", location="Y"))


def it_deletes_the_bank_through_the_repository(repository: Mock):
    # ARRANGE
    repository.delete.return_value = True

    # ACT
    BankService(repository).delete(1)

    # ASSERT
    repository.delete.assert_called_once_with(1)


def it_throws_not_found_when_deleting_a_bank_that_does_not_exist(repository: Mock):
    # ARRANGE
    repository.delete.return_value = False

    # ACT & ASSERT
    with pytest.raises(NotFoundError):
        BankService(repository).delete(9)
