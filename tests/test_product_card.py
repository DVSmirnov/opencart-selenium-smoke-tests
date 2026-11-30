from selenium.webdriver.common.by import By

from helpers import open_page, wait_element, wait_title


def test_product_card_is_displayed(browser):
    open_page(browser, "desktops/test")
    wait_title(browser, "Apple Cinema 30")
    wait_element(browser, ".//li/h2", by=By.XPATH)
    wait_element(browser, ".fa.fa-heart")
    wait_element(browser, ".thumbnails")
    wait_element(browser, "#product-product")
