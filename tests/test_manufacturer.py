from lib.manufacturer import Manufacturer

def test_manufacturer_initialises_with_correct_attributes():
    manufacturer = Manufacturer(1, "Ford", 1903)
    assert manufacturer.id == 1
    assert manufacturer.car_name == "Ford"
    assert manufacturer.year_established == 1903
    assert manufacturer.vehicles == []