from nicegui import app, ui

NAV_ITEMS = [
    ('PlanTripPage', 'Plan Trip', '/plan-trip'),
    ('MyTripPage', 'My Trip', '/my-trip'),
    ('HelpPage', 'Help', '/help'),
]


def logout():
    app.storage.user.clear()
    ui.navigate.to('/login')


def create_header(page_name: str):
    username = app.storage.user.get('username')

    with ui.header(elevated=True).classes('flex justify-around items-center px-16 py-4 text-gray-900 bg-violet-300'):
        # App "logo"
        with ui.row().classes('flex-1 justify-start'):
            ui.icon("departure_board", size="xl")

        # App name and navigation/process hierarchy
        with ui.column().classes('shrink-0 items-center header-card !rounded-xl !bg-slate-500 shadow-xl/50'):
            ui.label('SoloTranspo').classes('text-2xl font-bold')

            # Main navigation (same links on every page; current page is marked)
            with ui.element('nav').props('aria-label="Main navigation"'):
                with ui.row().classes('items-center justify-center gap-4 w-full'):
                    for name, label, path in NAV_ITEMS:
                        link = ui.link(label, path).classes('nav-link')
                        if name == page_name:
                            link.props('aria-current=page')

        # User info / Log Out
        with ui.row().classes('flex-1 justify-end items-center gap-2'):
            if username:
                with ui.card().classes("!bg-slate-500"):
                    with ui.row().classes("items-center font-bold"):
                        ui.icon("account_circle", size="md")
                        ui.label(username)
                ui.button('Log Out', on_click=logout).classes("px-4 rounded-full")
            else:
                ui.label("Not signed in")
                ui.button('Sign In', on_click=lambda: ui.navigate.to('/login')).classes("px-4 rounded-full")
