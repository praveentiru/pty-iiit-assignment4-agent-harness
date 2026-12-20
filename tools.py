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
                "valid": "true",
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
        "valid": "false",
        "status": "bad_flight"
    }

def search_passenger(name:str):
    passenger_db = local_db["passengers"]
    passenger_tickets = [passenger for passenger in passenger_db if passenger.get("passenger_name") == name]
    if len(passenger_tickets) > 0:
        return {
            "valid": "true",
            "tickets": passenger_tickets
        }
    return {
        "valid": "false",
        "status": "no_passenger_with_name"
    }

def get_ticket(ticket_reference:str):
    passenger_db = local_db["passengers"]
    passenger_tickets = [passenger for passenger in passenger_db if passenger.get("ticket_reference") == ticket_reference]
    if len(passenger_tickets) > 0:
        return {
            "valid": "true",
            "passengers": passenger_tickets
        }
    return {
        "valid": "false",
        "status": "ticket_does_not_exist"
    }

def maintenance_history(aircraft_id:str):
    maintenance_db = local_db["maintenance"]
    maintenance_history = [issue for issue in maintenance_db if issue.get("aircraft_id") == aircraft_id]
    return {
        "valid": "true",
        "history": maintenance_history
    }

def get_aircraft_flights(aircraft_id:str):
    flights_db = local_db["flights"]
    flights = [flight for flight in flights_db if flight.get("aircraft_id") == aircraft_id]
    return {
        "valid": "true",
        "flights": flights
    }

def airport_flights(airport_code:str):
    flights_db = local_db["flights"]
    flights = [flight for flight in flights_db if flight.get("origin_airport_code") == airport_code]
    return {
        "valid": "true",
        "flights": flights
    }

def find_available_gates(airport_code:str):
    gates_db = local_db["gates"]
    available_gates = [gate for gate in gates_db if gate.get("airport_code") == airport_code and gate.get("is_free") == "FALSE"]
    return {
        "valid": "true",
        "free_gates": available_gates
    }

def get_weather(airport_code:str):
    weather_db = local_db["weather"]
    weather_update = [weather for weather in weather_db if weather.get("airport_code") == airport_code]
    return {
        "valid": "true",
        "weather_updates": weather_update
    }
