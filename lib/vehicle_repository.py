from lib.vehicle import Vehicle

class VehicleRepository:
    def __init__(self, connection):
        # Parameters:
        #   connection: database connection object
        # Side-effects:
        #   sets the connection property
        self.connection = connection
    
    def all(self):
        # Returns:
        #   list of all vehicle objects in the database
        rows = self.connection.execute(
            "SELECT id, model, year_first_produced, in_production, manufacturer_id FROM vehicles"
        )
        vehicles = []
        for r in rows:
            vehicles.append(
                Vehicle(
                    r['id'],
                    r['model'],
                    r['year_first_produced'],
                    r['in_production'],
                    r['manufacturer_id'],
                )
            )
        return vehicles
    
    def create(self, vehicle):
        # Parameters:
        #   vehicle
        # Side-effects:
        #   creates a new vehicle row into the database
        self.connection.execute(
            """
            INSERT INTO vehicles (model, year_first_produced, in_production, manufacturer_id)
            VALUES (%s, %s, %s, %s);
            """,
            [
                vehicle.model,
                vehicle.year_first_produced,
                vehicle.in_production,
                vehicle.manufacturer_id,
            ]
        )
    
    def find(self, id):
        # Parameters:
        #   id: int
        # Returns:
        #   vehicle object with the matching id
        rows = self.connection.execute(
            "SELECT id, model, year_first_produced, in_production, manufacturer_id FROM vehicles WHERE id = %s;",
            [id],
        )
        r = rows[0]
        return Vehicle(
            r["id"],
            r["model"],
            r["year_first_produced"],
            r["in_production"],
            r["manufacturer_id"],
        )
    
    def update(self, vehicle):
        # Parameters:
        #   vehicle
        # Side-effects:
        #   the in_production field would store False for the matching row
        self.connection.execute(
            """
            UPDATE vehicles
            SET in_production = %s
            WHERE id = %s;
            """,
            [vehicle.in_production, vehicle.id]
        )