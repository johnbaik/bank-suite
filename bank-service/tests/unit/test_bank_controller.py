from unittest.mock import Mock

from bank_service.models.bank import Bank

# REST API routes (/api/v1/banks) through the Flask test client, with a fake repository

URL = "/api/v1/banks"
BARCLAYS = Bank(id=1, name="Barclays", location="London")


def it_returns_ok_and_all_banks(client, repository: Mock):
    # ARRANGE
    repository.get_all.return_value = [BARCLAYS]

    # ACT
    response = client.get(URL)

    # ASSERT
    assert response.status_code == 200
    assert response.get_json() == [{"id": 1, "name": "Barclays", "location": "London"}]


def it_returns_ok_and_the_bank_with_the_given_id(client, repository: Mock):
    # ARRANGE
    repository.get_by_id.return_value = BARCLAYS

    # ACT
    response = client.get(f"{URL}/1")

    # ASSERT
    assert response.status_code == 200
    assert response.get_json() == {"id": 1, "name": "Barclays", "location": "London"}


def it_returns_not_found_for_a_bank_that_does_not_exist(client, repository: Mock):
    # ARRANGE
    repository.get_by_id.return_value = None

    # ACT
    response = client.get(f"{URL}/9")

    # ASSERT
    assert response.status_code == 404
    assert response.content_type == "application/problem+json"
    assert response.get_json()["detail"] == "Bank 9 not found"


def it_returns_created_with_the_new_id_and_location(client, repository: Mock):
    # ARRANGE
    repository.create.return_value = 5

    # ACT
    response = client.post(URL, json={"name": "BNP", "location": "Paris"})

    # ASSERT
    assert response.status_code == 201
    assert response.get_json() == {"id": 5}
    assert response.headers["Location"] == f"{URL}/5"
    repository.create.assert_called_once_with("BNP", "Paris")


def it_returns_bad_request_for_a_blank_name_on_create(client, repository: Mock):
    # ACT
    response = client.post(URL, json={"name": "", "location": "Paris"})

    # ASSERT
    assert response.status_code == 400
    assert response.get_json()["detail"] == "Name is required."
    repository.create.assert_not_called()


def it_returns_bad_request_when_the_body_is_not_a_json_object(client, repository: Mock):
    # ACT
    response = client.post(URL, json=[1])

    # ASSERT
    assert response.status_code == 400
    assert response.get_json()["detail"] == "Request body must be a JSON object."
    repository.create.assert_not_called()


def it_returns_ok_and_the_updated_bank(client, repository: Mock):
    # ARRANGE
    repository.update.return_value = True

    # ACT
    response = client.put(f"{URL}/1", json={"name": "Barclays UK", "location": "London"})

    # ASSERT
    assert response.status_code == 200
    assert response.get_json() == {"id": 1, "name": "Barclays UK", "location": "London"}


def it_returns_not_found_when_updating_a_bank_that_does_not_exist(client, repository: Mock):
    # ARRANGE
    repository.update.return_value = False

    # ACT
    response = client.put(f"{URL}/9", json={"name": "X", "location": "Y"})

    # ASSERT
    assert response.status_code == 404


def it_returns_bad_request_for_a_blank_location_on_update(client, repository: Mock):
    # ACT
    response = client.put(f"{URL}/1", json={"name": "Barclays", "location": " "})

    # ASSERT
    assert response.status_code == 400
    repository.update.assert_not_called()


def it_returns_no_content_when_deleting_a_bank(client, repository: Mock):
    # ARRANGE
    repository.delete.return_value = True

    # ACT
    response = client.delete(f"{URL}/1")

    # ASSERT
    assert response.status_code == 204
    assert response.data == b""


def it_returns_not_found_when_deleting_a_bank_that_does_not_exist(client, repository: Mock):
    # ARRANGE
    repository.delete.return_value = False

    # ACT
    response = client.delete(f"{URL}/9")

    # ASSERT
    assert response.status_code == 404


def it_returns_internal_server_error_without_details_on_unexpected_errors(client, repository: Mock):
    # ARRANGE
    repository.get_all.side_effect = RuntimeError("database is down")

    # ACT
    response = client.get(URL)

    # ASSERT
    assert response.status_code == 500
    assert "database is down" not in response.get_data(as_text=True)
