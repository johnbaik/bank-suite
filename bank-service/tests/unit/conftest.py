from unittest.mock import Mock, patch

import pytest

from bank_service.app import create_app


# A fake repository: each test sets what it returns, no database needed
@pytest.fixture
def repository() -> Mock:
    return Mock()


# A test client for the whole app, with the real repository replaced by the fake one
@pytest.fixture
def client(repository: Mock):
    with (
        patch("bank_service.controllers.bank_controller.BankRepository", return_value=repository),
        patch("bank_service.controllers.bank_page_controller.BankRepository", return_value=repository),
    ):
        app = create_app()
    return app.test_client()
