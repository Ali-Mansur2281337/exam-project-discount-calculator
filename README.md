# Discount Calculator

Калькулятор скидок с поэтапным рефакторингом от монолита (`v1`) к модульной архитектуре (`v2`), покрытый тестами на `pytest` и проверками качества кода через `ruff` и `pre-commit`.

## Структура проекта

- `discount_calc.py` — исходная монолитная версия (`v1`).
- `discount_app/discount_app/` — модульная архитектура (`models.py`, `strategies.py`, `service.py`, `storage.py`, `cli.py`).
- `tests/tests/test_discount.py` — набор тестов на `pytest`.
- `pyproject.toml` — настройки линтера и форматтера `ruff`.
- `.pre-commit-config.yaml` — конфигурация хуков `pre-commit`.

## Запуск тестов и проверок

```bash
python -m pytest -v
python -m ruff check .
python -m ruff format --check .


