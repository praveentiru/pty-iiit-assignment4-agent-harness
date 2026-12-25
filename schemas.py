# This file holds schema declarations for all the tools in tools.py

from tools import get_weather, get_aircraft_flights, maintenance_history, airport_flights
from tools import find_available_gates, get_flight_status, get_ticket, search_passenger

schemas_lib = [
    {
        "description": "Gets weather at an airport based on airport code. It provides update over a time period",
        "tool": get_weather,
        "parameters": [
            {
                "required": True,
                "parameter": "Airport code"
            }
        ]
    }, {
        "description": "Gets all flights planned with an aircraft by aircraft code",
        "tool": get_aircraft_flights,
        "parameters": [
            {
                "required": True,
                "parameter": "Aircraft id"
            }
        ]
    }, {
        "description": "Gets complete maintanenance history with all issues reported against an aircraft by aircraft code",
        "tool": maintenance_history,
        "parameters": [
            {
                "required": True,
                "parameter": "Aircraft id"
            }
        ]
    }, {
        "description": "Get flight status of a flight number",
        "tool": get_flight_status,
        "parameters": [
            {
                "required": True,
                "parameter": "Flight number"
            }
        ]
    }, {
        "description": "Search for passenger by name",
        "tool": search_passenger,
        "parameters": [
            {
                "required": True,
                "parameter": "Passenger name"
            }
        ]
    }, {
        "description": "Get ticket details by ticket reference number",
        "tool": get_ticket,
        "parameters": [
            {
                "required": True,
                "parameter": "Ticket reference number"
            }
        ]
    }, {
        "description": "List all flights departing from an airport",
        "tool": airport_flights,
        "parameters": [
            {
                "required": True,
                "parameter": "Airport code"
            }
        ]
    }, {
        "description": "Get gates available at an airport",
        "tool": find_available_gates,
        "parameters": [
            {
                "required": True,
                "parameter": "Airport code"
            }
        ]
    }
]