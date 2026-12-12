from dataclasses import dataclass

@dataclass
class Ride:
    title: str
    pickup_time: str
    trip_time: str
    pickup_spot: str
    accommodations: str