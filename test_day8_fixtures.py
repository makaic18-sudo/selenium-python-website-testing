from products_page import ProductsPage

def test_title(logged_in_driver):
    assert ProductsPage(logged_in_driver).get_title() == "Products"

def test_add_to_cart(logged_in_driver):
    products = ProductsPage(logged_in_driver)
    products.add_backpack()
    assert ProductsPage.get_cart_count == "1"

