import pytest
import requests
from conftest import BASE_URL


class TestOrderAPI:
    """Тесты для API заказов самоката"""

    def test_create_and_get_order(self):
        """
        Тест: Создание заказа и получение по трек-номеру

        Шаги:
        1. Создать заказ через API
        2. Сохранить трек-номер
        3. Получить заказ по трек-номеру
        4. Проверить код ответа 200
        """

        # Шаг 1: Данные для создания заказа
        order_data = {
            "firstName": "Тест",
            "lastName": "Тестов",
            "address": "ул. Тестовая, д. 1",
            "metroStation": 4,
            "phone": "+7 999 123 45 67",
            "rentTime": 1,
            "deliveryDate": "2026-01-22",
            "comment": "Тестовый заказ",
            "color": ["BLACK"]
        }

        # Шаг 2: Создаём заказ
        create_response = requests.post(
            f"{BASE_URL}/api/v1/orders",
            json=order_data
        )

        # Проверяем, что заказ создан успешно
        assert create_response.status_code == 201, \
            f"Ошибка создания заказа: {create_response.status_code}, {create_response.text}"

        # Шаг 3: Сохраняем трек-номер
        response_json = create_response.json()
        track = response_json.get("track")

        assert track is not None, "Трек-номер не получен в ответе"
        print(f"Трек-номер заказа: {track}")

        # Шаг 4: Получаем заказ по трек-номеру
        get_response = requests.get(
            f"{BASE_URL}/api/v1/orders/track",
            params={"t": track}
        )

        # Шаг 5: Проверяем код ответа 200
        assert get_response.status_code == 200, \
            f"Ожидался код 200, получен: {get_response.status_code}"

        # Дополнительная проверка: заказ содержит данные
        order_info = get_response.json()
        assert "order" in order_info, "Ответ не содержит информацию о заказе"

        print(f"Заказ успешно получен: {order_info}")


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
