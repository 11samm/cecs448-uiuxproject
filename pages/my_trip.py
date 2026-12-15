from cProfile import label

from dataclasses import asdict
from nicegui import ui, app
from components.header import create_header
from components.trip_map import TripMap

class MyTripPage:

    def __init__(self)-> None:
        create_header(self.__class__.__name__)
        self.create_content()

    def create_content(self):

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
                        # this is a placeholder, we need to find out how the minutes are chosen,
                        # If we make sure that all suggested trips take between 10-20 mins, then I can
                        # make it so that every minute is 1 second that way we can see everything in action
                        ui.label('ETA: [-- min]').classes('text-2xl font-bold')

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
                reservation = app.storage.user.get('reservation') or {}
                TripMap(
                    app.storage.user.get('trip_details', {}).get('current_location'),
                    reservation.get('destination'),
                    reservation.get('pickup_stop'),
                    reservation.get('shuttle'),
                )

    # Status Update --> Cancel Trip --> Cancel Dialog --> Confirm Cancellation pressed
    def reset_reservation(self): 
        app.storage.user['reservation'] = None
        ui.navigate.to('/plan-trip')