from selenium import webdriver
from selenium.webdriver.common.by import By
driver = webdriver.Chrome()


class CartPage:
    def __init__(self,driver):
        self.driver = driver


    def get_item_name(self):
        item =  driver.find_element(By.CLASSNAME, "inventory_item_name")