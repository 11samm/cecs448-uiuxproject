from models.ride import Ride
from enum import Enum
from datetime import datetime, timedelta

class State(Enum):
    AVAILABLE = 'available'
    ALTERNATIVE = 'alternative'
    NONE = 'none'

# Mock shuttle routes for the prototype
SHUTTLE_ROUTES = [
    {
        "title": "Shuttle 13A",
        "pickup_spot": "The Outpost Grill",
        "destination": "Library",
        "trip_time": 12,
        "wait_time": 5,
        "accessibility": [
            "Wheelchair",
            "Mobility aid",
            "Extra boarding time",
            "Service animal"
        ]
    },
    {
        "title": "Shuttle 18B",
        "pickup_spot": "The Outpost Grill",
        "destination": "Library",
        "trip_time": 15,
        "wait_time": 10,
        "accessibility": [
            "Wheelchair",
            "Mobility aid",
            "Service animal"
        ]
    },
    {
        "title": "Shuttle 27C",
        "pickup_spot": "Engineering 1",
        "destination": "Library",
        "trip_time": 8,
        "wait_time": 5,
        "accessibility": [
            "Mobility aid",
            "Service animal"
        ]
    },
    {
        "title": "Shuttle 16A",
        "pickup_spot": "Brotman Hall",
        "destination": "Hillside Commons",
        "trip_time": 10,
        "wait_time": 8,
        "accessibility": [
            "Wheelchair",
            "Mobility aid",
            "Extra boarding time",
            "Service animal"
        ]
    }
]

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
def get_shuttle_options(form: dict[str, str | list[str]]) -> tuple[State, list[Ride]]:
    # Get the user's trip details
    trip_date = form["trip_date"]
    arrival_time = form["arrival_time"]
    current_location = form["current_location"]
    destination = form["destination"]
    accessibility_needs = form["accessibility_needs"]
    # Store matching shuttle rides
    available_rides = []
    alternative_rides = []

    # Loop through all mock shuttle routes
    for route in SHUTTLE_ROUTES:
        # Check if the pickup location matches
        if route["pickup_spot"].lower() != current_location.lower():
            continue
        # Check if the destination matches
        if route["destination"].lower() != destination.lower():
            continue
        # Check if all accessibility needs are supported
        if not all(need in route["accessibility"] for need in accessibility_needs):
            continue
        # Convert the requested arrival time into a datetime
        requested_arrival = datetime.strptime(f"{trip_date} {arrival_time}", "%m/%d/%Y %I:%M %p")
        # Calculate the shuttle pickup time
        pickup_time = datetime.now() + timedelta(minutes=route["wait_time"])
        # Use the selected trip date
        pickup_time = pickup_time.replace(
            year=requested_arrival.year,
            month=requested_arrival.month,
            day=requested_arrival.day)
        # Calculate when the shuttle will reach the destination
        shuttle_arrival = pickup_time + timedelta(minutes=route["trip_time"])