import pytest
import allure
from api_client.scooters_api import ScootersApiClient
from helpers import generate_courier_payload


class TestCreateCourier:
    @allure.title("Тест успешного создания курьера")
    def test_create_courier(self):
        # генерация данных
        payload = generate_courier_payload()
        # создание курьера
        with allure.step("Отправка запроса на создание курьера"):
            respons = ScootersApiClient.create_courier(payload)
        #
        with allure.step('Проверка статус код 201 и тела ответа {"ok":True}'):
            assert respons.status_code == 201
            assert respons.json() == {"ok":True}
        # логин для подтверждения создания и получения ID для очистки
        with allure.step("Авторизация созданным курьером для получения ID"):
            login_response = ScootersApiClient.login_courier(
                login=payload["login"],
                password=payload["password"]
            )
            courier_id = login_response.json()["id"]
        # очистка
        with allure.step("Удаление курьера"):
            ScootersApiClient.delete_courier(courier_id)

    @allure.title("Проверка, что нельзя создать двух одинаковых курьеров")
    def test_not_create_two_courier(self):
        payload = generate_courier_payload()

        with allure.step("Создание первого курьера"):
            first_response = ScootersApiClient.create_courier(payload)
            assert first_response.status_code == 201

        with allure.step("Повторная отправка запроса с теми же данными"):
            second_response = ScootersApiClient.create_courier(payload)

        with allure.step("Проверка статус кода 409 и сообщения об ошибке"):
            assert second_response.status_code == 409
            assert second_response.json()["message"] == "Этот логин уже используется. Попробуйте другой."

        with allure.step("Авторизация и удаление созданного курьера"):
            login_response = ScootersApiClient.login_courier(
                login=payload["login"],
                password=payload["password"]
            )
            courier_id = login_response.json()["id"]
            ScootersApiClient.delete_courier(courier_id)

    @allure.title("Проверка, если одного из обязательных полей нет, запрос возвращает ошибку")
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_create_courier_without_required_field(self, missing_field):
        payload = generate_courier_payload()
        del payload[missing_field]

        with allure.step(f"Отправка запроса без поля {missing_field}"):
            response = ScootersApiClient.create_courier(payload)

        with allure.step("Проверка статус кода 400 и сообщения об ошибке"):
            assert response.status_code == 400
            assert response.json()["message"] == "Недостаточно данных для создания учетной записи"

    @allure.title("Нельзя создать курьера с уже существующим логином")
    def test_not_create_courier_with_existing_login(self):
        first_payload = generate_courier_payload()
        second_payload = generate_courier_payload()
        second_payload["login"] = first_payload["login"]

        with allure.step("Создание первого курьера"):
            ScootersApiClient.create_courier(first_payload)

        with allure.step("Создание второго курьера с тем же логином, но другим паролем и именем"):
            second_response = ScootersApiClient.create_courier(second_payload)

        with allure.step("Проверка статус-кода 409 и сообщения об ошибке"):
            assert second_response.status_code == 409
            assert second_response.json()["message"] == "Этот логин уже используется. Попробуйте другой."

        with allure.step("Очистка: авторизация и удаление первого курьера"):
            login_response = ScootersApiClient.login_courier(
                login=first_payload["login"],
                password=first_payload["password"]
            )
            ScootersApiClient.delete_courier(login_response.json()["id"])