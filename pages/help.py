from nicegui import app, ui
from styles import help_page_style
from components.header import create_header
from components.assistance_request_dialogs import AssistanceRequestDialogs
import random

class HelpPage:
    def __init__(self) -> None:
        create_header(self.__class__.__name__)
        self.selected_issue = None
        self.dialogs = AssistanceRequestDialogs(self._select_issue)
        self.__create_content()

    # Update the selected issue
    def _select_issue(self, issue):
        self.selected_issue = issue
        self.issue_button.set_text(issue)

    # Submit the assistance request
    def _confirm_request(self):
        # Make sure an issue has been selected
        if self.selected_issue is None:
            ui.notify('Please select an issue', type='warning')
            return
        # Simulate agent availability
        agent_available = random.choice([True, False])
        # Agent is available
        if agent_available:
            self.dialogs.show_agent_connected(self.selected_issue,self.support_method.value)
        # Agent is unavailable
        else:
            self.dialogs.show_failed_connection(self.selected_issue,self.support_method.value)

    def __create_content(self):
        ui.add_css(help_page_style)

        # Main assistance card
        with ui.card().classes('w-[95%] self-center items-center rounded-lg p-8 gap-4 mt-4 bg-gray-300'):
            # Page title
            ui.label('Request Assistance').classes(
                'text-3xl font-bold'
            )

            # Page description
            ui.label(
                'Specify your problem and request virtual or physical support'
            ).classes('text-lg text-gray-600 text-center')

            # Issue selection
            self.issue_button = ui.button('Select Issue',on_click=self.dialogs.open_issue_dialog
            ).props('outline no-caps icon-right=expand_more align=between color=grey-7'
            ).classes('w-72 h-14 bg-white rounded-md text-black font-normal').style('color: #212121 !important;')

            # Support method selection
            self.support_method = ui.select(['Physical Support', 'Virtual Support'], value='Physical Support'
            ).props('outlined').classes('w-72 bg-white rounded-md border-1')

            # Space between selections and confirm button
            ui.space().classes('h-20')
            # Confirm assistance request
            ui.button('Confirm Request', on_click=self._confirm_request ).classes('w-full text-xl rounded-lg')
