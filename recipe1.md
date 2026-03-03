# Two Tables Design Recipe Template

_Copy this recipe template to design and create two related database tables from a specification._

## 1. Extract nouns from the user stories or specification

```
# USER STORIES:
# (analyse only the relevant part - here, the final line).

As someone managing vehicle data,
So I can see details of vehicle manufacturers like Ford and Mazda,
I'd like to be able to get manufacturer names and the years they were established.

As someone managing vehicle data,
So I can keep track of new vehicle manufacturers,
I'd like to be able to establish a new manufacturer along with the year it was
established.

As someone managing vehicle data,
So I can see details of vehicles like Focus, Kuga (both Ford) or RX-7 (Mazda),
I'd like to be able to get vehicle names and details like the year they were first
produced and whether they are still in production.

As someone managing vehicle data,
So I can see details of a specific manufacturer,
I'd like to get back a list of vehicles produced by that manufacturer.

As someone managing vehicle data,
So I can keep track of new vehicles,
I'd like to be able to start production of a new vehicle for a manufacturer.

As someone managing vehicle data,
So I can keep track of vehicles that go out of production,
I'd like to be able to stop production of a vehicle.

As an end user,
So I can see all the manufacturer information and related vehicle information in one
place,
I'd like to run an "app" / command line script that outputs something like:
    Ford - established 1903 - vehicles:
    * Focus, started production 1998 (no longer in production)
    * Kuga, started production 2008
    Mazda - established 1920 - vehicles:
    * RX-7, started production 1978 (no longer in production)
```

```
Nouns:

manufacturers, name, year_established, vehicles, year_first_produced, in_production
```

## 2. Infer the Table Name and Columns

Put the different nouns in this table. Replace the example with your own nouns.

| Record                | Properties                 |
| --------------------- | -------------------------- |
| manufacturers         | car_name, year_established     |
| vehicles              | car_name, year_first_produced  |

1. Name of the first table (always plural): `manufacturers` 

    Column names: `car_name`, `year_established`

2. Name of the second table (always plural): `vehicles` 

    Column names: `model, year_first_produced`

## 3. Decide the column types

[Here's a full documentation of PostgreSQL data types](https://www.postgresql.org/docs/current/datatype.html).

Most of the time, you'll need either `text`, `int`, `bigint`, `numeric`, or `boolean`. If you're in doubt, do some research or ask your peers.

Remember to **always** have the primary key `id` as a first column. Its type will always be `SERIAL`.

```
# EXAMPLE:

Table: manufacturers
id: SERIAL
car_name: text
year_establisehd: int

Table: vehicles
id: SERIAL
model: text
year_first_produced: int
```

## 4. Decide on The Tables Relationship

Most of the time, you'll be using a **one-to-many** relationship, and will need a **foreign key** on one of the two tables.

To decide on which one, answer these two questions:

1. Can one [TABLE ONE] have many [TABLE TWO]? (Yes/No) YES
2. Can one [TABLE TWO] have many [TABLE ONE]? (Yes/No) NO

You'll then be able to say that:

1. **[A] has many [B]**
2. And on the other side, **[B] belongs to [A]**
3. In that case, the foreign key is in the table [B]

Replace the relevant bits in this example with your own:

```
# EXAMPLE

1. Can one manufacturer have many vehicles? YES
2. Can one vehicle have many manufacturers? NO

-> Therefore,
-> A manufacturer HAS MANY vehicles
-> An vehicle BELONGS TO an manufacturer

-> Therefore, the foreign key is on the vehicles table.
```

*If you can answer YES to the two questions, you'll probably have to implement a Many-to-Many relationship, which is more complex and needs a third table (called a join table).*

## 5. Write the SQL

```sql
-- EXAMPLE
-- file: manufacturers_vehicles.sql

-- Replace the table name, columm names and types.

-- Create the table without the foreign key first.
CREATE TABLE manufacturers (
  id SERIAL PRIMARY KEY,
  car_name text,
  year_established int
);

-- Then the table with the foreign key second.
CREATE TABLE vehcicles (
  id SERIAL PRIMARY KEY,
  model text,
  year_first_produced int,
  in_production boolean,
-- The foreign key name is always {other_table_singular}_id
  manufacturer_id int,
  constraint fk_manufacturer foreign key(manufacturer_id)
    references manufacturers(id) on delete cascade
);

```

## 6. Create the tables

```bash
psql -h 127.0.0.1 car_dealership_fortnight2 < manufacturers_vehicles.sql
```

## 7. Design the Classes
_design the interface of each class in more detail._

```python
class Manufacturer:
    # User-facing properties:
    #   id: int
    #   car_name: str
    #   year_established: int
    #   vehicles: list of Vehicles

        def __init(self, id, car_name, year_established):
            # Parameters:
            # id: int
            #  car_name: str
            #  year_established: int
            #  vehicles: list of Vehicles
            # Side effects:Sets the id, car_name, year_Established and vehicle properites
            pass

class ManufacturerRepository:
    # User-facing properties:
    #   connection: database connection object

    def __init__(self, connection):
        # Parameters:
        #   connection: database connection object
        # Side-effects:
        #   it sets the connection property
        pass

    def all(self):
        # Returns:
        #   list of all manufacturer objects in the database
        pass

    def find(self, id):
        # Parameters:
        #   id: int
        # Returns:
        #   manufacturer object with the matching id
        pass 

    def create(self, manufacturer):
        # Parameters:
        #   manufacturer
        # Side-effects:
        #   creates a new manufacturer row into the database
        pass 

    def find_with_vehicles(self, id):
        # Parameters:
        #   id: int
        # Returns:
        #   manufacturer object with its vehicles property
        pass 

class Vehicle:
    # User-facing properties:
    #   id: int
    #   model: string
    #   year_first_produced: int
    #   in_production: boolean
    #   manufacturer_id: int

    def __init__(self, id, model, year_first_produced, in_production, manufacturer_id):
            # Parameters:
            #   id: int
            #   model: string
            #   year_first_produced: int
            #   in_production: boolean
            #   manufacturer_id: int
            # Side-effects:
            #   Sets all the above properties
            pass

        def format(self):
            # Returns:
            #   string in the form:
            #   "* Focus, started production 1998 (no longer in production)"
            #   "* Kuga, started production 2008"
            pass

class VehicleRepository:
    # User-facing properties:
    #   connection: database connection object

    def __init__(self, connection):
        # Parameters:
        #   connection: database connection object
        # Side-effects:
        #   sets the connection property
        pass

    def all(self):
        # Returns:
        #   list of all vehicle objects in the database
        pass

    def find(self, id):
        # Parameters:
        #   id: int
        # Returns:
        #   vehicle object with the matching id
        pass

    def create(self, vehicle):
        # Parameters:
        #   vehicle
        # Side-effects:
        #   creates a new vehicle row into the database
        pass

    def update(self, vehicle):
        # Parameters:
        #   vehicle
        # Side-effects:
        #   the in_production field would store False for the matching row
        pass

```

## 3. Create Examples as Integration Tests

_Create examples of the classes being used together in different situations and
combinations that reflect the ways in which the system will be used._

```python
# test_manufacturer_repository

"""
When we call ManufacturerRepository#all
We get a list of all manufacturers
"""
repo = ManufacturerRepository(connection)
manufacturers = repo.all()
manufacturers[0].car_name # Ford
manufacturers[0].year_established # 1903
manufacturers[1].car_name # Mazda
manufacturers[1].year_established # 1920

"""
When we call MAnufacturerRepository#find with an id
We get the matching manufacturer
"""
repo = ManufacturerRepository(connection)
manufacturer = repo.find(1)
manufacturer.id
manufacturer.car_name
manufacturer.year_established

"""
When we call ManufacturerRepository#create with a new manufacturer
The new manufacturer is added to the database
"""
repo = ManufacturerRepository(connection)
manufacturer = Manufacturer(None, "Polestar", 2023)
repo.create(manufacturer)
repo.all()[-1].car_name # Polestar

"""
When we call ManufacturerRepostory#find_with_vehicles
We geta manufacturer with its vehicle lsit
"""
repo = ManufacturerRepository(connection)
manufacturer = repo.find_with_vehicles(1)
manufacturer.car_name
manufacturer.vehicles[0].car_name
manufacturer.vehicles[1].car_name

"""
When we call VehicleRepository#all
We get a list of vehicles
"""
repo = VehicleRepository(connection)
vehicles = repo.all()
vehicles[0].model
vehicles[0].year_first_produced
vehicles[0].im_production
vehicles[0].manufacturer_id

"""
When we call VehicleRepository#create with a new vehicle 
The new vehicle is added to the database
"""
repo = VehicleRepository(connection)
vehicle = Vehicle(None, "Mustang", 1964, True, 1)
repo.create(vehicle)
repo.all()[-1].model

"""
When wecall VehicleRepository#update to stop production
The vehicle's in_production is set to False
"""
repo = vehicleRepository(connection)
vehicle = repo.find(2)
vehicle.in_production
vehicle.in_production = False
repo.update(vehicle)
repo.find(2).in_production
```

## 4. Create Examples as Unit Tests

_Create examples, where appropriate, of the behaviour of each relevant class at
a more granular level of detail._

```python
# EXAMPLE

"""
When we create a Manufacturer with id, car_name and year_established
We see those properties reflected
"""
manufacturer = Manufacturer(1, "Ford", 1903)
manufacturer.id
manufacturer.car_name
manufacturer.year_established
manufacturer.vehicles

"""
When we create a Vehicle with all properties
We see those properties reflected
"""
vehicle = Vehicle(1, "Focus", 1998, False, 1)
vehicle.id
vehicle.model
vehicle.year_first_produced
vehicle.in_production
vehicle.manufacturer_id

"""
When we call formaton a vehicle no longer in_production
We get the correct string representation
"""
vehicle = Vehicle(1, "Focus", 1998, False, 1)
vehicle.format

"""
When we call format on a vehicle still in production
We get the correct string representation
"""
vehicle = vehicle(2, "Kuga", 2008, True, 1)
```

_Encode each example as a test. You can add to the above list as you go._

## 5. Implement the Behaviour

_After each test you write, follow the test-driving process of red, green,
refactor to implement the behaviour._



## plan for app.py

# want to return the following:

Ford - established 1903 - vehicles:
    * Focus, started production 1998 (no longer in production)
    * Kuga, started production 2008
    Mazda - established 1920 - vehicles:
    * RX-7, started production 1978 (no longer in production)

1. call all() from ManufacturerRepository to get all manufacturers
2. for each manufactuerer, call find_with_vehicles() to get all tehir vehicles
3. loop through each manufacturer and print their name and year_established 
4. then for each manufacturer loop through their vehicles and print their model and year_first_produced
5. if the vehicle is no longer in production, then add "(no longer in production)" to the output

