import pytest
import allure
from api_client.scooters_api import ScootersApiClient
from data import ORDER_DATA

class TestCreateOrder:
    @allure.title("Успешное создание заказа с разными вариантами цвета: код 201 и наличие track")
    @pytest.mark.parametrize(
        "color",
        [
            ["BLACK"],
            ["GREY"],
            ["BLACK", "GREY"],
            []
        ])
    
    def test_create_order_with_different_colors(self, color):
        payload = ORDER_DATA.copy()
        payload["color"] = color

        with allure.step(f"Отправка запроса на создание заказа с color={color}"):
            response = ScootersApiClient.create_order(payload)

        with allure.step("Проверка статус-кода 201 и наличия track в ответе"):
            assert response.status_code == 201
            assert "track" in response.json()
            assert isinstance(response.json()["track"], int)

        with allure.step("Очистка: отмена созданного заказа"):
            track = response.json()["track"]
            ScootersApiClient.cancel_order(track)