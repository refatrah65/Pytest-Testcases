import time

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By


@pytest.fixture
def browser():
    driver = webdriver.Chrome()
    driver.get("https://www.saucedemo.com/")
    driver.maximize_window()
    yield driver
    driver.quit()

def test_title(browser):
    assert browser.title == "Swag Labs"

def test_home_text(browser):
    login_title = browser.find_element(By.CLASS_NAME, "login_logo").text
    time.sleep(2)
    assert login_title == "Swag Labs"

def test_login(browser):
    user_name = browser.find_element(By.ID, "user-name")
    user_name.send_keys("standard_user")
    password = browser.find_element(By.ID, "password")
    password.send_keys("secret_sauce")
    login_button = browser.find_element(By.ID, "login-button")
    login_button.click()
    time.sleep(2)
    header_title = browser.find_element(By.XPATH, "//span[@class='title']").text
    assert header_title == "Products"

def test_product_select(browser):
    browser.find_element(By.ID, "user-name").send_keys("standard_user")
    browser.find_element(By.ID, "password").send_keys("secret_sauce")
    browser.find_element(By.ID, "login-button").click()
    time.sleep(2)

    first_product = browser.find_element(By.ID, "add-to-cart-sauce-labs-backpack")
    first_product.click()

    browser.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(2)

    second_product = browser.find_element(By.ID, "add-to-cart-test.allthethings()-t-shirt-(red)")
    second_product.click()

    browser.execute_script("window.scrollTo(0, 0);")
    time.sleep(2)

    third_product = browser.find_element(By.ID, "add-to-cart-sauce-labs-bolt-t-shirt")
    third_product.click()
    time.sleep(2)

    cart_values = browser.find_elements(By.XPATH, "//span[@class='shopping_cart_badge']")
    assert len(cart_values) >= 1

def test_show_cart(browser):
    for_cart = browser.find_element(By.ID, "user-name")
    for_cart.send_keys("standard_user")
    for_pass = browser.find_element(By.ID, "password")
    for_pass.send_keys("secret_sauce")
    for_log = browser.find_element(By.ID, "login-button")
    for_log.click()
    time.sleep(2)

    first_product = browser.find_element(By.ID, "add-to-cart-sauce-labs-backpack")
    first_product.click()

    browser.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(2)

    second_product = browser.find_element(By.ID, "add-to-cart-test.allthethings()-t-shirt-(red)")
    second_product.click()

    browser.execute_script("window.scrollTo(0, 0);")
    time.sleep(2)

    third_product = browser.find_element(By.ID, "add-to-cart-sauce-labs-bolt-t-shirt")
    third_product.click()
    time.sleep(2)

    cart_select = browser.find_element(By.XPATH, "//span[@class='shopping_cart_badge']")
    cart_select.click()
    time.sleep(2)

    cart_header = browser.find_element(By.XPATH, "//span[@class='title']").text
    assert cart_header == "Your Cart"
    chk_cart_item = browser.find_element(By.XPATH, "//div[@class='inventory_item_name']").text
    assert len(chk_cart_item) >= 1

def test_checkout(browser):
    browser.find_element(By.ID, "user-name").send_keys("standard_user")
    browser.find_element(By.ID, "password").send_keys("secret_sauce")
    browser.find_element(By.ID, "login-button").click()
    time.sleep(2)

    first_product = browser.find_element(By.ID, "add-to-cart-sauce-labs-backpack")
    first_product.click()

    browser.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(2)

    second_product = browser.find_element(By.ID, "add-to-cart-test.allthethings()-t-shirt-(red)")
    second_product.click()

    browser.execute_script("window.scrollTo(0, 0);")
    time.sleep(2)

    third_product = browser.find_element(By.ID, "add-to-cart-sauce-labs-bolt-t-shirt")
    third_product.click()
    time.sleep(2)

    cart_select = browser.find_element(By.XPATH, "//span[@class='shopping_cart_badge']")
    cart_select.click()
    time.sleep(2)
    checkout = browser.find_element(By.XPATH, "//button[@id='checkout']")
    checkout.click()
    time.sleep(2)

    check_info = browser.find_element(By.XPATH, "//span[@class='title']").text
    assert check_info == "Checkout: Your Information"
    browser.find_element(By.ID, "first-name").send_keys("Al")
    time.sleep(2)
    browser.find_element(By.ID, "last-name").send_keys("Amin")
    time.sleep(2)
    browser.find_element(By.ID, "postal-code").send_keys(1704)
    time.sleep(2)
    browser.find_element(By.ID, "continue").click()
    time.sleep(2)
    browser.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(2)
    summary_total = browser.find_element(By.XPATH, "//div[@class='summary_total_label']").text
    assert summary_total >= "$50"
    browser.find_element(By.XPATH, "//button[@id='finish']").click()
    time.sleep(2)

def test_logout(browser):
    browser.find_element(By.ID, "user-name").send_keys("standard_user")
    browser.find_element(By.ID, "password").send_keys("secret_sauce")
    browser.find_element(By.ID, "login-button").click()
    time.sleep(2)

    first_product = browser.find_element(By.ID, "add-to-cart-sauce-labs-backpack")
    first_product.click()

    browser.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(2)

    second_product = browser.find_element(By.ID, "add-to-cart-test.allthethings()-t-shirt-(red)")
    second_product.click()

    browser.execute_script("window.scrollTo(0, 0);")
    time.sleep(2)

    third_product = browser.find_element(By.ID, "add-to-cart-sauce-labs-bolt-t-shirt")
    third_product.click()
    time.sleep(2)

    cart_select = browser.find_element(By.XPATH, "//span[@class='shopping_cart_badge']")
    cart_select.click()
    time.sleep(2)
    checkout = browser.find_element(By.XPATH, "//button[@id='checkout']")
    checkout.click()
    time.sleep(2)

    check_info = browser.find_element(By.XPATH, "//span[@class='title']").text
    assert check_info == "Checkout: Your Information"
    browser.find_element(By.ID, "first-name").send_keys("Al")
    time.sleep(2)
    browser.find_element(By.ID, "last-name").send_keys("Amin")
    time.sleep(2)
    browser.find_element(By.ID, "postal-code").send_keys(1704)
    time.sleep(2)
    browser.find_element(By.ID, "continue").click()
    time.sleep(2)
    browser.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(2)
    summary_total = browser.find_element(By.XPATH, "//div[@class='summary_total_label']").text
    assert summary_total >= "$50"
    browser.find_element(By.XPATH, "//button[@id='finish']").click()
    time.sleep(2)
    browser.find_element(By.ID, "react-burger-menu-btn").click()
    time.sleep(2)
    logout_option = browser.find_element(By.ID, "logout_sidebar_link").is_displayed()
    assert logout_option == True
    logout_click = browser.find_element(By.ID, "logout_sidebar_link")
    logout_click.click()
    time.sleep(2)
    login_btn = browser.find_element(By.ID, "login-button")
    assert login_btn.is_displayed() == True