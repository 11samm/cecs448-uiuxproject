from nicegui import app, ui
from styles import login_page_style

class LoginPage:
    def __init__(self) -> None:
        self.__create_content()

    def __log_in(self) -> None:
        username_value = self.username.value.strip()
        password_value = self.password.value

        if not username_value or not password_value:
            self.error.set_text('Enter a username and password (any values work in this demo).')
            return

        app.storage.user['username'] = username_value
        app.storage.user['is_guest'] = False
        ui.navigate.to('/')

    def __continue_as_guest(self) -> None:
        app.storage.user['username'] = 'Guest'
        app.storage.user['is_guest'] = True
        ui.navigate.to('/')

    def __create_content(self) -> None:
        ui.add_css(login_page_style)

        with ui.column().classes('login-page'):
            with ui.card(align_items="center").classes('header-card !rounded-xl !bg-slate-500 shadow-xl/50'):
                ui.label('SoloTranspo').classes('text-4xl')

            with ui.card(align_items="center").classes('login-card'):
                ui.label('Log In').classes('text-2xl font-bold')
                ui.label(
                    'Demo sign-in (simulated): no real accounts exist. Any username and password work, '
                    'for example username demo_rider and password demo123.'
                ).classes('text-center text-gray-700')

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

                self.error = ui.label('').classes('text-red-800 font-semibold').props('role=alert')
                self.password.on('keydown.enter', self.__log_in)

                ui.button('Log In', on_click=self.__log_in).classes('login-button text-3xl shadow-lg/30')
                ui.button('Create Account (not available in demo)').props('disable') \
                    .classes('create-button !bg-slate-500 shadow-lg/30')
                ui.label('Account creation is outside this demo. Use Continue as Guest or the demo sign-in.') \
                    .classes('text-center text-sm text-gray-700')

            with ui.card(align_items="center").classes('login-card'):
                ui.label('No account? Click here to enter as a guest!').classes('text-center text-gray-700')
                ui.button('Continue as Guest', on_click=self.__continue_as_guest).classes('guest-button shadow-lg/30')

