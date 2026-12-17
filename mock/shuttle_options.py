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
        "wait_time": 2,
        "accessibility": [
            "Wheelchair",
            "Mobility aid",
            "Service animal"
        ]
    },
    { # Use for 'Alternative' case
        "title": "Shuttle 27C",
        "pickup_spot": "Engineering 1",
        "destination": "Library",
        "trip_time": 18, #15,
        "wait_time": 8, #2,
        "accessibility": [
            "Wheelchair",
            "Mobility aid",
            "Service animal"
        ]
    },
    # Delayed after placing reservation case.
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
    },
    # Alternative for the delayed case (Switch to Another Shuttle)
    {
        "title": "Shuttle 22B",
        "pickup_spot": "Brotman Hall",
        "destination": "Hillside Commons",
        "trip_time": 12,
        "wait_time": 5,
        "accessibility": [
            "Wheelchair",
            "Mobility aid",
            "Extra boarding time",
            "Service animal"
        ]
    }
]