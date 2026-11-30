from helpers import open_page, wait_element, wait_title


def test_registration_page_is_displayed(browser):
    open_page(browser, "index.php?route=account/register")
    wait_title(browser, "Register Account")
    wait_element(browser, "#content")
    wait_element(browser, "#column-right")
    wait_element(browser, "input[type='submit']")
    wait_element(browser, ".pull-right")
