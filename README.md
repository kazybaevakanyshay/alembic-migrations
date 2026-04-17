# Alembic Migrations

Миграции для проекта интернет-магазина книг.

## Список миграций

1. `initial_migration` - создание всех таблиц
2. `add_birth_year_to_users` - добавление поля birth_year
3. `add_reviews_table` - создание таблицы отзывов
4. `change_price_from_float_to_integer` - изменение типа данных цены
5. `drop_profiles_table_manually` - удаление таблицы profiles
6. `add_index_on_email` - добавление индекса на email

## Применение миграций

```bash
alembic upgrade head
