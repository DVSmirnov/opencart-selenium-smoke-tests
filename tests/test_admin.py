from helpers import open_page, wait_element, wait_title


def test_admin_login_page_is_displayed(browser):
    open_page(browser, "admin/")
    wait_title(browser, "Administration")
    wait_element(browser, ".panel-body")
    wait_element(browser, "#input-username")
    wait_element(browser, "#input-password")
    wait_element(browser, "button[type='submit']")
