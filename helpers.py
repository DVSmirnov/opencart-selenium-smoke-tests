from pathlib import Path
from urllib.parse import urljoin

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

SCREENSHOTS_DIR = Path(__file__).parent / "screenshots"
TIMEOUT = 10  # секунд на ожидание заголовка или элемента


def open_page(driver, path=""):
    """Открывает страницу магазина: base_url + путь, без двойных слэшей."""
    base = driver.base_url.rstrip("/") + "/"
    driver.get(urljoin(base, path.lstrip("/")))


def wait_title(driver, title, timeout=TIMEOUT):
    """Ждёт, пока заголовок страницы станет равен title."""
    try:
        WebDriverWait(driver, timeout).until(EC.title_is(title))
    except TimeoutException:
        raise AssertionError(
            f"Заголовок страницы: ожидали {title!r}, получили {driver.title!r}"
        ) from None


def wait_element(driver, selector, by=By.CSS_SELECTOR, timeout=TIMEOUT):
    """Ждёт, пока элемент станет видимым. При неудаче сохраняет скриншот."""
    try:
        return WebDriverWait(driver, timeout).until(
            EC.visibility_of_element_located((by, selector))
        )
    except TimeoutException:
        SCREENSHOTS_DIR.mkdir(exist_ok=True)
        driver.save_screenshot(str(SCREENSHOTS_DIR / f"{driver.session_id}.png"))
        raise AssertionError(
            f"Элемент {selector!r} не появился за {timeout} с "
            f"на странице {driver.current_url}"
        ) from None
