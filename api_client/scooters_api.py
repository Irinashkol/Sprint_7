import allure
import requests
from urls import URL

class ScootersApiClient:
    
    @staticmethod
    @allure.step("Создание курьера через API")
    def create_courier(payload: dict):
        response = requests.post(
            url=f"{URL.BASE_URL}/api/v1/courier",
            json=payload
        )
        return response
    @staticmethod
    @allure.step("Авторизация курьера")
    def login_courier(login: str, password: str):
        response = requests.post(
            url=f"{URL.BASE_URL}/api/v1/courier/login",
            json={"login": login, "password": password}
        )
        return response
    @staticmethod
    @allure.step("Удаление курьера через API")
    def delete_courier(courier_id: int):
        response = requests.delete(
            url=f"{URL.BASE_URL}/api/v1/courier/{courier_id}"
        )
        response.raise_for_status()
        return response
    
    @staticmethod
    @allure.step("Создание заказа")
    def create_order(payload):
        return requests.post(URL.CREATE_ORDER, json=payload)

    @staticmethod
    @allure.step("Отмена заказа")
    def cancel_order(track):
        return requests.put(URL.CANCEL_ORDER, params={"track": track})
    
    @staticmethod
    @allure.step("Получение списка заказов")
    def get_orders_list(params=None):
        return requests.get(URL.CREATE_ORDER, params=params)