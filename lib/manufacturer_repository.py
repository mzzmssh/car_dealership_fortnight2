from lib.manufacturer import Manufacturer
from lib.vehicle import Vehicle 

class ManufacturerRepository:
    # User-facing properties:
    #   connection: database connection object

    def __init__(self, connection):
        # Parameters:
        #   connection: database connection object
        # Side-effects:
        #   it sets the connection property
        self.connection = connection

    def all(self):
        # Returns:
        #   list of all manufacturer objects in the database
        rows = self.connection.execute(
            "SELECT id, car_name, year_established FROM manufacturers;"
        )

        manufacturers = []
        for row in rows:
            manufacturers.append(
                Manufacturer(
                    row['id'],
                    row['car_name'],
                    row['year_established'],
                )
            )
        return manufacturers
    
    def find(self, id):
        # Parameters:
        #   id: int
        # Returns:
        #   manufacturer object with the matching id
        rows = self.connection.execute(
            "SELECT id, car_name, year_established FROM manufacturers WHERE id = %s;",
            [id],
        )
        row = rows[0]
        return Manufacturer(
            row["id"],
            row["car_name"],
            row["year_established"],
        )
    
    def create(self, manufacturer):
        # Parameters:
        #   manufacturer
        # Side-effects:
        #   creates a new manufacturer row into the database
       self.connection.execute(
           "INSERT INTO manufacturers (car_name, year_established) VALUES (%s, %s)",
           [manufacturer.car_name, manufacturer.year_established],
       )
    
    def find_with_vehicles(self, id):
        # Parameters:
        #   id: int
        # Returns:
        #   manufacturer object with its vehicles property
        manufacturer = self.find(id)

        vehicle_rows = self.connection.execute(
            "SELECT id, model, year_first_produced, in_production, manufacturer_id FROM vehicles WHERE manufacturer_id = %s;",
            [id]
        )
        
        for r in vehicle_rows:
            manufacturer.vehicles.append(
                Vehicle(r["id"], r["model"], r["year_first_produced"], r["in_production"], r["manufacturer_id"],)
            )
        
        return manufacturer

"""
rows = self.connection.execute(
            "SELECT id, model, year_first_produced, in_production, manufacturer_id FROM vehicles WHERE manufacturer_id = %s;",
            [id]

        vehicles = []
        for row in rows:
            if row["id"]is not None:
                vehicle = Vehicle(
                    row["id"],
                    row["model"],
                    row["year_first_produced"],
                    row["in_production"],
                    row["manufacturer_id"],
                )
                vehicles.append(vehicle)
        print(vehicles)
        return vehicles
"""

"""
 rows = self.connection.execute(
            "SELECT id, car_name, year_established FROM manufacturers WHERE id = %s;",
            [id],
        )
        row = rows[0]
        return Manufacturer(
            row["id"],
            row["car_name"],
            row["year_established"],
        )
"""       

