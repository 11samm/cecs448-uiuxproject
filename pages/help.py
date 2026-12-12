from nicegui import app, ui
from styles import help_page_style
from components.header import create_header

class HelpPage:
    def __init__(self) -> None:
        create_header(self.__class__.__name__)
        self.__create_content()

    def __create_content(self):
        ui.add_css(help_page_style)

        # Main assistance card
        with ui.card().classes(
            'w-full items-center rounded-xl p-8 gap-4'
        ):
            # Page title
            ui.label('Request Assistance').classes(
                'text-3xl font-bold'
            )

            # Page description
            ui.label(
                'Specify your problem and request virtual or physical support'
            ).classes('text-lg text-gray-600 text-center')

            # Issue selection
            self.issue_button = ui.button(
                'Select Issue', icon='expand_more'
            ).classes('w-72')

            # Support method selection
            self.support_method = ui.select(
                ['Physical Support', 'Virtual Support'],
                value='Physical Support'
            ).props('outlined').classes('w-72')

            # Space between selections and confirm button
            ui.space().classes('h-20')

            # Confirm assistance request
            ui.button('Confirm Request').classes(
                'w-full text-xl rounded-lg'
            )
