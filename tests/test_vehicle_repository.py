from lib.vehicle_repository import VehicleRepository
from lib.vehicle import Vehicle

def test_all_returns_all_vehicles(db_connection):
    db_connection.seed("seeds/manufacturers_vehicles.sql")
    repo = VehicleRepository(db_connection)
    vehicles = repo.all()
    assert vehicles[0].model == "Focus"
    assert vehicles[0].year_first_produced == 1998
    assert vehicles[0].in_production == False
    assert vehicles[0].manufacturer_id == 1

def test_create_adds_new_vehicle(db_connection):
    db_connection.seed("seeds/manufacturers_vehicles.sql")
    repo = VehicleRepository(db_connection)
    vehicle = Vehicle(None, "Mustang", 1964, True, 1)
    repo.create(vehicle)
    vehicles = repo.all()
    assert vehicles[-1].model == "Mustang"
    assert vehicles[-1].year_first_produced == 1964
    assert vehicles[-1].in_production == True
    assert vehicles[-1].manufacturer_id == 1

def test_update_sets_in_production_to_false(db_connection):
    db_connection.seed("seeds/manufacturers_vehicles.sql")
    repo = VehicleRepository(db_connection)
    vehicle = repo.find(2)
    assert vehicle.in_production == True
    vehicle.in_production = False
    repo.update(vehicle)
    updated_vehicle = repo.find(2)
    assert updated_vehicle.in_production == False