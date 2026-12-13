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
        requested_arrival = datetime.fromisoformat(f"{trip_date}T{arrival_time}")
        # Determine the starting time for the shuttle search
        if requested_arrival.date() == datetime.now().date():
            search_time = datetime.now()
        else:
            # For future trips, simulate a search 30 minutes before arrival
            search_time = requested_arrival - timedelta(minutes=30)

        # Calculate the shuttle pickup time
        pickup_time = search_time + timedelta(minutes=route["wait_time"])
        # Calculate when the shuttle will reach the destination
        shuttle_arrival = pickup_time + timedelta(minutes=route["trip_time"])
        # Create a description of supported accessibility needs
        accommodations = ", ".join(route["accessibility"])

        # Create a Ride object
        ride = Ride(
            title=route["title"],
            pickup_time=pickup_time.strftime("%I:%M %p"),
            trip_time=f'{route["trip_time"]} minutes',
            pickup_spot=route["pickup_spot"],
            accommodations=accommodations
        )
        # Check if the shuttle arrives on time
        if shuttle_arrival <= requested_arrival:
            available_rides.append(ride)
        else:
            alternative_rides.append(ride)

    # Return available rides if any exist
    if available_rides:
        return State.AVAILABLE, available_rides

    # Return alternative rides if no rides arrive on time
    if alternative_rides:
        return State.ALTERNATIVE, alternative_rides

    # No matching shuttles found
    return State.NONE, []