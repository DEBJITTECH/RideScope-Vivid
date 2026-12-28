\set ON_ERROR_STOP on
BEGIN;
CREATE SCHEMA IF NOT EXISTS ridescope;
SET search_path TO ridescope;
CREATE TABLE IF NOT EXISTS rides(ride_id integer PRIMARY KEY,ride_date date,month text,quarter text,weekday text,hour integer CHECK(hour BETWEEN 0 AND 23),status text,rider text,vehicle text,pickup text,destination text,reason text,fare numeric,km numeric,driver_rating numeric,rider_rating numeric,payment text);
\copy rides FROM 'data/rides.csv' WITH (FORMAT csv,HEADER true)
\ir analysis.sql
COMMIT;
