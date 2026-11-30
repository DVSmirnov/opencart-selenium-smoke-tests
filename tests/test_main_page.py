from selenium.webdriver.common.by import By

from helpers import open_page, wait_element, wait_title


def test_main_page_is_displayed(browser):
    open_page(browser)
    wait_title(browser, "Your Store")
    wait_element(browser, "#search")
    wait_element(browser, "#menu")
    wait_element(browser, ".//a[text()='Desktops']", by=By.XPATH)
    wait_element(browser, "#carousel0")
