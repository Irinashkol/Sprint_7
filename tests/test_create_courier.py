import pytest
import allure
from api_client.scooters_api import ScootersApiClient
from helpers import generate_courier_payload


class TestCreateCourier:
    @allure.title("Тест успешного создания курьера")
    def test_create_courier(self, courier_cleanup):
        payload = generate_courier_payload()
        courier_cleanup.append(payload)

        with allure.step("Отправка запроса на создание курьера"):
            response = ScootersApiClient.create_courier(payload)

        with allure.step('Проверка статус-кода 201 и тела ответа {"ok": True}'):
            assert response.status_code == 201
            assert response.json() == {"ok": True}

    @allure.title("Проверка, что нельзя создать двух одинаковых курьеров")
    def test_not_create_two_courier(self, courier_data):
        with allure.step("Повторная отправка запроса с теми же данными"):
            second_response = ScootersApiClient.create_courier(courier_data)

        with allure.step("Проверка статус-кода 409 и сообщения об ошибке"):
            assert second_response.status_code == 409
            assert second_response.json()["message"] == "Этот логин уже используется. Попробуйте другой."

    @allure.title("Проверка, если одного из обязательных полей нет, запрос возвращает ошибку")
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_create_courier_without_required_field(self, missing_field):
        payload = generate_courier_payload()
        del payload[missing_field]

        with allure.step(f"Отправка запроса без поля {missing_field}"):
            response = ScootersApiClient.create_courier(payload)

        with allure.step("Проверка статус-кода 400 и сообщения об ошибке"):
            assert response.status_code == 400
            assert response.json()["message"] == "Недостаточно данных для создания учетной записи"

    @allure.title("Нельзя создать курьера с уже существующим логином")
    def test_not_create_courier_with_existing_login(self, courier_data):
        second_payload = generate_courier_payload()
        second_payload["login"] = courier_data["login"]

        with allure.step("Создание второго курьера с тем же логином, но другим паролем и именем"):
            second_response = ScootersApiClient.create_courier(second_payload)

        with allure.step("Проверка статус-кода 409 и сообщения об ошибке"):
            assert second_response.status_code == 409
            assert second_response.json()["message"] == "Этот логин уже используется. Попробуйте другой."