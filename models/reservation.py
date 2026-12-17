from dataclasses import dataclass
from datetime import datetime, timedelta
from models.ride import Ride

@dataclass
class Reservation:
    shuttle: str
    trip_date: str
    pickup_time: str
    arrival_time: str
    pickup_stop: str
    destination: str
    needs: str
    accommodations: str
    boarding: str
    status: str = 'reserved'
    vehicle_id: str = 'Not assigned'

    @classmethod
    def from_ride(cls, ride: Ride, form: dict):
        pickup = datetime.strptime(
            f"{form['trip_date']} {ride.pickup_time}",
            "%Y-%m-%d %I:%M %p"
        )

        duration = int(ride.trip_time.split()[0])
        arrival = pickup + timedelta(minutes=duration)

        boarding = []
        # TODO: Populate "Boarding" based on form['accessibility_needs']
        if "Wheelchair" in form['accessibility_needs']:
            boarding += ["Unassisted", "Ramp"]
        if "Extra boarding time" in form['accessibility_needs']:
            boarding += ["10 Extra Minutes"]
        return cls(
            shuttle=ride.title,
            trip_date=form['trip_date'],
            pickup_time=ride.pickup_time,
            arrival_time=arrival.strftime('%I:%M %p').lstrip('0'),
            pickup_stop=ride.pickup_spot,
            destination=form['destination'],
            needs=form['accessibility_needs'],
            accommodations=ride.accommodations,
            boarding=", ".join(boarding) if boarding != [] else "Not specified",
        )