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
    passenger_tickets = []
    for passenger in passenger_db:
        if passenger["passenger_name"] == name:
            passenger_details = {
                "valid": "true",
                "status": passenger["ticket_status"],
                "ticket_reference": passenger["ticket_reference"],
                "flight_id": passenger["flight_id"],
                "seat": passenger["seat_number"],
                "travel_class": passenger["travel_class"]
            }
            passenger_tickets.append(passenger_details)
    if not passenger_tickets:
        return {
            "valid": "false",
            "status": "no_passenger_with_name"
        }
    return passenger_tickets

def get_ticket(ticket_reference:str):
    passenger_db = local_db["passengers"]
    for passenger in passenger_db:
        if passenger["ticket_reference"] == ticket_reference:
            ticket_details = {
                "valid": "true",
                "status": passenger["ticket_status"],
                "passenger_name": passenger["passenger_name"],
                "flight_id": passenger["flight_id"],
                "seat": passenger["seat_number"],
                "travel_class": passenger["travel_class"]
            }
            return ticket_details
    return {
        "valid": "false",
        "status": "ticket_does_not_exist"
    }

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
