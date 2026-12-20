# Methods to test tools

from tools import init, get_flight_status, search_passenger, get_ticket, find_available_gates
from tools import maintenance_history, get_aircraft_flights, airport_flights, get_weather

init()

# Testing get_flight_status
print(get_flight_status("SB144"))
print(get_flight_status("AI1983"))

# Testing search_passenger
print(search_passenger("Arjun Singh"))
print(search_passenger("Praveen Tirumandyam"))

# Testing get_ticket
print(get_ticket("6T52TP"))
print(get_ticket("BYJ48Q"))

# Test get maintenance history
print(maintenance_history("VT-SBD"))
print(maintenance_history("VT-IGA"))

# Test get aircraft flights flights
print(get_aircraft_flights("VT-SBF"))
print(get_aircraft_flights("VT-IGA"))

# Test airport_flights
print(airport_flights("DEL"))
print(airport_flights("ATL"))

# Test find_available_gates
print(find_available_gates("HYD"))
print(find_available_gates("SFO"))

# Test get_weather
print(get_weather("BOM"))
print(get_weather("NYC"))
