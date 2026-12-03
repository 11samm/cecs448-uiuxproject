import os
from dotenv import load_dotenv
from nicegui import app, ui
from pages.login import LoginPage

@ui.page('/login')
def login_page():
    LoginPage()

@ui.page('/')
def home_page():
    username = app.storage.user.get('username')

    if not username:
        ui.navigate.to('/login')
        return

    ui.label(f'User: {username}')
    ui.button('Log Out', on_click=log_out)


def log_out():
    app.storage.user.clear()
    ui.navigate.to('/login')

if __name__ in ["__main__", "__mp_main__"]:
    load_dotenv()
    ui.run(title='SoloTranspo', storage_secret=os.getenv('STO_SECRET'))