from nicegui import ui
from models.reservation import Reservation


class RideReservedDialog:
    def __init__(self, reservation: Reservation):
        self.reservation = reservation
        self._build_content()

    def _build_content(self):
        res = self.reservation

        with ui.dialog().props('persistent') as self.dialog:
            with ui.card().classes('w-full max-w-xl rounded-xl bg-white p-6 gap-4'):
                with ui.row().classes('items-center gap-2'):
                    ui.icon('check', size='sm')
                    ui.label('Ride Reserved').classes('text-2xl font-bold')

                ui.label(
                    'The ride has been reserved with the '
                    f'following accommodations: {res.accommodations}.'
                ).classes('text-sm text-gray-700')

                with ui.card().classes(
                    'w-full !bg-gray-300 border-2 '
                    'border-gray-700 rounded-lg gap-1 p-4'
                ):
                    self._detail_row('Shuttle', res.shuttle)
                    self._detail_row('Pickup Time', res.pickup_time)
                    self._detail_row('Arrival Time', res.arrival_time)
                    self._detail_row('Pickup Stop', res.pickup_stop)
                    self._detail_row('Boarding', res.boarding)

                with ui.row().classes('w-full justify-center'):
                    ui.button('View My Trip', on_click=self._view_trip) \
                        .props('no-caps unelevated') \
                        .classes('!bg-gray-800 text-white px-6 rounded-lg')

    def _detail_row(self, label, value):
        with ui.row().classes('w-full justify-between items-center gap-2'):
            ui.label(label).classes('font-bold text-sm')
            ui.label(value).classes('text-sm text-gray-700')

    def _view_trip(self):
        self.dialog.close()
        ui.navigate.to('/my-trip')

    def open(self):
        self.dialog.open()