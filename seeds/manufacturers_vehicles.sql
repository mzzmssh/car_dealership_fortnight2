-- First delete all tables
DROP TABLE IF EXISTS manufacturers cascade;
DROP SEQUENCE IF EXISTS manufacturers_id_seq;

DROP TABLE IF EXISTS vehicles;
DROP SEQUENCE IF EXISTS vehicles_id_seq;

-- Recreate them
CREATE TABLE manufacturers (
  id SERIAL PRIMARY KEY,
  car_name text,
  year_established int
);

CREATE TABLE vehicles (
  id SERIAL PRIMARY KEY,
  model text,
  year_first_produced int,
  in_production boolean,
-- The foreign key name is always {other_table_singular}_id
  manufacturer_id int,
  constraint fk_manufacturer 
    foreign key(manufacturer_id)
    references manufacturers(id) 
    on delete cascade
);

INSERT INTO manufacturers (car_name, year_established) VALUES ('Ford', 1903);
INSERT INTO manufacturers (car_name, year_established) VALUES ('Mazda', 1920);

INSERT INTO vehicles (model, year_first_produced, in_production, manufacturer_id) VALUES (
    'Focus', 1998, false, 1);
INSERT INTO vehicles (model, year_first_produced, in_production, manufacturer_id) VALUES (
    'Kuga', 2008, true, 1);
INSERT INTO vehicles (model, year_first_produced, in_production, manufacturer_id) VALUES (
    'RX_7', 1978, false, 2);