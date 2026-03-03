class Manufacturer:
    # User-facing properties:
    #   id: int
    #   car_name: str
    #   year_established: int
    #   vehicles: list of Vehicles

        def __init__(self, id, car_name, year_established):
            # Parameters:
            self.id = id # id: int
            self.car_name = car_name #  car_name: str
            self.year_established = year_established #  year_established: int
            self.vehicles = [] #  vehicles: list of Vehicles
            # Side effects:Sets the id, car_name, year_Established and vehicle properites
          