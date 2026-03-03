from lib.database_connection import DatabaseConnection
from lib.artist_repository import ArtistRepository
from lib.manufacturer_repository import ManufacturerRepository
from lib.vehicle import Vehicle

# Connect to the database
connection = DatabaseConnection()
connection.connect()

# Seed with some seed data
# connection.seed("seeds/music_library.sql")
connection.seed("seeds/manufacturers_vehicles.sql")

# Retrieve all artists
# artist_repository = ArtistRepository(connection)
# artists = artist_repository.all()
repo = ManufacturerRepository(connection)
manufacturers = repo.all()

# List them out
# for artist in artists:
#    print(artist)

for manufacturer in manufacturers:
    manufacturer = repo.find_with_vehicles(manufacturer.id)
    print(f"{manufacturer.car_name} - established {manufacturer.year_established} - vehicles:")
    for vehicle in manufacturer.vehicles:
        print(vehicle.format())


"""
line = f"* {vehicle.model}, started production {vehicle.year_first_produced}"
        if not vehicle.in_production:
            line += " (no longer in production)"
        print(line)
"""