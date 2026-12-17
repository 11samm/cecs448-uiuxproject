from nicegui import ui
from models.ride import Ride
from components.shuttle_options import State

class ConfirmTripDialogs:
    def __init__(self, current_location, destination, needs, state: State, shuttle_options: list[Ride], on_select_ride):
        self.current_location = current_location
        self.destination = destination
        self.needs = needs
        self.state = state.value
        self.shuttle_options = shuttle_options
        self.on_select_ride = on_select_ride

        self.selected_ride = None
        self.ride_cards = []

        self._build_content()

    def _build_content(self):
        titles = {
            'available': 'Available Rides',
            'alternative': 'Alternative Shuttles',
            'none': 'No Rides Available',
        }

        with ui.dialog().props('persistent') as self.dialog:
            with ui.card().classes('w-full max-w-xl rounded-xl bg-white p-5'):
                ui.label(titles[self.state]).classes('text-lg font-bold')

                if self.state == State.AVAILABLE.value:
                    self._build_available_dialog()
                elif self.state == State.ALTERNATIVE.value:
                    self._build_alternative_dialog()
                else:
                    self._build_none_dialog()

    def _build_available_dialog(self):
        self._notice(
            'Matching shuttle rides are available for this trip.',
            icon='check_circle',
            color='green',
        )
        ui.label('[Pickup Time]  ·  [Trip Length]  ·  [Pickup Spot]  ·  [Needs]').classes('text-sm text-gray-600')
        for option in self.shuttle_options:
            self._ride_card(option)
        self._action_buttons('Select Ride', self.select_ride)

    def _build_alternative_dialog(self):
        self._notice(
            'All shuttles matching the selected needs arrive later than the desired arrival time.',
            icon='warning',
            color='amber',
        )
        ui.label('Closest Alternative(s)').classes('font-semibold')
        ui.label('[Pickup Time]  ·  [Trip Length]  ·  [Pickup Spot]  ·  [Needs]').classes('text-sm text-gray-600')
        for option in self.shuttle_options:
            self._ride_card(option)
        self._action_buttons('Select Ride', self.select_ride)

    def _build_none_dialog(self):
        self._notice(
            'No accessible shuttles are available for this trip.',
            icon='error',
            color='red',
        )
        with ui.card().classes('w-full bg-gray-200 text-center'):
            ui.label('No alternatives found').classes('font-semibold')
            ui.label(
                'Update your trip details or request assistance from a representative.'
            ).classes('text-sm text-gray-600')

        with ui.row().classes('w-full justify-end gap-2'):
            ui.button('Update Details', on_click=self.dialog.close).props('outline')
            ui.button(
                'Request Assistance',
                on_click=self.request_assistance,
            ).props('unelevated')

    def _notice(self, message, icon, color):
        with ui.row().classes('w-full items-center gap-2 rounded bg-gray-200 p-2'):
            ui.icon(icon, size="md", color=color)
            ui.label(message).classes('text-sm')

    def _ride_card(self, option: Ride):
        with ui.card() \
            .classes('w-full bg-gray-200 gap-1 cursor-pointer outline-2 outline-transparent ride-card') \
            .props('tabindex=0 role=button aria-pressed=false') as card:
            with ui.row().classes('w-full items-center justify-between'):
                ui.label(option.title).classes('font-semibold')
                badge = ui.badge('✔ Selected', color='green')
                badge.set_visibility(False)

            ui.label(option.pickup_time).classes('text-sm text-gray-600')
            ui.label(option.trip_time).classes('text-sm text-gray-600')
            ui.label(option.pickup_spot).classes('text-sm text-gray-600')
            ui.label(option.accommodations).classes('text-sm text-gray-600')

        self.ride_cards.append((option, card, badge))
        card.on('click', lambda: self._set_selected_ride(option))
        # Keyboard selection
        card.on('keydown.enter.prevent', lambda: self._set_selected_ride(option))
        card.on('keydown.space.prevent', lambda: self._set_selected_ride(option))

    def _set_selected_ride(self, selected_ride: Ride):
        self.selected_ride = selected_ride

        for ride, card, badge in self.ride_cards:
            selected = ride is selected_ride

            badge.set_visibility(selected)

            card.props(
                add=f'aria-pressed={str(selected).lower()}'
            )

            card.classes(
                add='outline-gray-800' if selected else 'outline-transparent',
                remove='outline-transparent' if selected else 'outline-gray-800'
            )

    def _action_buttons(self, primary_label, action):
        with ui.row().classes('w-full justify-end gap-2'):
            ui.button('Update Details', on_click=self.dialog.close).props('outline')
            ui.button(primary_label, on_click=action).props('unelevated')

    def select_ride(self):
        if self.selected_ride is None:
            ui.notify("Select a ride to confirm", type='warning')
            return
        self.dialog.close()
        self.on_select_ride(self.selected_ride)

    def request_assistance(self):
        self.dialog.close()
        ui.navigate.to('/help')

    def open(self):
        self.dialog.open()