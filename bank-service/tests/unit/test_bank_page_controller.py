from unittest.mock import Mock

from bank_service.models.bank import Bank

# HTML pages (/banks) through the Flask test client, with a fake repository

BARCLAYS = Bank(id=1, name="Barclays", location="London")


def it_redirects_home_to_the_bank_list(client):
    # ACT
    response = client.get("/")

    # ASSERT
    assert response.status_code == 302
    assert response.headers["Location"] == "/banks"


def it_shows_all_banks_on_the_list_page(client, repository: Mock):
    # ARRANGE
    repository.get_all.return_value = [BARCLAYS]

    # ACT
    response = client.get("/banks")

    # ASSERT
    assert response.status_code == 200
    assert "Barclays" in response.get_data(as_text=True)


def it_shows_the_bank_on_the_details_page(client, repository: Mock):
    # ARRANGE
    repository.get_by_id.return_value = BARCLAYS

    # ACT
    page = client.get("/banks/1").get_data(as_text=True)

    # ASSERT
    assert "Barclays" in page
    assert "London" in page


def it_shows_a_not_found_page_for_a_bank_that_does_not_exist(client, repository: Mock):
    # ARRANGE
    repository.get_by_id.return_value = None

    # ACT
    response = client.get("/banks/9")

    # ASSERT
    assert response.status_code == 404
    assert "Bank 9 not found" in response.get_data(as_text=True)


def it_shows_the_new_bank_form(client):
    # ACT
    response = client.get("/banks/new")

    # ASSERT
    assert response.status_code == 200
    assert "<form" in response.get_data(as_text=True)


def it_creates_the_bank_and_redirects_to_its_page(client, repository: Mock):
    # ARRANGE
    repository.create.return_value = 5

    # ACT
    response = client.post("/banks", data={"name": "BNP", "location": "Paris"})

    # ASSERT
    assert response.status_code == 302
    assert response.headers["Location"] == "/banks/5"
    repository.create.assert_called_once_with("BNP", "Paris")


def it_shows_the_form_again_with_errors_when_invalid(client, repository: Mock):
    # ACT
    response = client.post("/banks", data={"name": "", "location": "Rome"})

    # ASSERT
    page = response.get_data(as_text=True)
    assert response.status_code == 400
    assert "Name is required." in page
    assert 'value="Rome"' in page
    repository.create.assert_not_called()
