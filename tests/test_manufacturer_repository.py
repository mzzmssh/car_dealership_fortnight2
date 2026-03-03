from lib.manufacturer_repository import ManufacturerRepository
from lib.manufacturer import Manufacturer

def test_all_returns_all_manufacturers(db_connection):
    db_connection.seed("seeds/manufacturers_vehicles.sql")
    repo = ManufacturerRepository(db_connection)
    manufacturers = repo.all()
    assert manufacturers[0].car_name == 'Ford'
    assert manufacturers[0].year_established == 1903
    assert manufacturers[1].car_name == 'Mazda'
    assert manufacturers[1].year_established == 1920

def test_find_returns_correct_manufacturer_by_id(db_connection):
    db_connection.seed("seeds/manufacturers_vehicles.sql")
    repo = ManufacturerRepository(db_connection)
    manufacturer = repo.find(1)
    assert manufacturer.id == 1
    assert manufacturer.car_name == "Ford"
    assert manufacturer.year_established == 1903

def test_create_adds_new_manufacturer(db_connection):
    db_connection.seed("seeds/manufacturers_vehicles.sql")
    repo = ManufacturerRepository(db_connection)
    manufacturer = Manufacturer(None, "Polestar", 2023)
    repo.create(manufacturer)
    assert repo.all()[-1].car_name == "Polestar"
    assert repo.all()[-1].year_established == 2023

def test_find_with_vehicles_returns_manufacturer_with_linked_vehicles(db_connection):
    db_connection.seed("seeds/manufacturers_vehicles.sql")
    repo = ManufacturerRepository(db_connection)
    manufacturer = repo.find_with_vehicles(1)
    assert manufacturer.car_name == "Ford"
    assert manufacturer.vehicles[0].model == "Focus"
    assert manufacturer.vehicles[1].model == "Kuga"

     #What is the "THING" on line 32 (manufacturer)?