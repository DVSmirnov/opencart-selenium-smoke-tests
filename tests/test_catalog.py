from helpers import open_page, wait_element, wait_title


def test_catalog_page_is_displayed(browser):
    open_page(browser, "desktops")
    wait_title(browser, "Desktops")
    wait_element(browser, "#product-category")
    wait_element(browser, "#content")
    wait_element(browser, "#compare-total")
    wait_element(browser, "#grid-view")
