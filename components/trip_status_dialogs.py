from nicegui import ui

# Dialogs shown on the My Trip page when something happens to the user's shuttle
class ShuttleArrivedDialog:
    def __init__(self, reservation, route, arrived_at, available_until, boarding, on_ok=None):
        self.reservation = reservation
        self.route = route
        self.arrived_at = arrived_at
        self.available_until = available_until
        self.boarding = boarding
        self.on_ok = on_ok # Optional callback, called after the dialog is closed

        self._build_content()

    def _build_content(self):
        res = self.reservation

        with ui.dialog().props('persistent') as self.dialog:
            with ui.card().classes('w-full max-w-xl rounded-xl bg-white p-6 gap-4'):
                with ui.row().classes('items-center gap-2'):
                    ui.icon('check', size='sm')
                    ui.label('Shuttle Has Arrived').classes('text-2xl font-bold')

                ui.label(
                    'Your shuttle is at the pickup stop and ready for boarding.'
                ).classes('text-sm text-gray-700')

                with ui.card().classes(
                    'w-full !bg-gray-300 rounded-lg gap-1 p-4'
                ).props('flat'):
                    self._detail_row('Shuttle', f"{res['shuttle']} · {self.route}")
                    self._detail_row('Pickup Stop', res['pickup_stop'])
                    self._detail_row('Arrived At', self.arrived_at)
                    self._detail_row('Available Until', self.available_until)
                    self._detail_row('Boarding', self.boarding)

                with ui.row().classes('w-full justify-end'):
                    ui.button('OK', on_click=self._ok) \
                        .props('no-caps unelevated') \
                        .classes('!bg-gray-800 text-white px-6 rounded-lg')

    def _detail_row(self, label, value):
        with ui.row().classes('w-full justify-between items-center gap-2'):
            ui.label(label).classes('font-bold text-sm')
            ui.label(value).classes('text-sm text-gray-700')

    def _ok(self):
        self.dialog.close()
        if self.on_ok:
            self.on_ok()

    def open(self):
        self.dialog.open()
