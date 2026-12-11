import pytest

from cart import add_item, apply_discount, format_receipt, new_cart, subtotal, total


def test_subtotal():
    cart = add_item(new_cart(), "Mug", 12.00, 2)
    assert subtotal(cart) == 24.00


def test_shipping_added_under_threshold():
    cart = add_item(new_cart(), "Mug", 12.00)
    assert total(cart) == 16.99


def test_free_shipping_over_threshold():
    cart = add_item(new_cart(), "Kettle", 60.00)
    assert total(cart) == 60.00


def test_total_with_discount():
    cart = add_item(new_cart(), "Kettle", 80.00)
    apply_discount(cart, 25)
    assert total(cart) == 60.00


def test_bad_quantity_rejected():
    with pytest.raises(ValueError):
        add_item(new_cart(), "Mug", 12.00, 0)


def test_receipt_shows_total():
    cart = add_item(new_cart(), "Kettle", 60.00)
    assert format_receipt(cart).endswith("Total: $60.00")
