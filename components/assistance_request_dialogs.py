from nicegui import ui
class AssistanceRequestDialogs:
    def __init__(self, on_select_issue):
        self.on_select_issue = on_select_issue
        self._build_issue_dialog()

    # Display a successful assistance request
    def show_agent_connected(self, issue, support):
        with ui.dialog() as dialog:
            with ui.card().classes('w-full max-w-lg rounded-xl p-5'):
                # Dialog title
                ui.label('Assistance Request - Connected to Agent').classes('text-xl font-bold')
                # Request details
                ui.label(f'Selected Issue: {issue} - Communication Method: {support}'
                ).classes('text-sm text-gray-500')

                # Agent status
                with ui.card().classes('w-full bg-gray-100'):
                    ui.label('Agent Connected').classes('font-bold')
                    ui.label('A staff member is on the way')
                    ui.label('ETA: 5 minutes')

                # Close button
                with ui.row().classes('w-full justify-end'):
                    ui.button('OK', on_click=dialog.close)
        dialog.open()

    # Create the issue selection dialog
    def _build_issue_dialog(self):
        with ui.dialog() as self.issue_dialog:
            with ui.card().classes('w-80 rounded-xl p-5'):
                ui.label('Issues').classes( 'text-xl font-bold self-center')
                ui.label('Select impacting issue').classes( 'text-sm text-gray-600')

                # Available issues
                self.issue_options = ui.radio([
                    'Lengthy delay',
                    'Shuttle unavailability',
                    'Other']).classes('w-full')

                # Dialog buttons
                with ui.row().classes('w-full justify-end'):
                    ui.button('Cancel',on_click=self.issue_dialog.close).props('flat')
                    ui.button('Confirm',on_click=self._confirm_issue)
    # Confirm the selected issue
    def _confirm_issue(self):
        if self.issue_options.value is None:
            ui.notify('Please select an issue', type='warning')
            return
        self.on_select_issue(self.issue_options.value)
        self.issue_dialog.close()

    # Open the issue selection dialog
    def open_issue_dialog(self):
        self.issue_dialog.open()