def get_shuttle_options(current_location, destination):
    # Populate rides with mock data based on current_location and destination selection
    # Hardcoded routes
    calculated_state = 'none'
    rides = [
        Ride(
            "Shuttle 13A",
            "9:27 PM",
            "12 minutes",
            "Vivian Engineering Center",
            "Wheelchair space available"
        )
    ]
    return calculated_state, rides

class Ride:
    def __init__(self, title, arrival_time, trip_time, pickup_spot, accomodations):
        self.title = title
        self.arrival_time = arrival_time
        self.trip_time = trip_time
        self.pickup_spot = pickup_spot
        self.accommodations = accomodations