# SQL-запросы для тестирования базы данных

## Подключение к базе данных

```bash
psql -U morty -d scooter_rent
# Пароль: smith
```

---

## Задание 1: Курьеры и заказы в доставке

**Задача:** Вывести список логинов курьеров с количеством их заказов в статусе «В доставке» (inDelivery = true).

```sql
SELECT
    c.login,
    COUNT(o.id) AS orders_in_delivery
FROM "Couriers" c
LEFT JOIN "Orders" o ON c.id = o."courierId" AND o."inDelivery" = true
GROUP BY c.login
ORDER BY orders_in_delivery DESC;
```

**Объяснение:**
- `LEFT JOIN` — соединяем таблицы курьеров и заказов
- `o."inDelivery" = true` — фильтруем только заказы в доставке
- `COUNT(o.id)` — считаем количество заказов
- `GROUP BY c.login` — группируем по логину курьера

---

## Задание 2: Трекеры заказов и статусы

**Задача:** Вывести все трекеры заказов и их статусы по правилам:
- finished = true → статус 2
- cancelled = true → статус -1
- inDelivery = true → статус 1
- иначе → статус 0

```sql
SELECT
    track,
    CASE
        WHEN finished = true THEN 2
        WHEN cancelled = true THEN -1
        WHEN "inDelivery" = true THEN 1
        ELSE 0
    END AS status
FROM "Orders"
ORDER BY track;
```

**Объяснение:**
- `CASE WHEN` — условная конструкция для определения статуса
- Порядок условий важен: сначала проверяем finished, потом cancelled, потом inDelivery
- `track` — уникальный номер заказа для отслеживания

---

## Полезные команды psql

```bash
# Список таблиц
\dt

# Структура таблицы
\d "Orders"
\d "Couriers"

# Выход
\q
```
