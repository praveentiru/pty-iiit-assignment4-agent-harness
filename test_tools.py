# Methods to test tools

from tools import init, get_flight_status, search_passenger, get_ticket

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
