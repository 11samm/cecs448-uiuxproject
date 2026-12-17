from nicegui import ui

from simulation.my_trip import DELAY_MINUTES
from mock.status_update import DELAY_INFORMATION, DESCRIPTION

# Shown on the My Trip page when something goes wrong with the user's shuttle
# The user picks one option and presses Confirm, and the matching callback is called after the dialog closes
class StatusUpdateDialog:
    def __init__(self, new_eta, alternative, on_keep_waiting, on_switch, on_assistance, on_cancel):
        self.new_eta = new_eta
        self.alternative = alternative # Lines describing another shuttle, None if there is no other shuttle
        self.actions = {
            'keep_waiting': on_keep_waiting,
            'switch': on_switch,
            'assistance': on_assistance,
            'cancel': on_cancel,
        }

        self.selected = 'keep_waiting'
        self.cards = {}
        self.badges = {}

        self._build_content()

    def _build_content(self):
        with ui.dialog().props('persistent') as self.dialog:
            with ui.card().classes('w-full max-w-xl rounded-xl bg-white p-5 gap-3'):
                ui.label('Status Update').classes('w-full text-center text-2xl font-bold')

                # Why the user is seeing this dialog
                with ui.row().classes(
                    'w-full items-center gap-2 flex-nowrap rounded-lg '
                    'bg-gray-200 border-2 border-gray-600 p-3'
                ):
                    ui.icon('warning', size='md')
                    with ui.column().classes('gap-0'):
                        ui.label(DELAY_INFORMATION).classes('font-bold text-sm')
                        ui.label(DESCRIPTION).classes('text-sm')

                with self._option('keep_waiting', 'Keep Waiting'):
                    ui.label(f'Wait about {DELAY_MINUTES} more minutes').classes('text-sm text-gray-600')
                    ui.label(f'New ETA: {self.new_eta}').classes('text-sm text-gray-600')

                with self._option('switch', 'Switch to Another Shuttle', enabled=self.alternative is not None):
                    if self.alternative is None:
                        ui.label('No other shuttles are available for this trip.').classes('text-sm text-gray-600')
                    for line in self.alternative or []:
                        ui.label(line).classes('text-sm text-gray-600')

                with self._option('assistance', 'Request Assistance'):
                    ui.label(
                        'Get virtual or physical support from a staff member on the Help page.'
                    ).classes('text-sm text-gray-600')

                self._option('cancel', 'Cancel Trip')

                with ui.row().classes('w-full justify-center'):
                    ui.button('Confirm', on_click=self._confirm) \
                        .props('no-caps unelevated') \
                        .classes('!bg-gray-800 text-white px-6 rounded-lg')

        self.select(self.selected)

    # Builds a selectable card with a title and a "Selected" badge, the caller adds the card's details
    def _option(self, key, title, enabled=True):
        color = '!bg-red-600 text-white' if key == 'cancel' else '!bg-gray-200'
        card = ui.card().classes(f'w-full gap-1 rounded-lg {color} border-2 border-transparent')
        with card:
            with ui.row().classes('w-full items-center justify-between'):
                ui.label(title).classes('font-semibold')
                self.badges[key] = ui.badge('✔ Selected')

        self.cards[key] = card
        if enabled:
            # Works with the mouse and the keyboard
            card.classes('cursor-pointer').props('tabindex=0 role=radio')
            card.on('click', lambda _, key=key: self.select(key))
            card.on('keydown.enter', lambda _, key=key: self.select(key))
            card.on('keydown.space.prevent', lambda _, key=key: self.select(key))
        else:
            card.classes('opacity-60').props('aria-disabled=true')
        return card

    # Mark one card as selected, and the others as not selected
    def select(self, key):
        self.selected = key
        for card_key, card in self.cards.items():
            if card_key == key:
                card.classes(add='border-gray-700', remove='border-transparent')
                card.props('aria-checked=true')
            else:
                card.classes(add='border-transparent', remove='border-gray-700')
                card.props('aria-checked=false')
            self.badges[card_key].set_visibility(card_key == key)

    def _confirm(self):
        action = self.actions[self.selected]
        self.dialog.close()
        action()

    def open(self):
        self.dialog.open()


# Asks the user to confirm before their trip is canceled, extra layer of confirmation
class CancelTripDialog:
    def __init__(self, on_yes, on_no):
        self.on_yes = on_yes
        self.on_no = on_no

        self._build_content()

    def _build_content(self):
        with ui.dialog().props('persistent') as self.dialog:
            with ui.card().classes('w-full max-w-md rounded-xl bg-white p-5 gap-3'):
                with ui.row().classes('items-center gap-2'):
                    ui.icon('warning', size='sm')
                    ui.label('Cancel Trip?').classes('text-2xl font-bold')

                ui.label(
                    "Are you sure you want to cancel your trip? This can't be undone."
                ).classes('text-sm text-gray-700')

                with ui.row().classes('w-full justify-end gap-2'):
                    ui.button('No', on_click=self._no).props('outline no-caps')
                    ui.button('Yes, cancel trip', on_click=self._yes) \
                        .props('no-caps unelevated') \
                        .classes('!bg-red-600 text-white') # Red, like the Cancel Trip card

    def _yes(self):
        self.dialog.close()
        self.on_yes()

    def _no(self):
        self.dialog.close()
        self.on_no()

    def open(self):
        self.dialog.open()


# Lets the user pick another shuttle for their trip, or go back to the other options
# options is a list of {'ride': <Ride>, 'lines': [<text>, ...]}, the first line is the card's title
class AlternativeRidesDialog:
    def __init__(self, summary, options, on_select, on_back):
        self.summary = summary # Short description of the trip, shown under the title
        self.options = options
        self.on_select = on_select # Called with the chosen Ride
        self.on_back = on_back

        self.selected = 0
        self.cards = []
        self.badges = []

        self._build_content()

    def _build_content(self):
        with ui.dialog().props('persistent') as self.dialog:
            with ui.card().classes('w-full max-w-xl rounded-xl bg-white p-5 gap-3'):
                ui.label('Status Update - Alternative Rides').classes('text-xl font-bold')
                ui.label(self.summary).classes('text-sm text-gray-600')

                for index, option in enumerate(self.options):
                    self._build_card(index, option['lines'])

                with ui.row().classes('w-full justify-end gap-2'):
                    ui.button('Other Options', on_click=self._back).props('outline no-caps')
                    ui.button('Select Ride', on_click=self._select) \
                        .props('no-caps unelevated') \
                        .classes('!bg-gray-800 text-white')

        self.select(self.selected)

    def _build_card(self, index, lines):
        card = ui.card().classes('w-full gap-1 rounded-lg !bg-gray-200 border-2 border-transparent')
        with card:
            with ui.row().classes('w-full items-center justify-between'):
                ui.label(lines[0]).classes('font-semibold')
                self.badges.append(ui.badge('✔ Selected'))
            for line in lines[1:]:
                ui.label(line).classes('text-sm text-gray-600')

        self.cards.append(card)

        # Works with the mouse and the keyboard
        card.classes('cursor-pointer').props('tabindex=0 role=radio')
        card.on('click', lambda _, index=index: self.select(index))
        card.on('keydown.enter', lambda _, index=index: self.select(index))
        card.on('keydown.space.prevent', lambda _, index=index: self.select(index))

    # Mark one card as selected, and the others as not selected
    def select(self, index):
        self.selected = index
        for card_index, card in enumerate(self.cards):
            if card_index == index:
                card.classes(add='border-gray-700', remove='border-transparent')
                card.props('aria-checked=true')
            else:
                card.classes(add='border-transparent', remove='border-gray-700')
                card.props('aria-checked=false')
            self.badges[card_index].set_visibility(card_index == index)

    def _select(self):
        ride = self.options[self.selected]['ride']
        self.dialog.close()
        self.on_select(ride)

    def _back(self):
        self.dialog.close()
        self.on_back()

    def open(self):
        self.dialog.open()
