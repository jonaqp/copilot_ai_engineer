from decimal import Decimal

import pytest


@pytest.fixture(autouse=True)
def cart_state(app):
    """Ensure each test starts with an empty in-memory cart."""
    app.extensions["cart"].clear()
    yield
    app.extensions["cart"].clear()


# --- POST /cart/add/<product_id> -------------------------------------------------


def test_add_to_cart_happy_path_redirects_and_updates_cart(client, app):
    response = client.post("/cart/add/1", data={"quantity": "2"}, follow_redirects=False)

    assert response.status_code == 302
    assert response.headers["Location"].endswith("/cart")
    cart = app.extensions["cart"]
    assert cart.item_count == 2

    followed = client.get(response.headers["Location"])
    assert b"agregado al carrito" in followed.data


def test_add_to_cart_error_quantity_exceeds_stock_redirects_home_with_flash(client, app):
    # Product 1 has stock=8; requesting more than stock triggers a domain ValueError.
    response = client.post("/cart/add/1", data={"quantity": "999"}, follow_redirects=True)

    assert response.status_code == 200
    assert b"quantity exceeds stock" in response.data
    assert app.extensions["cart"].item_count == 0


def test_add_to_cart_missing_product_returns_404(client):
    response = client.post("/cart/add/9999", data={"quantity": "1"})

    assert response.status_code == 404


# --- POST /cart/update/<product_id> ----------------------------------------------


def test_update_cart_happy_path_changes_quantity(client, app):
    client.post("/cart/add/2", data={"quantity": "1"})

    response = client.post("/cart/update/2", data={"quantity": "3"}, follow_redirects=False)

    assert response.status_code == 302
    assert response.headers["Location"].endswith("/cart")
    assert app.extensions["cart"].item_count == 3


def test_update_cart_error_quantity_exceeds_stock_keeps_previous_state(client, app):
    client.post("/cart/add/3", data={"quantity": "1"})

    # Product 3 has stock=10; requesting more triggers a domain ValueError caught by the route.
    response = client.post("/cart/update/3", data={"quantity": "999"}, follow_redirects=True)

    assert response.status_code == 200
    assert b"quantity exceeds stock" in response.data
    assert app.extensions["cart"].item_count == 1


def test_update_cart_missing_product_flashes_error(client, app):
    response = client.post("/cart/update/9999", data={"quantity": "1"}, follow_redirects=True)

    assert response.status_code == 200
    assert b"product not in cart" in response.data


# --- POST /cart/remove/<product_id> ----------------------------------------------


def test_remove_from_cart_happy_path_clears_item(client, app):
    client.post("/cart/add/4", data={"quantity": "1"})

    response = client.post("/cart/remove/4", follow_redirects=False)

    assert response.status_code == 302
    assert response.headers["Location"].endswith("/cart")
    assert app.extensions["cart"].item_count == 0


def test_remove_from_cart_missing_product_flashes_error(client):
    response = client.post("/cart/remove/9999", follow_redirects=True)

    assert response.status_code == 200
    assert b"product not in cart" in response.data


# --- POST /checkout ---------------------------------------------------------------


def test_checkout_happy_path_renders_success_and_clears_cart(client, app):
    client.post("/cart/add/1", data={"quantity": "1"})

    response = client.post("/checkout", data={"customer_name": "Ana"}, follow_redirects=True)

    assert response.status_code == 200
    assert "Gracias, Ana".encode("utf-8") in response.data
    assert app.extensions["cart"].item_count == 0


def test_checkout_error_missing_customer_name_redirects_to_cart(client, app):
    client.post("/cart/add/1", data={"quantity": "1"})

    response = client.post("/checkout", data={"customer_name": "  "}, follow_redirects=True)

    assert response.status_code == 200
    assert b"customer name is required" in response.data
    # Cart is untouched because checkout failed before clearing it.
    assert app.extensions["cart"].item_count == 1


def test_checkout_error_empty_cart_redirects_to_cart(client, app):
    response = client.post("/checkout", data={"customer_name": "Ana"}, follow_redirects=True)

    assert response.status_code == 200
    assert b"cart is empty" in response.data
