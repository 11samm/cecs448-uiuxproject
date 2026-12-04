from nicegui import app, ui
from styles import plan_trip_page_style
from components.header import create_header

class PlanTripPage:
    def __init__(self) -> None:
        create_header(self.__class__.__name__)
        self.create_content()

    def create_content(self):
        ui.add_css(plan_trip_page_style)

            