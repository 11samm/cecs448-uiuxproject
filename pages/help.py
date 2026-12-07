import asyncio

from nicegui import app, ui
from styles import help_page_style
from components.header import create_header
from data import mock_data
import trip_state as ts


class HelpPage:
    def __init__(self) -> None:
        create_header(self.__class__.__name__)
        self.request_count = 0
        self.__create_content()

    def __create_content(self):
        ui.add_css(help_page_style)
        reservation = ts.get_reservation()

        with ui.column().classes('w-full max-w-3xl mx-auto gap-4'):
            ui.label('Request Assistance').classes('text-2xl font-bold')
            ui.label('Simulated: this demo does not send real messages or contact anyone.') \
                .classes('status-box w-full')

            if reservation:
                ui.label(
                    f'About your trip: shuttle {reservation["shuttle_id"]} from {reservation["pickup_stop"]} '
                    f'({reservation["bay"]}) to {reservation["destination"]}, '
                    f'pickup {ts.format_time(reservation["pickup_time"])}.'
                )
            else:
                ui.label('You do not have an active trip. You can still request help below.')

            with ui.card().classes('w-full gap-3'):
                default_issue = None
                if reservation and reservation['status'] in ('delayed', 'waiting'):
                    default_issue = mock_data.HELP_ISSUES[0]

                self.issue = ui.select(mock_data.HELP_ISSUES, label='Issue', value=default_issue) \
                    .props('outlined').classes('w-full')
                self.support = ui.select(mock_data.HELP_SUPPORT_TYPES, label='Support needed') \
                    .props('outlined').classes('w-full')
                self.details = ui.textarea(label='Details (optional)',
                                           placeholder='For example: I am waiting at Bay A') \
                    .props('outlined').classes('w-full')

                with ui.column().classes('demo-controls w-full gap-1'):
                    ui.label('Reviewer demo control (simulated)').classes('font-bold')
                    self.scenario = ui.radio(mock_data.HELP_SCENARIOS, value='connects') \
                        .props('aria-label="Simulated support connection result"')

                self.error = ui.label('').classes('text-red-800 font-semibold').props('role=alert')
                self.submit = ui.button('Confirm Request', on_click=self.submit_request).classes('w-full')

            self.result = ui.column().classes('w-full gap-2').props('aria-live=polite')

            with ui.row().classes('gap-2'):
                if reservation:
                    ui.button('Back to My Trip', on_click=lambda: ui.navigate.to('/my-trip')).props('outline')
                ui.button('Plan a Trip', on_click=lambda: ui.navigate.to('/plan-trip')).props('outline')

    async def submit_request(self):
        missing = []
        for element, message in ((self.issue, 'Choose an issue.'), (self.support, 'Choose the support you need.')):
            if not element.value:
                element.props(f'error error-message="{message}"')
                missing.append(message)
            else:
                element.props(remove='error error-message')
        self.error.set_text(' '.join(missing))
        if missing:
            return

        self.request_count += 1
        reference = f'HLP-{2200 + self.request_count}'
        self.submit.disable()
        self.result.clear()
        with self.result:
            ui.label('Sending request (simulated)...').classes('status-box w-full')
        await asyncio.sleep(1)
        self.submit.enable()
        self.result.clear()

        with self.result:
            if self.scenario.value == 'connects':
                agent = mock_data.HELP_AGENT
                text = (f'Request {reference} received (simulated). {agent["name"]} is connected and will '
                        f'respond about "{self.issue.value}" with "{self.support.value}" within '
                        f'{agent["response_minutes"]} minutes.')
                with ui.column().classes('status-box status-box-success w-full'):
                    ui.label('Status: Agent connected (simulated)').classes('font-bold')
                    ui.label(text)
                app.storage.user['help_request'] = text
            else:
                fallback = mock_data.HELP_FALLBACK
                with ui.column().classes('status-box status-box-error w-full'):
                    ui.label('Status: Connection failed (simulated)').classes('font-bold')
                    ui.label(f'Request {reference} could not reach campus support. Nothing was sent.')
                with ui.card().classes('w-full'):
                    ui.label('Fallback option').classes('text-lg font-bold')
                    ui.label(f'{fallback["name"]}: phone {fallback["phone"]} (fictional number).')
                    self.van_result = ui.label('').props('role=status')
                    with ui.row().classes('gap-2'):
                        ui.button('Request Accessible Van (simulated)', on_click=self.request_van)
                        ui.button('Try Again', on_click=self.submit_request).props('outline')
                app.storage.user['help_request'] = (
                    f'Request {reference} failed to connect (simulated). Fallback: {fallback["name"]}.'
                )

    def request_van(self):
        fallback = mock_data.HELP_FALLBACK
        reservation = ts.get_reservation()
        where = f' at {reservation["pickup_stop"]}' if reservation else ''
        text = (f'Accessible van requested (simulated). {fallback["name"]} expects to arrive{where} '
                f'in about {fallback["van_eta_minutes"]} minutes.')
        self.van_result.set_text(text)
        app.storage.user['help_request'] = text
        ui.notify('Accessible van requested (simulated)')
