from datetime import datetime
from cProfile import label

from dataclasses import asdict
from nicegui import ui, app
from components.header import create_header
from components.trip_map import TripMap

# 1 second * DEMO_SPEED = time speed, so with 60 it means 1 second = 1 min
DEMO_SPEED = 60

class MyTripPage:

    def __init__(self)-> None:
        create_header(self.__class__.__name__)
        self.reservation = app.storage.user.get('reservation')

        # Remember when My Trip was first opened for this reservation, so leaving and returning doesn't restart the ETA
        self.reservation.setdefault('eta_start', datetime.now().isoformat())
        self.page_opened = datetime.fromisoformat(self.reservation['eta_start'])

        self.create_content()


    def create_content(self):
        res = self.reservation

        with ui.row().classes('w-full items-stretch gap-4 flex-col lg:flex-row'):

            with ui.card().classes('w-full lg:w-5/12 bg-gray-300'):
                # This is where the ui for viewing ride information is going
                with ui.column().classes('w-full'):
                    # Steppers that show the user how far along they are in the process
                    # TO-DO
                    # Cannot get stepper to show numbers inside of stepper circle
                    with ui.row().classes('w-full justify-center'):
                        # We're going to have to call stepper.next() whenever we hit the next step
                        with ui.stepper().props('flat').classes('w-full !bg-transparent') as stepper:
                            ui.step('Pickup')
                            ui.step('Boarding')
                            ui.step('En Route')
                            ui.step('Complete')

                    # Show status and ETA
                    with ui.row().classes('w-full justify-between items-center'):
                        ui.label('Shuttle on the way.').classes('bg-gray-600 text-white text-sm px-3 py-1')

                        # Minutes in large text, arrival time next to it in smaller text
                        with ui.row().classes('items-baseline gap-2'):
                            self.eta_label = ui.label().classes('text-2xl font-bold')
                            ui.label(f"({res['arrival_time']})").classes('text-sm text-gray-600')

                        self.update_eta() # Fill in the value right away
                        ui.timer(max(1, 30 / DEMO_SPEED), self.update_eta) # Then refresh (every second at DEMO_SPEED = 60)

                    # Shows the users the Shuttle ID
                    with ui.card().classes('w-full bg-transparent border-2 border-gray-600 rounded-lg').props('flat'):
                        ui.label('Alternative vehicle identifier').classes('text-sm text-gray-600')
                        ui.label('[SHUTTLE ####]').classes('text-3xl font-bold')

                    # Ride details (route, pickup stop/time, and reserved accommodation)
                    with ui.card().classes('w-full bg-white rounded-lg gap-1').props('flat'):
                        for label, value in [
                            ('Route', '[Route name]'),
                            ('Pickup Stop', '[Stop name]'),
                            ('Pickup Time', '[--:-- AM]'),
                            ('Wheelchair Space', '[Reserved]'),
                        ]:
                            with ui.row().classes('w-full justify-between'):
                                ui.label(label).classes('font-bold')
                                ui.label(value).classes('text-gray-600')

                    # Automatic status update countdown
                    with ui.card().classes('w-full bg-white rounded-lg items-center gap-1').props('flat'):
                        ui.label('Awaiting Automatic Status Update...').classes('font-bold')
                        ui.label('[XX seconds remaining]').classes('text-sm text-gray-600')

                    # TO-DO: Implement status refresh
                    ui.button('Get Shuttle Status', on_click=lambda: ui.notify('Get shuttle status (implement later).')) \
                        .classes('w-full text-white')

                    # For switching to alternative shuttle (MIGHT BE MISSING SOMETHING/INCORRECT):
                    # from datetime import datetime
                    # new_reservation = Reservation.from_ride(selected_alternative, app.storage.user['trip_details'])
                    # To change the shuttle id: new_reservation.shuttle = "Shuttle 25A"
                    # pickup = datetime.strptime(reservation.pickup_time) \
                    #                       + timedelta(minutes=10) \
                    # duration = int(ride.trip_time.split()[0])
                    # new_arrival_time = pickup + timedelta(minutes=duration)
                    # new_pickup_time = pickup.strftime('%I:%M %p').lstrip('0')

                    # new_reservation.pickup_time = new_pickup_time
                    # new_reservation.arrival_time = new_arrival_time
                    # app.storage.user['reservation'] = asdict(new_reservation)


            # TO-DO Map
            # - Show path from current location to pick-up location
            # - Show path from pickup location to destination
            # - Show driver on map ???
            with ui.card().classes('w-full lg:flex-1 bg-gray-600 items-center'):
                ui.label('Map').classes('text-xl text-white font-bold')
                TripMap()

    def minutes_until_arrival(self) -> int:
        # Minutes between the simulated time and the reserved arrival time (never below 0)
        res = self.reservation
        arrival = datetime.strptime(
            f"{res['trip_date']} {res['arrival_time']}",
            "%Y-%m-%d %I:%M %p"
        )
        # Real time since the page opened, multiplied by DEMO_SPEED
        elapsed = (datetime.now() - self.page_opened) * DEMO_SPEED
        simulated_now = self.page_opened + elapsed
        return max(0, int((arrival - simulated_now).total_seconds() // 60))

    def update_eta(self) -> None:
        # Called by the timer to refresh the ETA text
        self.eta_label.set_text(f"ETA: {self.minutes_until_arrival()} min")


    # Status Update --> Cancel Trip --> Cancel Dialog --> Confirm Cancellation pressed
    def reset_reservation(self):
        app.storage.user['reservation'] = None
        ui.navigate.to('/plan-trip')