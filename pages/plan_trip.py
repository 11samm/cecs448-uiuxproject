from nicegui import app, ui
from styles import plan_trip_page_style
from components.header import create_header
from components.accessibility_needs_dialog import AccessibilityNeedsDialog
from components.route_preview import route_preview
from data import mock_data
import trip_state as ts


class PlanTripPage:
    STOPS = list(mock_data.STOPS)  # Stop names live in data/mock_data.py

    def __init__(self) -> None:
        self.form = ts.get_form()  # Saved in the visitor's session, so edits are kept
        self.search_result = None
        self.reserved = None  # Reservation made on this page view (shows "Ride Reserved")

        create_header(self.__class__.__name__)
        self.create_content()

    def create_content(self):
        ui.add_css(plan_trip_page_style)

        self.active_trip_banner()

        with ui.row().classes('w-full items-stretch gap-4 flex-col lg:flex-row'):
            # Trip details form card
            with ui.card().classes('w-full lg:w-5/12 bg-gray-300'):
                ui.label('Trip Details').classes('text-xl font-bold')

                # Trip date/Arrival Time
                with ui.row().classes('w-full'):
                    self.trip_date = ui.input(label='Trip Date') \
                        .bind_value(self.form, 'date') \
                        .props('outlined dense stack-label type=date') \
                        .classes('flex-1 trip-field')

                    self.arrival_time = ui.input(label='Arrive By') \
                        .bind_value(self.form, 'arrive_by') \
                        .props('outlined dense stack-label type=time') \
                        .classes('flex-1 trip-field')

                # Accessibility Needs
                with ui.column().classes('flex-1 gap-1'):
                    ui.label('Accessibility Needs').classes('text-xs font-bold')

                    self.accessibility_dialog = AccessibilityNeedsDialog(
                        on_done=self.update_accessibility_summary,
                        selected=self.form['needs'],
                    )

                    self.needs_chips = ui.row().classes('gap-0')
                    self.render_needs_chips()

                # Current Location (pickup stop)
                with ui.row() \
                .classes('w-full gap-2 pr-1 flex-nowrap trip-field items-center') \
                .style('border: 1px solid rgba(0, 0, 0, 0.24);'):
                    self.current_location = ui.select(
                        options=self.STOPS,
                        label='Pickup Location',
                        with_input=True,
                        on_change=self.route_changed,
                    ) \
                    .bind_value(self.form, 'pickup') \
                    .props('outlined dense hide-dropdown-icon use-chips') \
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
                    .props('outline rounded dense no-caps aria-label="Clear current location"') \
                    .classes('rounded-full whitespace-nowrap !bg-white')

                # Destination
                with ui.card().classes('w-full gap-3 bg-gray-400'):
                    with ui.row() \
                    .classes('w-full gap-2 pr-1 flex-nowrap trip-field items-center') \
                    .style('border: 1px solid rgba(0, 0, 0, 0.24);'):
                        self.destination = ui.select(
                            options=self.STOPS,
                            label='Destination',
                            with_input=True,
                            on_change=self.route_changed,
                        ) \
                        .bind_value(self.form, 'destination') \
                        .props('outlined dense hide-dropdown-icon use-chips') \
                        .classes('w-full trip-field')

                        ui.button(
                            text='Clear',
                            color="black",
                            on_click=lambda: self.destination.set_value(None)
                        ) \
                        .props('outline rounded dense no-caps aria-label="Clear destination"') \
                        .classes('rounded-full whitespace-nowrap !bg-white')

                    # Quick-pick destinations (demo stops from Assignment 3)
                    with ui.column().classes('w-full gap-1'):
                        ui.label('Campus Stops (quick pick)').classes('text-xs font-bold')

                        with ui.row().classes('gap-0') as self.places_chips:
                            for stop in self.STOPS:
                                ui.chip(
                                    text=stop,
                                    color="white",
                                    on_click=lambda _, stop=stop: self.destination.set_value(stop)
                                ).props(f'aria-label="Set destination to {stop}"')

                # Validation summary (stays on the page, announced to screen readers)
                self.error_summary = ui.label('').classes('w-full text-red-800 font-semibold') \
                    .props('role=alert')

                ui.button(
                    text='Confirm Trip',
                    on_click=self.search_rides,
                ).classes('w-full')

            # Simulated route preview (replaces the map placeholder)
            with ui.card().classes('w-full lg:flex-1 bg-gray-600'):
                self.route_card = ui.column().classes('w-full')
                self.render_route_preview()

        self.results = ui.column().classes('w-full gap-3').props('aria-live=polite')

    # ------------------------------------------------------------------ helpers
    def active_trip_banner(self):
        reservation = ts.get_reservation()
        if not reservation:
            return
        with ui.row().classes('status-box w-full items-center justify-between'):
            ui.label(
                f'You have an active trip: shuttle {reservation["shuttle_id"]} from '
                f'{reservation["pickup_stop"]} to {reservation["destination"]} '
                f'(pickup {ts.format_time(reservation["pickup_time"])}). '
                'Booking a new ride will replace it.'
            )
            ui.button('View My Trip', on_click=lambda: ui.navigate.to('/my-trip'))

    def render_route_preview(self):
        if not hasattr(self, 'route_card'):  # on_change can fire while the page is still being built
            return
        self.route_card.clear()
        with self.route_card:
            route_preview(self.form.get('pickup'), self.form.get('destination'))

    def route_changed(self, _=None):
        self.render_route_preview()

    def render_needs_chips(self):
        self.needs_chips.clear()

        with self.needs_chips:
            needs = self.form['needs']
            if not needs:
                ui.label('None selected').classes('text-sm pr-2 self-center')
            for need in needs:
                ui.chip(text=need,
                    icon='label',
                    color='silver',
                    removable=True,
                    on_value_change=lambda _, need=need:
                        self.accessibility_dialog.remove_need(need)
                ).props(f'aria-label="{need} (press Delete or use the x to remove)"')

            ui.chip(text='Add Accessibility Need',
                icon="add",
                on_click=self.accessibility_dialog.open
            ).props('outline rounded').classes("!bg-white")

    def update_accessibility_summary(self, selected_needs):
        order = [name for name, _ in AccessibilityNeedsDialog.NEED_OPTIONS]
        self.form['needs'] = sorted(selected_needs, key=order.index)
        self.render_needs_chips()

    def use_my_location(self):
        self.current_location.set_value(mock_data.SIMULATED_CURRENT_LOCATION)
        ui.notify(f'Simulated location: {mock_data.SIMULATED_CURRENT_LOCATION}')

    def show_errors(self, errors: dict):
        fields = {
            'date': self.trip_date,
            'arrive_by': self.arrival_time,
            'pickup': self.current_location,
            'destination': self.destination,
        }
        for key, element in fields.items():
            if key in errors:
                element.props(f'error error-message="{errors[key]}"')
            else:
                element.props(remove='error error-message')

        if errors:
            self.error_summary.set_text(
                'Please fix the following: ' + ' '.join(errors.values())
            )
        else:
            self.error_summary.set_text('')

    # ------------------------------------------------------------------ search
    def search_rides(self):
        errors = ts.validate_form(self.form)
        self.show_errors(errors)
        if errors:
            self.results.clear()
            return

        self.search_result = ts.search_rides(self.form)
        self.reserved = None
        self.render_results()

    def render_results(self):
        self.results.clear()
        result = self.search_result
        if result is None:
            return

        with self.results:
            summary = (
                f'{self.form["pickup"]} to {self.form["destination"]} on '
                f'{ts.format_date(self.form["date"])}, arrive by {ts.format_time(self.form["arrive_by"])}. '
                f'Accessibility needs: {", ".join(self.form["needs"]) or "none"}.'
            )

            if result['result'] == 'none':
                ui.label('No Rides Available').classes('text-xl font-bold')
                with ui.column().classes('status-box status-box-error w-full'):
                    ui.label('Status: No accessible rides available for this trip.').classes('font-bold')
                    ui.label(result['reason'])
                    ui.label(summary).classes('text-sm')
                    with ui.row().classes('gap-2'):
                        ui.button('Change Trip Details', on_click=self.edit_details)
                        ui.button('Get Help', on_click=lambda: ui.navigate.to('/help')).props('outline')
                return

            if result['result'] == 'alternative':
                ui.label('Alternative Shuttles').classes('text-xl font-bold')
                with ui.column().classes('status-box status-box-warning w-full'):
                    ui.label(f'Status: {result["reason"]}').classes('font-bold')
                    ui.label(
                        f'The option below arrives about {result["late_by"]} minutes after your '
                        'requested time. You can reserve it or change your trip details.'
                    )
            else:
                ui.label('Available Rides').classes('text-xl font-bold')

            ui.label(summary).classes('text-sm')

            for option in result['options']:
                self.ride_card(option, alternative=result['result'] == 'alternative')

            ui.button('Update Details', on_click=self.edit_details).props('outline')

    def ride_card(self, option: dict, alternative: bool):
        with ui.card().classes('w-full'):
            ui.label(f'Shuttle {option["shuttle_id"]} - {option["route"]}').classes('text-lg font-bold')
            ui.label(f'Pickup stop: {option["pickup_stop"]} ({option["bay"]})')
            ui.label(f'Scheduled pickup: {ts.format_time(option["pickup_time"])}')
            arrival = f'Arrives at {option["destination"]}: {ts.format_time(option["arrival_time"])}'
            if alternative:
                arrival += ' (later than requested)'
            ui.label(arrival)
            if option['wheelchair_spaces_open'] > 0:
                ui.label(f'Wheelchair space: Available ({option["wheelchair_spaces_open"]} open)')
            else:
                ui.label('Wheelchair space: Not available (space already taken)')

            if option['problems']:
                with ui.column().classes('status-box status-box-error w-full gap-0'):
                    ui.label('Not reservable for your selected accessibility needs:').classes('font-bold')
                    for problem in option['problems']:
                        ui.label(f'- {problem}')
                ui.button('Select Ride').props('disable') \
                    .tooltip('Unavailable for your selected accessibility needs')
            else:
                ui.label('Compatible with your selected accessibility needs.').classes('text-green-900')
                ui.button('Select Ride', on_click=lambda _, o=option: self.review_ride(o))

    def edit_details(self):
        self.results.clear()
        self.search_result = None
        self.trip_date.run_method('focus')

    # ------------------------------------------------------------- reserve
    def review_ride(self, option: dict):
        existing = ts.get_reservation()

        with ui.dialog() as dialog, ui.card().classes('w-full max-w-lg'):
            ui.label('Review Your Ride').classes('text-xl font-bold')
            ui.label(f'Shuttle {option["shuttle_id"]} - {option["route"]}').classes('font-semibold')
            ui.label(f'Date: {ts.format_date(self.form["date"])}')
            ui.label(f'Pickup: {option["pickup_stop"]} ({option["bay"]}) at {ts.format_time(option["pickup_time"])}')
            ui.label(f'Drop-off: {option["destination"]} at {ts.format_time(option["arrival_time"])}')
            ui.label(f'Accessibility needs: {", ".join(self.form["needs"]) or "none"}')
            if 'Wheelchair' in self.form['needs']:
                ui.label('A wheelchair space will be reserved for you.')
            if existing:
                ui.label(
                    f'This replaces your current reservation on shuttle {existing["shuttle_id"]}.'
                ).classes('status-box status-box-warning w-full')
            with ui.row().classes('w-full justify-end gap-2'):
                ui.button('Go Back', on_click=dialog.close).props('outline')
                ui.button('Confirm Reservation', on_click=lambda: self.confirm_reservation(option, dialog))
        dialog.open()

    def confirm_reservation(self, option: dict, dialog):
        reservation = ts.build_reservation(option, self.form)
        ts.save_reservation(reservation)
        app.storage.user['trip_notice'] = None
        dialog.close()
        ui.notify('Ride reserved', type='positive')  # before clear(): the dialog lives inside self.results

        self.results.clear()
        with self.results:
            ui.label('Ride Reserved').classes('text-xl font-bold')
            with ui.column().classes('status-box status-box-success w-full'):
                ui.label(f'Status: Booked. Confirmation {reservation["confirmation"]}.').classes('font-bold')
                ui.label(
                    f'Shuttle {reservation["shuttle_id"]} will pick you up at {reservation["pickup_stop"]} '
                    f'({reservation["bay"]}) at {ts.format_time(reservation["pickup_time"])} on '
                    f'{ts.format_date(reservation["date"])}.'
                )
                ui.label(ts.wheelchair_space_text(reservation))
                ui.button('Go to My Trip', on_click=lambda: ui.navigate.to('/my-trip'))
