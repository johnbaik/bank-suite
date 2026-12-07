from types import SimpleNamespace
from unittest.mock import patch

import pytest

from bank_service.models.bank import Bank
from bank_service.repositories.bank_repository import BankRepository

# BankRepository without a database: the SQL helpers of BaseRepository are replaced,
# so these tests check how rows become Banks and what each method returns


# A fake database row with attributes, like pyodbc's rows
def row(**values):
    return SimpleNamespace(**values)


def it_turns_rows_into_banks():
    # ARRANGE
    rows = [row(id=1, name="Barclays", location="London")]

    # ACT
    with patch.object(BankRepository, "_fetch_all", return_value=rows):
        banks = BankRepository().get_all()

    # ASSERT
    assert banks == [Bank(id=1, name="Barclays", location="London")]


def it_returns_the_bank_with_the_given_id():
    # ARRANGE
    found = row(id=1, name="Barclays", location="London")

    # ACT
    with patch.object(BankRepository, "_fetch_one", return_value=found):
        bank = BankRepository().get_by_id(1)

    # ASSERT
    assert bank == Bank(id=1, name="Barclays", location="London")


def it_returns_none_when_the_bank_does_not_exist():
    # ACT
    with patch.object(BankRepository, "_fetch_one", return_value=None):
        bank = BankRepository().get_by_id(9)

    # ASSERT
    assert bank is None


def it_returns_the_new_id_after_insert():
    # ACT
    with patch.object(BankRepository, "_fetch_one", return_value=row(id=5)) as fetch_one:
        new_id = BankRepository().create("BNP", "Paris")

    # ASSERT
    assert new_id == 5
    assert fetch_one.call_args.args[1:] == ("BNP", "Paris")


def it_throws_when_the_insert_returns_no_id():
    # ACT & ASSERT
    with patch.object(BankRepository, "_fetch_one", return_value=None):
        with pytest.raises(RuntimeError):
            BankRepository().create("BNP", "Paris")


@pytest.mark.parametrize("changed_rows, expected", [(1, True), (0, False)])
def it_reports_whether_the_updated_bank_existed(changed_rows, expected):
    # ARRANGE
    bank = Bank(id=1, name="Barclays", location="London")

    # ACT
    with patch.object(BankRepository, "_execute", return_value=changed_rows):
        updated = BankRepository().update(bank)

    # ASSERT
    assert updated is expected


@pytest.mark.parametrize("changed_rows, expected", [(1, True), (0, False)])
def it_reports_whether_the_deleted_bank_existed(changed_rows, expected):
    # ACT
    with patch.object(BankRepository, "_execute", return_value=changed_rows):
        deleted = BankRepository().delete(1)

    # ASSERT
    assert deleted is expected
