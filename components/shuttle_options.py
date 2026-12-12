from models.ride import Ride

def get_shuttle_options(form):
    # Populate rides with mock data based on form selections
    # Hardcoded routes
    calculated_state = 'available'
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