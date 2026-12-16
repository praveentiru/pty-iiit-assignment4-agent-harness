# Holds the tools that agent can call on
# Gets data from data data.py and uses it as mock db

from data import get_data

local_db = {}

def init():
    local_db.update(get_data())

def get_flight_status(flight_number:str):
    flight_db = local_db["flights"]
    for flight in flight_db:
        if flight["flight_number"] == flight_number:
            flight_status = {
                "status": flight["status"],
                "departure_airport": flight["origin_airport_code"],
                "destination_airport": flight["destination_airport_code"],
                "scheduled_departure": flight["scheduled_departure"],
                "scheduled_arrival": flight["scheduled_arrival"],
                "actual_departure": flight["actual_takeoff_time"],
                "actual_arrival": flight["actual_landing_time"],
                "delay_time": flight["delay_minutes"],
                "aircraft": flight["aircraft_id"]
            }
            return flight_status
    return {
        "status": "bad_flight"
    }

def search_passenger(name:str):
    pass

def maintenance_history(aircraft_id:str):
    pass

def get_aircraft_flights(aircraft_id:str):
    pass

def airport_flights(airport_code:str):
    pass

def find_available_gates(airport_code:str):
    pass

def get_weather(airport_code:str):
    pass
