# This file holds schema declarations for all the tools in tools.py

from tools import get_weather, get_aircraft_flights, maintenance_history, airport_flights
from tools import find_available_gates, get_flight_status, get_ticket, search_passenger
from google.genai import types
from google.genai.types import FunctionDeclaration, Tool


get_weather_fn = FunctionDeclaration(
    name="get_weather",
    description="Gets weather at an airport based on airport code. It provides update over a time period",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "airport_code": types.Schema(
                type=types.Type.STRING,
                description="Airport code"
            )
        },
        required=["airport_code"]
    )
)
get_aircraft_flights_fn = FunctionDeclaration(
    name="get_aircraft_flights",
    description="Gets all flights planned with an aircraft by aircraft code",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "aircraft_id": types.Schema(
                type=types.Type.STRING,
                description="Aircraft ID"
            )
        },
        required=["aircraft_id"]
    )
)

maintenance_history_fn = FunctionDeclaration(
    name="maintenance_history",
    description="Gets complete maintanenance history with all issues reported against an aircraft by aircraft code",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "aircraft_id": types.Schema(
                type=types.Type.STRING,
                description="Aircraft ID"
            )
        },
    required=["aircraft_id"]
    )
)

airport_flights_fn = FunctionDeclaration(
    name="airport_flights",
    description="List all flights departing from an airport",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "airport_code": types.Schema(
                type=types.Type.STRING,
                description="Airport code"
            )
        },
        required=["airport_code"]
    )
)

find_available_gates_fn = FunctionDeclaration(
    name="find_available_gates",
    description="Get gates available at an airport",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "airport_code": types.Schema(
                type=types.Type.STRING,
                description="Airport code"
            )
        },
        required=["airport_code"]
    )
)

get_flight_status_fn = FunctionDeclaration(
    name="get_flight_status",
    description="Get flight status of a flight number",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "flight_number": types.Schema(
                type=types.Type.STRING,
                description="Flight number"
            )
        },
        required=["flight_number"]
    )
)

get_ticket_fn = FunctionDeclaration(
    name="get_ticket",
    description="Get ticket details by ticket reference number",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "ticket_reference": types.Schema(
                type=types.Type.STRING,
                description="Flight number"
            )
        },
        required=["ticket_reference"]
    )
)

search_passenger_fn = FunctionDeclaration(
    name="search_passenger",
    description="Search for passenger by name",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "name": types.Schema(
                type=types.Type.STRING,
                description="Passenger name"
            )
        },
        required=["name"]
    )
)

function_registry = {
    "get_weather": get_weather,
    "get_aircraft_flights": get_aircraft_flights,
    "maintenance_history": maintenance_history,
    "airport_flights": airport_flights,
    "find_available_gates": find_available_gates,
    "get_flight_status": get_flight_status,
    "get_ticket": get_ticket,
    "search_passenger": search_passenger
}

flightops_tool = types.Tool(
    function_declarations=[get_weather_fn, get_aircraft_flights_fn, maintenance_history_fn,
                           airport_flights_fn, find_available_gates_fn, get_flight_status_fn, 
                           get_ticket_fn, search_passenger_fn]
)

def get_tool_list():
    return [get_weather_fn, get_aircraft_flights_fn, maintenance_history_fn,
            airport_flights_fn, find_available_gates_fn, get_flight_status_fn, 
            get_ticket_fn, search_passenger_fn]

# schemas_lib = [
#     {
#         "type": "function",
#         "name": "get_weather",
#         "description": "Gets weather at an airport based on airport code. It provides update over a time period",
#         "tool": get_weather,
#         "parameters": [
#             {
#                 "required": True,
#                 "parameter": "Airport code"
#             }
#         ]
#     }, {
#         "description": "Gets all flights planned with an aircraft by aircraft code",
#         "tool": get_aircraft_flights,
#         "parameters": [
#             {
#                 "required": True,
#                 "parameter": "Aircraft id"
#             }
#         ]
#     }, {
#         "description": "Gets complete maintanenance history with all issues reported against an aircraft by aircraft code",
#         "tool": maintenance_history,
#         "parameters": [
#             {
#                 "required": True,
#                 "parameter": "Aircraft id"
#             }
#         ]
#     }, {
#         "description": "Get flight status of a flight number",
#         "tool": get_flight_status,
#         "parameters": [
#             {
#                 "required": True,
#                 "parameter": "Flight number"
#             }
#         ]
#     }, {
#         "description": "Search for passenger by name",
#         "tool": search_passenger,
#         "parameters": [
#             {
#                 "required": True,
#                 "parameter": "Passenger name"
#             }
#         ]
#     }, {
#         "description": "Get ticket details by ticket reference number",
#         "tool": get_ticket,
#         "parameters": [
#             {
#                 "required": True,
#                 "parameter": "Ticket reference number"
#             }
#         ]
#     }, {
#         "description": "List all flights departing from an airport",
#         "tool": airport_flights,
#         "parameters": [
#             {
#                 "required": True,
#                 "parameter": "Airport code"
#             }
#         ]
#     }, {
#         "description": "Get gates available at an airport",
#         "tool": find_available_gates,
#         "parameters": [
#             {
#                 "required": True,
#                 "parameter": "Airport code"
#             }
#         ]
#     }
# ]