from nicegui import ui

class TripMap:
    def __init__(self, image='/static/maps/campus_map.svg'):
        self.image = image
        self.__create_content()

    def __create_content(self):
        ui.image(self.image).props('fit=contain').classes('w-full max-h-[520px] rounded')
