from nicegui import app, ui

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

            # Main navigation
            with ui.row().classes('items-center justify-center gap-4 w-full'):
                if page_name == "PlanTripPage":
                    with ui.card().classes("px-4 rounded-full bg-sky-300 items-center"): ui.label('Plan Trip')
                    with ui.card().classes("px-4 rounded-full bg-gray-500 items-center"): ui.label('My Trip')
                elif page_name == "MyTripPage":
                    with ui.card().classes("px-4 rounded-full bg-gray-500 items-center"): ui.label('Plan Trip')
                    with ui.card().classes("px-4 rounded-full bg-sky-300 items-center"): ui.label('My Trip')
                elif page_name == "HelpPage":
                    with ui.card().classes("px-4 rounded-full bg-sky-300 items-center w-full"): ui.label('Help')
                else:
                    ui.label(f'Header passed unexpected value: {page_name}')


        # Help/Logout
        with ui.row().classes('flex-1 justify-end items-center gap-2'):
            # Help or Return Home button
            if page_name == "PlanTripPage":
                ui.button('Help', on_click=lambda: ui.navigate.to('/help')).classes("px-4 rounded-full")
            else:
                ui.button('Return', on_click=lambda: ui.navigate.back()).classes("px-4 rounded-full")

            if username:
                # User icon/name and Log Out button
                with ui.card().classes("!bg-slate-500"):
                    with ui.row().classes("items-center font-bold"):
                        ui.icon("account_circle", size="md")
                        ui.label(username)
                ui.button('Log Out', on_click=logout).classes("px-4 rounded-full")
            else:
                ui.label("Not logged in")