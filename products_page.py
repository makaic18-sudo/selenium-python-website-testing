from selenium.webdriver.common.by import By


class ProductsPage:
    def __init__(self, driver):
        self.driver = driver

    def get_title(self):
        return self.driver.find_element(By.CLASS_NAME, "title").text

    def add_backpack(self):
        self.driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()

    def get_cart_count(self):
        return self.driver.find_element(By.CLASS_NAME, "shopping_cart_badge").text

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