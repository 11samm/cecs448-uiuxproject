from nicegui import app, ui
from styles import login_page_style

class LoginPage:
    def __init__(self) -> None:
        self.create_content()

    def log_in(self) -> None:
        username_value = self.username.value.strip()
        password_value = self.password.value

        if not username_value or not password_value:
            ui.notify('Enter your username and password.', type='warning')
            return

        app.storage.user['username'] = username_value
        app.storage.user['is_guest'] = False
        ui.navigate.to('/')

    def continue_as_guest(self) -> None:
        app.storage.user['username'] = 'Guest'
        app.storage.user['is_guest'] = True
        ui.navigate.to('/')

    def create_account(self) -> None:
        ui.notify('Account created')

    def create_content(self) -> None:
        ui.add_css(login_page_style)

        with ui.column().classes('login-page'):
            with ui.card(align_items="center").classes('header-card !rounded-xl !bg-slate-500 shadow-xl/50'):
                ui.label('SoloTranspo').classes('text-4xl')

            with ui.card(align_items="center").classes('login-card'):
                ui.label('Log In').classes('text-2xl font-bold')

                self.username = ui.input(
                            label='Username',
                            placeholder='Type your username'
                        ).props('outlined')

                self.password = ui.input(
                            label='Password',
                            placeholder='Type your password',
                            password=True,
                            password_toggle_button=True
                        ).props('outlined')

                ui.button('Log In', on_click=self.log_in).classes('login-button text-3xl shadow-lg/30')
                ui.button('Create Account', on_click=self.create_account).classes('create-button !bg-slate-500 shadow-lg/30')

            with ui.card(align_items="center").classes('login-card'):
                ui.label('No account? Click here to enter as a guest!').classes('text-center text-gray-500')
                ui.button('Continue as Guest', on_click=self.continue_as_guest).classes('guest-button shadow-lg/30')

