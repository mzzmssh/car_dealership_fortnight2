from lib.vehicle import Vehicle

def test_vehicle_initialises_with_correct_attributes():
    vehicle = Vehicle(1, "Focus", 1998, False, 1)
    assert vehicle.id == 1
    assert vehicle.model == "Focus"
    assert vehicle.year_first_produced == 1998
    assert vehicle.in_production == False
    assert vehicle.manufacturer_id == 1

def test_format_returns_string_when_vehicle_not_in_production():
    vehicle = Vehicle(1, "Focus", 1998, False, 1)
    assert vehicle.format() == (
        "* Focus, started production 1998 (no longer in production)"
    )

def test_format_returns_string_when_vehicle_in_production():
    vehicle = Vehicle(2, "Kuga", 2008, True, 1)
    assert vehicle.format() == "* Kuga, started production 2008"