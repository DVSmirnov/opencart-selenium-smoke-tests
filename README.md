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

## Как поднять магазин

Нужен Docker Desktop.

```
cd docker
docker compose up -d
```

Магазин откроется на http://localhost:8081. При первом запуске его нужно установить:

1. Пройти установщик. База: драйвер MySQLi, хост `database`, пользователь `root`,
   пароль `root`, база `opencart`. Придумать логин и пароль.
2. В админке: System → Settings → Edit → вкладка Server → Use SEO URLs → Yes.
3. Включить ЧПУ-адреса на стороне веб-сервера:

```
docker compose cp htaccess.txt opencart:/var/www/html/.htaccess
docker compose exec opencart a2enmod rewrite
docker compose restart opencart
```

Проверка: страница открывается: http://localhost:8081/desktops

Остановить магазин: `docker compose stop`, запустить снова: `docker compose start`.

Пароль `root` и образ `aamservices/opencart:3.0.3.8` - только для локальных тестов.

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
