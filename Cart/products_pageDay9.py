def open_cart(self):
    self.driver.find_element(By.CLASSNAME, "shopping_cart_link").click()