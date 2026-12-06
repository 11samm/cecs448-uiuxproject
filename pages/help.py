from nicegui import app, ui
from styles import help_page_style
from components.header import create_header

class HelpPage:
    def __init__(self) -> None:
        create_header(self.__class__.__name__)
        self.__create_content()

    def __create_content(self):
        ui.add_css(help_page_style)
