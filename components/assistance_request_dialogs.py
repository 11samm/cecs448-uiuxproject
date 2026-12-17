from nicegui import ui
class AssistanceRequestDialogs:
    def __init__(self, on_select_issue, on_select_support_method):
        self.on_select_issue = on_select_issue
        self.on_select_support_method = on_select_support_method
        self.selected_fallback = None
        self._build_issue_dialog()
        self._build_support_dialog()
        self._build_fallback_dialog()

    # Create the fallback selection dialog
    def _build_fallback_dialog(self):
        with ui.dialog().props('persistent') as self.fallback_dialog:
            with ui.card().classes('w-80 rounded-xl p-5'):
                ui.label('Fallbacks').classes('text-xl font-bold self-center')
                ui.label('Select fallback option').classes('text-sm text-gray-600')

                # Available fallback options
                self.fallback_options = ui.radio([
                    'Campus accessible van',
                    'Rideshare',
                    'Find nearest stops'
                ]).classes('w-full')

                # Dialog buttons
                with ui.row().classes('w-full justify-end'):
                    ui.button('Cancel',on_click=self.fallback_dialog.close).props('flat')
                    ui.button('Confirm',on_click=self._confirm_fallback)

    # Confirm the selected fallback
    def _confirm_fallback(self):
        if self.fallback_options.value is None:
            ui.notify('Please select a fallback', type='warning')
            return

        self.selected_fallback = self.fallback_options.value
        self.fallback_button.set_text(self.selected_fallback)
        self.fallback_dialog.close()

    # Open the fallback selection dialog
    def open_fallback_dialog(self):
        self.fallback_options.value = self.selected_fallback
        self.fallback_dialog.open()

    # Display a successful assistance request
    def show_agent_connected(self, issue, support):
        with ui.dialog().props('persistent') as dialog:
            with ui.card().classes('w-full max-w-lg rounded-xl p-5'):
                # Dialog title
                ui.label('Assistance Request - Connected to Agent').classes('text-xl font-bold')
                # Request details
                ui.label(f'Selected Issue: {issue} - Communication Method: {support}'
                ).classes('text-sm text-gray-500')

                # Agent status
                with ui.card().classes('w-full bg-gray-100'):
                    ui.label("(The functionality of agent communication is out of scope for this assignment)")

                    ui.label('Agent Connected').classes('font-bold')
                    ui.label('A staff member is on the way')
                    ui.label('ETA: 5 minutes')

                # Close button
                with ui.row().classes('w-full justify-end'):
                    ui.button('OK', on_click=dialog.close)
        dialog.open()

    # Display a failed assistance request
    def show_failed_connection(self, issue, support):
        self.selected_fallback = None
        with ui.dialog().props('persistent') as dialog:
            with ui.card().classes('w-full max-w-lg rounded-xl p-5'):
                # Dialog title
                ui.label('Assistance Request - Failed to Connect'
                ).classes('text-xl font-bold')
                # Request details
                ui.label(f'Selected Issue: {issue} - Communication Method: {support}'
                ).classes('text-sm text-gray-500')

                # Fallback options
                with ui.card().classes('w-full bg-gray-100'):
                    ui.label('Fallback Options').classes('font-bold')
                    ui.label('Alternative solutions to trip issues')

                    self.fallback_button = ui.button('Select Fallback',
                        icon='expand_more',on_click=self.open_fallback_dialog)

                ui.label("(The functionality of fallback options is out of scope for this assignment)")
                                    
                # Confirm button
                with ui.row().classes('w-full justify-end'):
                    ui.button('Close', on_click=lambda: dialog.close).props('outline')
                    ui.button('Confirm',on_click=lambda: self._submit_fallback(
                            dialog, issue, support
                        )
                    )

        dialog.open()

    # Create the issue selection dialog
    def _build_issue_dialog(self):
        with ui.dialog().props('persistent') as self.issue_dialog:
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
    
    # Create the support method selection dialog
    def _build_support_dialog(self):
        with ui.dialog().props('persistent') as self.support_dialog:
            with ui.card().classes('w-80 rounded-xl p-5'):
                ui.label('Support method').classes( 'text-xl font-bold self-center')
                ui.label('Select desired method of support').classes( 'text-sm text-gray-600')

                # Available issues
                self.support_options = ui.radio([
                    'Physical Support',
                    'Virtual Support']).classes('w-full')

                # Dialog buttons
                with ui.row().classes('w-full justify-end'):
                    ui.button('Cancel',on_click=self.support_dialog.close).props('flat')
                    ui.button('Confirm',on_click=self._confirm_support_method)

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

        # Confirm the selected issue
    def _confirm_support_method(self):
        if self.support_options.value is None:
            ui.notify('Please select a support method', type='warning')
            return
        self.on_select_support_method(self.support_options.value)
        self.support_dialog.close()

    # Open the issue selection dialog
    def open_support_dialog(self):
        self.support_dialog.open()

    # Display the selected fallback result
    def show_fallback_confirmation(self, issue, support, fallback):

        # Determine the status based on the selected fallback
        if fallback == 'Campus accessible van':
            status = 'Van in Transit'
            message = 'A campus accessible van is on the way'
            eta = 'ETA: 10 minutes'

        elif fallback == 'Rideshare':
            status = 'Rideshare Requested'
            message = 'A rideshare request has been submitted'
            eta = 'ETA: 15 minutes'

        else:
            status = 'Nearest Stops'
            message = 'Nearby shuttle stops are available'
            eta = 'Check the campus map'

        with ui.dialog().props('persistent') as dialog:
            with ui.card().classes('w-full max-w-lg rounded-xl p-5'):
                # Dialog title
                ui.label('Assistance Request - Fallback Option').classes('text-xl font-bold')
                # Request details
                ui.label(f'Selected Issue: {issue} - Communication Method: {support}').classes('text-sm text-gray-500')
                ui.label(f'Fallback: {fallback}').classes('text-sm text-gray-500')

                # Fallback status
                with ui.card().classes('w-full bg-gray-100'):
                    ui.label(status).classes('font-bold')
                    ui.label(message)
                    ui.label(eta)

                ui.label("(The functionality of fallback options is out of scope for this assignment)")


                # Close button
                with ui.row().classes('w-full justify-end'):
                    ui.button('OK', on_click=dialog.close)
        dialog.open()

    # Submit the selected fallback
    def _submit_fallback(self, dialog, issue, support):

        # Make sure a fallback has been selected
        if self.selected_fallback is None:
            ui.notify('Please select a fallback', type='warning')
            return
        # Close the failed connection dialog
        dialog.close()
        # Display the fallback confirmation
        self.show_fallback_confirmation(issue,support,self.selected_fallback)