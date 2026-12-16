from products_page import ProductsPage
from cart_page import CartPage


def test_item_in_cart(logged_in_driver):
    products = ProductsPage(logged_in_driver)
    products.add_backpack()
    products.open_cart()
    assert "Sauce Labs Backpack" in CartPage(logged_in_driver).get_item_names()

def test_remove_item(logged_in_driver):
    products = ProductsPage(logged_in_driver)
    products.add_backpack()
    products.open_cart()
    cart = CartPage(logged_in_driver)
    cart.remove_backpack()
    assert cart.get_item_names() == []