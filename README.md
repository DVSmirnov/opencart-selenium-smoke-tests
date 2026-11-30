# opencart-selenium-smoke-tests

Учебный проект по автоматизации тестирования веб-интерфейса на Python.

Smoke-тесты интернет-магазина [OpenCart](https://www.opencart.com/) (версия 3) на Selenium и pytest.
Каждый тест открывает страницу, проверяет её заголовок и то, что на ней видны ключевые элементы.

Проверяются страницы:

- главная;
- каталог (Desktops);
- карточка товара (Apple Cinema 30);
- регистрация;
- вход в админку.

## Что нужно

- Python 3 и один из браузеров: Chrome, Firefox или Edge. Selenium драйвер подтягивает его сам, отдельная установка не требуется.
- Запущенный магазин OpenCart 3 с демо-данными. Его адрес передаётся через `--base_url`.

## Запуск

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
pytest --base_url http://localhost:8081
```

## Где что лежит

```
tests/          тесты, по файлу на страницу
conftest.py     опции командной строки и запуск браузера (фикстура browser)
helpers.py      открытие страницы и ожидания заголовка и элементов
screenshots/    скриншоты упавших тестов (в git не попадает)
```
