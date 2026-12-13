import os
from dotenv import load_dotenv
from nicegui import app, ui
from styles import global_style
from pages import login, plan_trip, help, my_trip

app.add_static_files('/static', 'static')

@ui.page('/login')
def login_page():
    login.LoginPage()

@ui.page('/help')
def help_page():
    help.HelpPage()

@ui.page('/plan-trip')
def plan_trip_page():
    plan_trip.PlanTripPage()

@ui.page('/my-trip')
def my_trip_page():
    my_trip.MyTripPage()

@ui.page('/')
def home_page():
    username = app.storage.user.get('username')

    if not username:
        ui.navigate.to('/login')
        return

    else: 
        ui.navigate.to('/plan-trip')

if __name__ in ["__main__", "__mp_main__"]:
    load_dotenv()
    ui.run(title='SoloTranspo', storage_secret=os.getenv('STO_SECRET'))
    ui.add_css(global_style, shared=True)