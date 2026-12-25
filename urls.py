class URL:
    BASE_URL = "https://qa-scooter.education-services.ru"
    CREATE_COURIER = f"{BASE_URL}/api/v1/courier"
    LOGIN_COURIER = f"{BASE_URL}/api/v1/courier/login"
    DELETE_COURIER = f"{BASE_URL}/api/v1/courier/:id"
    QUANTITY_ORDERS = f"{BASE_URL}/api/v1/courier/:id/ordersCount"
    CREATE_ORDER = f"{BASE_URL}/api/v1/orders"
    CANCEL_ORDER = f"{BASE_URL}/api/v1/orders/cancel"