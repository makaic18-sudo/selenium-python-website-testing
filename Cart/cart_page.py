from selenium.webdriver.common.by import By


class CartPage:
    def __init__(self,driver):
        self.driver = driver

    def get_item_names(self):
        items = self.driver.find_element(By.CLASS_NAME, "inventory_item_name")
        return[item.text for item in items]

    def remove_backpack(self):
        self.driver.find_element(By.ID, "remove-sauce-labs-backpack").click()