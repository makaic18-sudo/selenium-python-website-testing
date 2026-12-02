
from selenium import webdriver
from login_page import LoginPage
from products_page import ProductsPage


def test_add_to_cart():
    driver = webdriver.Chrome()
    LoginPage(driver).open()
    LoginPage(driver).login("standard_user", "secret_sauce")

    products = ProductsPage(driver)
    assert products.get_title() == "Products"

    products.add_backpack()
    assert products.get_cart_count() == "1"

    driver.quit()