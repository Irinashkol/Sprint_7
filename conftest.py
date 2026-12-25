import pytest
import allure
from api_client.scooters_api import ScootersApiClient
from helpers import generate_courier_payload


@pytest.fixture
def courier_data():
    payload = generate_courier_payload()
    with allure.step("Предусловие: создание курьера"):
        ScootersApiClient.create_courier(payload)

    yield payload

    with allure.step("Очистка: удаление курьера"):
        login_response = ScootersApiClient.login_courier(
            login=payload["login"],
            password=payload["password"]
        )
        if login_response.status_code == 200:
            ScootersApiClient.delete_courier(login_response.json()["id"])


@pytest.fixture
def courier_cleanup():
    created_couriers = []
    yield created_couriers

    with allure.step("Очистка: удаление созданного курьера"):
        for payload in created_couriers:
            login_response = ScootersApiClient.login_courier(
                login=payload["login"],
                password=payload["password"]
            )
            if login_response.status_code == 200:
                ScootersApiClient.delete_courier(login_response.json()["id"])