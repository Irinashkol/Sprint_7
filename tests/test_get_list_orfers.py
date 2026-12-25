import allure
from api_client.scooters_api import ScootersApiClient

class TestGetListOrders:
    @allure.title("Успешное получение списка заказов: код 200 и список orders в теле ответа")
    def test_get_orders_list_returns_list(self):
        with allure.step("Отправка запроса на получение списка заказов"):
            response = ScootersApiClient.get_orders_list()

        with allure.step("Проверка статус-кода 200 и наличия списка заказов в ответе"):
            assert response.status_code == 200
            assert "orders" in response.json()
            assert isinstance(response.json()["orders"], list)