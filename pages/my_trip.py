from nicegui import app, ui
from components.header import create_header
from components.route_preview import route_preview
from data import mock_data
import trip_state as ts

STATUS_TEXT = {
    'scheduled': 'Reserved - shuttle on the way',
    'delayed': 'Delayed - your input is needed',
    'waiting': 'Delayed - waiting for the same shuttle',
    'arrived': 'Arrived - boarding ready',
    'boarded': 'Boarding confirmed',
}

STAGES = ['Pickup', 'Boarding', 'En route', 'Complete']


class MyTripPage:
    def __init__(self) -> None:
        create_header(self.__class__.__name__)
        self.container = ui.column().classes('w-full max-w-4xl mx-auto gap-4')
        # Dialogs live outside the container so re-rendering never deletes an open dialog
        self.dialog_host = ui.element('div')
        self.render()

    # ------------------------------------------------------------------ layout
    def render(self):
        self.container.clear()
        reservation = ts.get_reservation()
        with self.container:
            ui.label('My Trip').classes('text-2xl font-bold')
            if not reservation:
                self.render_no_trip()
            else:
                self.render_trip(reservation)

    def render_no_trip(self):
        notice = ts.get_notice()
        if notice and notice.get('kind') == 'cancelled':
            with ui.column().classes('status-box status-box-warning w-full').props('role=status'):
                ui.label('Status: Trip cancelled').classes('text-lg font-bold')
                ui.label(notice['text'])
                ui.label('You have no active reservation. No shuttle will wait for you.')
        elif notice and notice.get('kind') == 'completed':
            with ui.column().classes('status-box status-box-success w-full').props('role=status'):
                ui.label('Status: Trip demo finished').classes('text-lg font-bold')
                ui.label(notice['text'])
        else:
            with ui.column().classes('status-box w-full').props('role=status'):
                ui.label('No active trip').classes('text-lg font-bold')
                ui.label('You have not reserved a shuttle yet. Plan a trip to see your shuttle, '
                         'pickup stop, and boarding status here.')

        with ui.row().classes('gap-2'):
            ui.button('Plan a Trip', on_click=lambda: ui.navigate.to('/plan-trip'))
            ui.button('Get Help', on_click=lambda: ui.navigate.to('/help')).props('outline')

    def render_trip(self, r: dict):
        status = r['status']

        # Stage indicator (text, not color only)
        stage_index = 1 if status in ('arrived', 'boarded') else 0
        with ui.row().classes('w-full gap-2 items-center').props('aria-label="Trip stage"'):
            for i, stage in enumerate(STAGES):
                label = f'{i + 1}. {stage}'
                if i == stage_index:
                    label += ' (current)'
                elif i > 1:
                    label += ' (not in this demo)'
                ui.label(label).classes('px-3 py-1 rounded-full border-2 border-gray-700 ' +
                                        ('bg-sky-300 font-bold' if i == stage_index else 'bg-white'))

        # Status banner
        box = {'scheduled': '', 'delayed': 'status-box-warning', 'waiting': 'status-box-warning',
               'arrived': 'status-box-success', 'boarded': 'status-box-success'}[status]
        with ui.column().classes(f'status-box {box} w-full gap-1').props('role=status aria-live=polite'):
            ui.label(f'Status: {STATUS_TEXT[status]}').classes('text-lg font-bold')
            if status == 'scheduled':
                note = f'ETA to pickup: about {r["eta_minutes"]} minutes (simulated).'
                if r.get('switched_from'):
                    note = f'Switched from shuttle {r["switched_from"]}. ' + note
                ui.label(note)
            elif status == 'delayed':
                d = r['delay']
                ui.label(f'Reason: {d["reason"]}. {d["detail"]}')
                ui.label(f'Revised pickup: {ts.format_time(d["revised_pickup"])} '
                         f'(was {ts.format_time(r["pickup_time"])}). Revised ETA: about {d["revised_eta"]} minutes.')
            elif status == 'waiting':
                ui.label(f'You chose to keep waiting for shuttle {r["shuttle_id"]}. '
                         f'Updated pickup: {ts.format_time(r["pickup_time"])}. '
                         f'ETA: about {r["eta_minutes"]} minutes (simulated).')
            elif status == 'arrived':
                ui.label(f'Your shuttle has arrived at {r["pickup_stop"]} ({r["bay"]}). ETA: 0 minutes.')
            elif status == 'boarded':
                ui.label(f'You are on board shuttle {r["shuttle_id"]} to {r["destination"]}.')

        help_request = app.storage.user.get('help_request')
        if help_request:
            ui.label(f'Assistance: {help_request}').classes('status-box w-full')

        with ui.row().classes('w-full gap-4 flex-col md:flex-row items-stretch'):
            # Shuttle and reservation details
            with ui.card().classes('flex-1'):
                ui.label('Your Shuttle').classes('text-sm font-bold uppercase')
                ui.label(r['shuttle_id']).classes('text-4xl font-bold')
                ui.label(f'Route: {r["route"]}')
                ui.label(f'Confirmation: {r["confirmation"]}')
                ui.label(f'Date: {ts.format_date(r["date"])}')
                ui.label(f'Pickup stop: {r["pickup_stop"]} ({r["bay"]})')
                ui.label(f'Pickup time: {ts.format_time(r["pickup_time"])}')
                ui.label(f'Destination: {r["destination"]} (arrive about {ts.format_time(r["arrival_time"])})')
                ui.label(f'Wheelchair space: {ts.wheelchair_space_text(r)}')
                ui.label(f'Accessibility needs: {", ".join(r["needs"]) or "none"}')

            # Directions + route preview
            with ui.card().classes('flex-1'):
                ui.label('Accessible pickup directions (simulated)').classes('text-lg font-bold')
                ui.label(ts.pickup_directions(r))
                route_preview(r['pickup_stop'], r['destination'], r['shuttle_id'], r['bay'])

        # Actions for the current status
        if status in ('scheduled', 'waiting'):
            self.render_on_the_way_actions(r)
        elif status == 'delayed':
            self.render_delay_options(r)
        elif status == 'arrived':
            self.render_boarding_ready(r)
        elif status == 'boarded':
            self.render_boarded(r)

    # --------------------------------------------------------- on the way
    def render_on_the_way_actions(self, r: dict):
        with ui.card().classes('w-full'):
            ui.label('Shuttle Status').classes('text-lg font-bold')
            ui.label('Status updates are simulated. Press Refresh Shuttle Status to get the next update.')

            if r['status'] == 'scheduled':
                with ui.column().classes('demo-controls w-full gap-1'):
                    ui.label('Reviewer demo control (simulated)').classes('font-bold')
                    ui.radio(
                        mock_data.STATUS_SCENARIOS,
                        value=r.get('scenario', 'on_time'),
                        on_change=lambda e: ts.update_reservation(scenario=e.value),
                    ).props('aria-label="What the next status refresh shows"')
                    ui.label('Choose what the next refresh shows, then press Refresh Shuttle Status.') \
                        .classes('text-sm')

            with ui.row().classes('gap-2'):
                ui.button('Refresh Shuttle Status', icon='refresh', on_click=self.refresh_status)
                ui.button('Request Assistance', on_click=self.request_assistance).props('outline')
                ui.button('Cancel Trip', on_click=self.confirm_cancel).props('outline color=negative')

    def refresh_status(self):
        r = ts.get_reservation()
        if not r:
            self.render()
            return

        if r['status'] == 'waiting' or r.get('scenario', 'on_time') == 'on_time':
            ts.update_reservation(status='arrived', eta_minutes=0)
            ui.notify('Your shuttle has arrived', type='positive')
            self.render()
            return

        delay = mock_data.DELAY
        r = ts.update_reservation(status='delayed', delay={
            'reason': delay['reason'],
            'detail': delay['detail'],
            'minutes': delay['delay_minutes'],
            'revised_pickup': ts.add_minutes(r['pickup_time'], delay['delay_minutes']),
            'revised_eta': r['eta_minutes'] + delay['delay_minutes'],
        })
        self.render()
        self.open_status_dialog()

    # --------------------------------------------------------------- delay
    def delay_option_buttons(self, after=None):
        def run(action):
            if after:
                after()
            action()

        with ui.column().classes('w-full gap-2'):
            ui.button('Keep Waiting', on_click=lambda: run(self.keep_waiting)).classes('w-full')
            ui.button('Switch to Another Shuttle', on_click=lambda: run(self.switch_shuttle)).classes('w-full')
            ui.button('Request Assistance', on_click=lambda: run(self.request_assistance)).classes('w-full')
            ui.button('Cancel Trip', on_click=lambda: run(self.confirm_cancel)) \
                .props('outline color=negative').classes('w-full')

    def render_delay_options(self, r: dict):
        with ui.card().classes('w-full'):
            ui.label('What would you like to do?').classes('text-lg font-bold')
            self.delay_option_buttons()

    def open_status_dialog(self):
        """Status Update dialog. It has no close button: the passenger picks an option."""
        r = ts.get_reservation()
        if not r or r['status'] != 'delayed':
            return
        d = r['delay']
        with self.dialog_host, ui.dialog().props('persistent') as dialog, ui.card().classes('w-full max-w-lg'):
            ui.label('Status Update: Shuttle Delayed').classes('text-xl font-bold')
            ui.label(f'Shuttle {r["shuttle_id"]} is delayed about {d["minutes"]} minutes.')
            ui.label(f'Reason: {d["reason"]}. {d["detail"]}')
            ui.label(f'Revised pickup: {ts.format_time(d["revised_pickup"])}. '
                     f'Revised ETA: about {d["revised_eta"]} minutes.')
            self.delay_option_buttons(after=dialog.close)
        dialog.open()

    def keep_waiting(self):
        r = ts.get_reservation()
        d = r['delay']
        ts.update_reservation(status='waiting', pickup_time=d['revised_pickup'],
                              arrival_time=ts.add_minutes(d['revised_pickup'], r['ride_minutes']),
                              eta_minutes=d['revised_eta'])
        ui.notify('Keeping your shuttle. Pickup time updated.')
        self.render()

    def switch_shuttle(self):
        r = ts.get_reservation()
        no_replacement = r.get('scenario') == 'delay_no_replacement'
        rep = mock_data.REPLACEMENT_SHUTTLE

        with self.dialog_host, ui.dialog() as dialog, ui.card().classes('w-full max-w-lg'):
            def back():
                dialog.close()
                self.open_status_dialog()

            if no_replacement:
                ui.label('No Replacement Available').classes('text-xl font-bold')
                with ui.column().classes('status-box status-box-error w-full'):
                    ui.label('Status: No accessible replacement shuttle is available right now.') \
                        .classes('font-bold')
                    ui.label(f'Your reservation on shuttle {r["shuttle_id"]} is unchanged.')
                ui.label('You can request assistance, cancel the trip, or go back and keep waiting.')
                with ui.row().classes('w-full gap-2'):
                    ui.button('Request Assistance',
                              on_click=lambda: (dialog.close(), self.request_assistance()))
                    ui.button('Cancel Trip', on_click=lambda: (dialog.close(), self.confirm_cancel())) \
                        .props('outline color=negative')
                    ui.button('Go Back', on_click=back).props('outline')
            else:
                pickup = ts.add_minutes(r['original_pickup_time'], rep['pickup_after_original_minutes'])
                ui.label('Accessible Replacement Shuttle').classes('text-xl font-bold')
                ui.label(f'Shuttle {rep["shuttle_id"]} - {rep["route"]}').classes('font-semibold')
                ui.label(f'Pickup: {r["pickup_stop"]} ({rep["bay"]}) at {ts.format_time(pickup)}')
                ui.label(f'ETA: about {rep["eta_minutes"]} minutes (simulated)')
                ui.label(f'Wheelchair space: Available ({rep["wheelchair_spaces_open"]} open)')
                ui.label(f'Your current shuttle {r["shuttle_id"]} stays reserved unless you confirm.')
                with ui.row().classes('w-full justify-end gap-2'):
                    ui.button('Go Back', on_click=back).props('outline')
                    ui.button('Confirm Switch', on_click=lambda: self.confirm_switch(pickup, dialog))
        dialog.open()

    def confirm_switch(self, pickup: str, dialog):
        r = ts.get_reservation()
        rep = mock_data.REPLACEMENT_SHUTTLE
        ts.update_reservation(
            switched_from=r['shuttle_id'],
            shuttle_id=rep['shuttle_id'],
            route=rep['route'],
            bay=rep['bay'],
            pickup_time=pickup,
            arrival_time=ts.add_minutes(pickup, r['ride_minutes']),
            eta_minutes=rep['eta_minutes'],
            status='scheduled',
            scenario='on_time',  # the replacement arrives on time on the next refresh
            delay=None,
        )
        dialog.close()
        ui.notify(f'Switched to shuttle {rep["shuttle_id"]}', type='positive')
        self.render()

    def request_assistance(self):
        ui.navigate.to('/help')

    # -------------------------------------------------------------- cancel
    def confirm_cancel(self):
        r = ts.get_reservation()
        if not r:
            self.render()
            return

        with self.dialog_host, ui.dialog() as dialog, ui.card().classes('w-full max-w-lg'):
            def keep():
                dialog.close()
                self.open_status_dialog()  # back to the delay options if still delayed

            ui.label('Cancel this trip?').classes('text-xl font-bold')
            ui.label(f'Shuttle {r["shuttle_id"]} from {r["pickup_stop"]} to {r["destination"]}, '
                     f'pickup {ts.format_time(r["pickup_time"])} on {ts.format_date(r["date"])}.')
            ui.label('Your wheelchair space will be released. This cannot be undone.')
            with ui.row().classes('w-full justify-end gap-2'):
                ui.button('Keep My Trip', on_click=keep).props('outline')
                ui.button('Yes, Cancel Trip', on_click=lambda: self.do_cancel(dialog)) \
                    .props('color=negative')
        dialog.open()

    def do_cancel(self, dialog):
        r = ts.get_reservation()
        dialog.close()
        if r:
            ts.end_trip('cancelled', f'Your trip on shuttle {r["shuttle_id"]} from {r["pickup_stop"]} to '
                                     f'{r["destination"]} ({r["confirmation"]}) was cancelled.')
        app.storage.user['help_request'] = None
        ui.notify('Trip cancelled')
        self.render()

    # ------------------------------------------------------------ boarding
    def render_boarding_ready(self, r: dict):
        b = mock_data.BOARDING
        with ui.card().classes('w-full'):
            ui.label('Boarding Ready').classes('text-lg font-bold')
            ui.label(f'Check the shuttle number: board only shuttle {r["shuttle_id"]}.')
            ui.label(f'Ramp: {b["ramp"]}')
            ui.label(f'Wheelchair space: {b["wheelchair_space"]}' if 'Wheelchair' in r['needs']
                     else 'Wheelchair space: Available if needed')
            ui.label(f'Securement: {b["securement"]}')
            ui.label(f'The shuttle will wait up to {ts.boarding_hold_minutes(r)} minutes for you to board.')
            with ui.row().classes('gap-2'):
                ui.button("I'm On Board - Confirm Boarding", on_click=self.confirm_boarding)
                ui.button('Request Assistance', on_click=self.request_assistance).props('outline')

    def confirm_boarding(self):
        ts.update_reservation(status='boarded')
        ui.notify('Boarding confirmed', type='positive')
        self.render()

    def render_boarded(self, r: dict):
        with ui.card().classes('w-full'):
            ui.label('Boarding Confirmed').classes('text-lg font-bold')
            ui.label(f'Your wheelchair space is secured on shuttle {r["shuttle_id"]}. '
                     f'Estimated arrival at {r["destination"]}: {ts.format_time(r["arrival_time"])}.')
            ui.label('In-ride tracking, drop-off, and trip feedback are outside this demo.').classes('text-sm')
            ui.button('Finish Demo and Plan Another Trip', on_click=self.finish_trip)

    def finish_trip(self):
        r = ts.get_reservation()
        if r:
            ts.end_trip('completed', f'You boarded shuttle {r["shuttle_id"]} to {r["destination"]}.')
        app.storage.user['help_request'] = None
        ui.navigate.to('/plan-trip')
