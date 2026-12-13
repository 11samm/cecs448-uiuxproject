from models.ride import Ride
from enum import Enum

class State(Enum):
    AVAILABLE = 'available'
    ALTERNATIVE = 'alternative'
    NONE = 'none'

# Given a trip details form containing, calculate shuttle availability 
#   and a list of available "Ride" objects
# Input: 
#   form: dict[str, str | list[str]]
#       'trip_date' : str
#       'arrival_time': str,
#       'current_location': str,
#       'destination': str,
#       'accessibility_needs': list[str] 
#           This list contains 0 or more from the following: 
#               ['Wheelchair', 'Mobility aid', 'Extra boarding time', 'Service animal']
def get_shuttle_options(form: dict[str, str | list[str]]) -> tuple[str, list[Ride]]:
    # Populate rides with mock data based on form selections
    # Hardcoded routes
    calculated_state = State.AVAILABLE
    rides = [
        Ride(
            "Shuttle 13A",
            "9:27 PM",
            "12 minutes",
            "Vivian Engineering Center",
            "Wheelchair space available"
        )
    ]
    return calculated_state.value, rides