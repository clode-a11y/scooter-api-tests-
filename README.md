# Автотесты API Scooter Rent

Проект автоматизированного тестирования API сервиса аренды самокатов.

## Структура проекта

```
scooter-api-tests/
├── conftest.py        # Конфигурация pytest и фикстуры
├── test_order.py      # Тесты API заказов
├── sql_queries.md     # SQL-запросы для тестирования БД
├── requirements.txt   # Зависимости Python
└── README.md          # Документация
```

## Установка

```bash
# Создать виртуальное окружение
python -m venv venv

# Активировать (Windows)
venv\Scripts\activate

# Установить зависимости
pip install -r requirements.txt
```

## Запуск тестов

```bash
# Запуск всех тестов
pytest -v

# Запуск конкретного теста
pytest test_order.py -v
```

## Тестовые сценарии

### test_order.py

**test_create_and_get_order** - Создание заказа и получение по трек-номеру:
1. Создать заказ через POST /api/v1/orders
2. Сохранить трек-номер из ответа
3. Получить заказ через GET /api/v1/orders/track?t={track}
4. Проверить код ответа 200

## SQL-запросы

См. файл `sql_queries.md` для SQL-запросов к базе данных.

### Подключение к БД

```bash
psql -U morty -d scooter_rent
# Пароль: smith
```

## API

- **Base URL:** `https://0e444b0f-1637-4c70-a11a-bf099cc84fd8.serverhub.praktikum-services.ru`
- **Документация:** `/docs`
