import pytest
from selenium import webdriver


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        default="chrome",
        choices=["chrome", "firefox", "edge"],
        help="Браузер для тестов",
    )
    parser.addoption(
        "--headless",
        action="store_true",  # флаг: есть в командной строке, значит True
        help="Запуск без окна браузера",
    )
    parser.addoption(
        "--base_url",
        default="http://localhost:8081",
        help="Адрес магазина OpenCart",
    )


@pytest.fixture
def browser(request):
    browser_name = request.config.getoption("--browser")
    headless = request.config.getoption("--headless")
    base_url = request.config.getoption("--base_url")

    # Драйверы скачивает сам Selenium (Selenium Manager), вручную ничего ставить не нужно
    if browser_name == "chrome":
        options = webdriver.ChromeOptions()
        if headless:
            options.add_argument("--headless=new")
        driver = webdriver.Chrome(options=options)
    elif browser_name == "firefox":
        options = webdriver.FirefoxOptions()
        if headless:
            options.add_argument("-headless")
        driver = webdriver.Firefox(options=options)
    else:
        options = webdriver.EdgeOptions()
        if headless:
            options.add_argument("--headless=new")
        driver = webdriver.Edge(options=options)

    # Одинаковый размер окна, иначе в маленьком окне меню магазина сворачивается
    driver.set_window_size(1920, 1080)
    driver.base_url = base_url

    yield driver

    driver.quit()
