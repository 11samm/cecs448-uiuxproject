from nicegui import ui

def log_in() -> None:
    username_value = username.value.strip()
    password_value = password.value

    if not username_value or not password_value:
        ui.notify('Enter your username and password.', type='warning')
        return

    ui.notify(f'Login submitted for {username_value}.')

def create_account() -> None:
    ui.notify('Account created')

with ui.column():
    ui.label('SoloTranspo (Title)').classes('text-4xl')

    with ui.column(align_items="center"):
        ui.label('Log In').classes('text-2xl font-bold')

        username = ui.input(
                    label='Username',
                    placeholder='Type your username',
                    autocomplete=["username"],
                ).props('outlined')

        password = ui.input(
                    label='Password',
                    placeholder='Type your password',
                    password=True,
                    password_toggle_button=True,
                    autocomplete=["current-password"],
                ).props('outlined')

        ui.button('Log In', on_click=log_in)
        ui.button('Create Account', on_click=create_account)

ui.run(title="CECS448")