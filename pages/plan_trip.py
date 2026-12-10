from nicegui import app, ui
from styles import plan_trip_page_style
from components.header import create_header
from components.accessibility_needs_dialog import AccessibilityNeedsDialog
from components.confirm_trip_dialogs import ConfirmTripDialogs
from components.shuttle_options import get_shuttle_options

class PlanTripPage:
    LOCATIONS = [
        'Brotman Hall', 
        'Engineering 1', 
        'Engineering 2', 
        'Engineering 3', 
        'Engineering 4', 
        'Hillside Commons', 
        'Hillside Dining Hall', 
        'Hillside Village', 
        'Kinesiology', 
        'Liberal Arts 1', 
        'Library', 
        'Psychology', 
        'The Outpost Grill',
        'Vivian Engineering Center'
    ]

    DESTINATIONS = [
        'Academic Services', 
        'Engineering 3', 
        'Hillside Commons', 
        'Hillside Dining Hall', 
        'Hillside Village',
        'Library', 
        'Psychology', 
        'Vivian Engineering Center'
    ]

    def __init__(self) -> None:
        create_header(self.__class__.__name__)
        app.storage.user['trip_details'] = {}
        self.accessibility_needs = []
        self.create_content()

    def create_content(self):
        ui.add_css(plan_trip_page_style)

        with ui.row().classes('w-full items-stretch gap-4 flex-col lg:flex-row'):
            # Trip details form card
            with ui.card().classes('w-full lg:w-5/12 bg-gray-300'):
                ui.label('Trip Details').classes('text-xl font-bold')

                # Trip date/Arrival Time
                with ui.row().classes('w-full'):
                    with ui.column().classes('flex-1 gap-1'):
                        ui.label('Trip Date').classes('text-xs font-bold')
                        self.trip_date = ui.input(placeholder='Enter trip date') \
                            .props(f'outlined dense type=date') \
                            .classes('w-full trip-field')

                    with ui.column().classes('flex-1 gap-1'):
                        ui.label('Arrive By').classes('text-xs font-bold')
                        self.arrival_time = ui.input(placeholder='Enter arrival time') \
                            .props(f'outlined dense type=time') \
                            .classes('w-full trip-field')

                # Accessibility Needs
                with ui.column().classes('flex-1 gap-1'):
                    self.accessibility_summary = ui.label(
                        'Accessibility Needs'
                    ).classes('text-xs font-bold')

                    self.accessibility_dialog = AccessibilityNeedsDialog(
                        on_done=self.update_accessibility_summary
                    )

                    with ui.row().classes('gap-0') as self.needs_chips:
                        ui.chip(text='Add Accessibility Need', 
                            icon="add",
                            on_click=self.accessibility_dialog.open
                        ).props('outline rounded').classes("!bg-white")

                # Current Location
                with ui.column().classes('w-full gap-1'):
                    ui.label('Current Location').classes('text-xs font-bold')

                    with ui.row() \
                    .classes('w-full gap-2 pr-1 flex-nowrap trip-field items-center') \
                    .style('border: 1px solid rgba(0, 0, 0, 0.24);'):
                        self.current_location = ui.select(
                            options=self.LOCATIONS,
                            label='Enter current location',
                            with_input=True,
                        ) \
                        .props(f'outlined dense hide-dropdown-icon use-chips') \
                        .classes('w-full trip-field')

                        ui.button(
                            text='Use My Location', 
                            color="black",
                            on_click=self.use_my_location
                        ) \
                        .props('outline rounded dense no-caps') \
                        .classes('rounded-full whitespace-nowrap !bg-white')

                        ui.button(
                            text='Clear', 
                            color="black",
                            on_click=lambda: self.current_location.set_value(None)
                        ) \
                        .props('outline rounded dense no-caps') \
                        .classes('rounded-full whitespace-nowrap !bg-white')

                # Destination
                with ui.card().classes('w-full gap-3 bg-gray-400'):
                    # Field
                    with ui.column().classes('w-full gap-1'):
                        ui.label('Destination').classes('text-xs font-bold')

                        with ui.row() \
                        .classes('w-full gap-2 pr-1 flex-nowrap trip-field items-center') \
                        .style('border: 1px solid rgba(0, 0, 0, 0.24);'):
                            self.destination = ui.select(
                                options=self.DESTINATIONS,
                                label='Search for destination',
                                with_input=True,
                                on_change=
                                    lambda place: 
                                        self.update_recent_places(place.value)
                            ) \
                            .props(f'outlined dense hide-dropdown-icon use-chips') \
                            .classes('w-full trip-field')

                            ui.button(
                                text='Clear', 
                                color="black",
                                on_click=lambda: self.destination.set_value(None)
                            ) \
                            .props('outline rounded dense no-caps') \
                            .classes('rounded-full whitespace-nowrap !bg-white')

                    with ui.column().classes('w-full gap-1'):
                        ui.label('Recent Destinations').classes('text-xs font-bold')

                        self.places_chips()

                ui.button(
                    text='Confirm Trip',
                    on_click=self.search_rides,
                ).classes('w-full')

            # Map card
            with ui.card().classes('w-full lg:flex-1 bg-gray-600 items-center'):
                ui.label('Map').classes('text-xl text-white font-bold')

                with ui.element('div').classes(
                    'w-full h-full bg-gray-200 rounded ' \
                    'flex items-center justify-center'
                ):
                    ui.label(
                        'Map showing your location, shuttle stops, '
                        'and the selected route'
                    ).classes('text-center text-gray-600')

        self.results = ui.column().classes('w-full gap-3')

    def update_accessibility_summary(self, selected_needs):
        self.accessibility_needs = list(selected_needs)
        self.needs_chips.clear()

        with self.needs_chips:
            if selected_needs:
                for need in selected_needs:
                    ui.chip(text=need, 
                        icon='label', 
                        color='silver', 
                        removable=True, 
                        on_value_change=lambda _, need=need: 
                            self.accessibility_dialog.remove_need(need)
                    )

            ui.chip(text='Add Accessibility Need', 
                icon="add",
                on_click=self.accessibility_dialog.open
            ).props('outline rounded').classes("!bg-white")

    def use_my_location(self):
        self.current_location.set_value("The Outpost Grill")
        ui.notify('Looking up your location…')

    @ui.refreshable_method
    def places_chips(self):
        with ui.row().classes('gap-0'):
            for stop in app.storage.user['recent_places']:
                ui.chip(
                    text=stop, 
                    color="white", 
                    on_click=lambda _, stop=stop: self.destination.set_value(stop)
                )
        
    def update_recent_places(self, location):
        if location not in app.storage.user['recent_places']:
            app.storage.user['recent_places'].append(location)

        self.places_chips.refresh()

    def search_rides(self):
        # if not self.trip_date.value:
        #     ui.notify('Choose a trip date', type='warning')
        #     return
        
        # if not self.arrival_time.value:
        #     ui.notify('Choose an arrival time', type='warning')
        #     return
        
        # if not self.current_location.value or not self.destination.value:
        #     ui.notify('Choose a starting point and destination.', type='warning')
        #     return

        # if self.current_location.value == self.destination.value:
        #     ui.notify('Choose two different locations.', type='warning')
        #     return

        # app.storage.user['trip_details'] = {
        #     "trip_date": self.trip_date.value,
        #     "arrival_time": self.trip_date.value,
        #     "accessibility_needs": self.accessibility_needs,
        #     "current_location": self.current_location.value,
        #     "destination": self.destination.value
        # }

        calculated_state, calculated_shuttle_options = \
            get_shuttle_options(self.current_location, self.destination)

        self.confirm_trip_dialog = ConfirmTripDialogs(
            current_location=self.current_location.value or "The Outpost Grill",
            destination=self.destination.value or "Library",
            needs=self.accessibility_needs or ["Wheelchair"],
            state=calculated_state,
            shuttle_options=calculated_shuttle_options,
            on_select_ride=self.select_ride,
        )

        self.confirm_trip_dialog.open()

        # self.results.clear()

        # # TODO: Use dialog popup instead of label at bottom of page
        # # TODO: Add "Alternative" and "None" options
        # # TODO: Add styling to adhere to prototype
        # # TODO: Add "Ride Reserved" confirmation
        # with self.results:
        #     ui.label('Available Rides').classes('text-xl font-bold')

        #     with ui.card().classes('w-full'):
        #         ui.label('Shuttle option').classes('text-lg font-bold')
        #         ui.label(f'{self.current_location.value} to {self.destination.value}')

        #         ui.button(
        #             text="Update Details",
        #             on_click=self.results.clear
        #         )
        #         ui.button(
        #             text="Select Ride",
        #             on_click=self.select_ride,
        #         )

    def select_ride(self, selected_option):
        if self.confirm_trip_dialog is not None:
            self.confirm_trip_dialog.dialog.delete()
        ui.notify('Reservation submitted (Implement later).')