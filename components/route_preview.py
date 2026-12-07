from nicegui import ui


def route_preview(pickup: str | None, destination: str | None, shuttle: str | None = None,
                  bay: str | None = None) -> None:
    """Simple 'Simulated route preview': two labeled stops joined by a line.

    Not a map. It only reflects the selected/reserved stops, not real geography.
    """
    with ui.column().classes('route-preview w-full gap-2').props('role=group aria-label="Simulated route preview"'):
        ui.label('Simulated route preview').classes('text-lg font-bold')
        ui.label('Not a live map. Stops and line are illustrative only.').classes('text-sm text-gray-700')

        if not pickup or not destination:
            ui.label(
                'Choose a pickup location and a destination. Your two stops will appear here, '
                'connected by the shuttle route.'
            ).classes('route-empty')
            return

        if pickup == destination:
            ui.label('Pickup and destination are the same stop. Choose a different destination '
                     'to see a route.').classes('route-empty')
            return

        with ui.row().classes('route-diagram w-full items-center flex-nowrap'):
            with ui.column().classes('route-stop items-center gap-1'):
                ui.element('div').classes('route-dot route-dot-start')
                ui.label('Pickup').classes('text-xs font-bold uppercase')
                ui.label(pickup).classes('font-semibold text-center')
                if bay:
                    ui.label(bay).classes('text-sm')

            with ui.column().classes('flex-1 items-center gap-1'):
                ui.element('div').classes('route-line w-full')
                ui.label(f'Shuttle {shuttle}' if shuttle else 'Shuttle route').classes('text-sm text-center')

            with ui.column().classes('route-stop items-center gap-1'):
                ui.element('div').classes('route-dot route-dot-end')
                ui.label('Drop-off').classes('text-xs font-bold uppercase')
                ui.label(destination).classes('font-semibold text-center')

        ui.label(f'Route summary: {pickup} to {destination}'
                 + (f' on shuttle {shuttle}.' if shuttle else '.')).classes('sr-only')
