import pytest
import allure
from api_client.scooters_api import ScootersApiClient
from helpers import generate_courier_payload

class TestCourierLogin:
    @allure.title("Успешная авторизация курьера при передаче всех обязательных полей: код 200 и возврат id")
    def test_courier_login_success(self):
        payload = generate_courier_payload()
        ScootersApiClient.create_courier(payload)

        with allure.step("Отправка запроса на авторизацию с валидными login и password"):
            response = ScootersApiClient.login_courier(
                login=payload["login"],
                password=payload["password"]
            )
        with allure.step("Проверка статус-кода 200 и наличия id в ответе"):
            assert response.status_code == 200
            assert "id" in response.json()
            assert isinstance(response.json()["id"], int)

        with allure.step("Очистка: удаление созданного курьера"):
            ScootersApiClient.delete_courier(response.json()["id"])

    @allure.title("Ошибка при авторизации с неправильным логином или паролем")
    @pytest.mark.parametrize("wrong_field", ["login", "password"])
    def test_courier_login_with_wrong_credentials(self, wrong_field):
        payload = generate_courier_payload()
        ScootersApiClient.create_courier(payload)

        login_data = {
            "login": payload["login"],
            "password": payload["password"]
        }
        login_data[wrong_field] = f"wrong_{login_data[wrong_field]}"

        with allure.step(f"Отправка запроса с неверным полем {wrong_field}"):
            response = ScootersApiClient.login_courier(
                login=login_data["login"],
                password=login_data["password"]
            )

        with allure.step("Проверка статус-кода 404 и сообщения об ошибке"):
            assert response.status_code == 404
            assert response.json()["message"] == "Учетная запись не найдена"

        with allure.step("Очистка: авторизация валидными данными и удаление курьера"):
            valid_response = ScootersApiClient.login_courier(
                login=payload["login"],
                password=payload["password"]
            )
            ScootersApiClient.delete_courier(valid_response.json()["id"])

    @allure.title("Ошибка при авторизации без обязательного поля")
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_courier_login_without_required_field(self, missing_field):
        payload = generate_courier_payload()
        login_data = {
            "login": payload["login"],
            "password": payload["password"]
        }
        login_data[missing_field] = ""

        with allure.step(f"Отправка запроса без поля {missing_field}"):
            response = ScootersApiClient.login_courier(
                login=login_data["login"],
                password=login_data["password"]
            )

        with allure.step("Проверка статус-кода 400 и сообщения об ошибке"):
            assert response.status_code == 400
            assert response.json()["message"] == "Недостаточно данных для входа"

    @allure.title("Ошибка при авторизации под несуществующим пользователем")
    def test_courier_login_nonexistent_user(self):
        payload = generate_courier_payload()

        with allure.step("Отправка запроса на авторизацию без предварительного создания курьера"):
            response = ScootersApiClient.login_courier(
                login=payload["login"],
                password=payload["password"]
            )
        with allure.step("Проверка статус-кода 404 и сообщения об ошибке"):
            assert response.status_code == 404
            assert response.json()["message"] == "Учетная запись не найдена"