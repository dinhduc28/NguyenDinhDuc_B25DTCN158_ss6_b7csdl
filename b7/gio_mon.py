
import pytest
from gio_mon import Basket


def test_basket_one_item():
    basket = Basket(["Trà đá"])

    assert basket.pop() == "Trà đá"
    assert basket.items() == []
    assert len(basket) == 0
    assert basket._data[0] is None


def test_pop_empty_basket():
    basket = Basket()

    with pytest.raises(IndexError):
        basket.pop()


def test_remove_two_duplicate_items():
    basket = Basket(["Trà đá", "Trà đá", "Bánh mì"])

    basket.remove("Trà đá")

    assert basket.items() == ["Trà đá", "Bánh mì"]
    assert len(basket) == 2
    assert basket.checks == 1
    assert basket.moves == 2

    basket.remove("Trà đá")

    assert basket.items() == ["Bánh mì"]
    assert len(basket) == 1
    assert basket.checks == 2
    assert basket.moves == 3


def test_remove_missing_item():
    basket = Basket(["Phở bò", "Bánh mì"])

    with pytest.raises(ValueError, match="không tìm thấy món"):
        basket.remove("Cơm tấm")

    assert basket.items() == ["Phở bò", "Bánh mì"]
    assert len(basket) == 2
    assert basket.checks == 2
    assert basket.moves == 0
