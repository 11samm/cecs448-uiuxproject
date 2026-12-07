import math

from nicegui import ui

from data import mock_data


def _fit_view(points: list[tuple[float, float]], width: int = 300, height: int = 220,
              max_zoom: int = 17) -> tuple[tuple[float, float], int]:
    """Center and zoom that keep all points inside a width x height pixel box.

    Computed here instead of with Leaflet's fitBounds so the map opens already framed.
    The box is smaller than the map to leave room for markers and labels.
    """
    def to_px(lat, lng, zoom):  # Web Mercator pixel coordinates
        scale = 256 * 2 ** zoom
        x = (lng + 180) / 360 * scale
        y = (1 - math.log(math.tan(math.radians(lat)) + 1 / math.cos(math.radians(lat))) / math.pi) / 2 * scale
        return x, y

    lats = [p[0] for p in points]
    lngs = [p[1] for p in points]
    center = ((min(lats) + max(lats)) / 2, (min(lngs) + max(lngs)) / 2)
    for zoom in range(max_zoom, 10, -1):
        xs, ys = zip(*(to_px(lat, lng, zoom) for lat, lng in points))
        if max(xs) - min(xs) <= width and max(ys) - min(ys) <= height:
            return center, zoom
    return center, 11


def route_preview(pickup: str | None, destination: str | None, shuttle: str | None = None,
                  bay: str | None = None) -> None:
    """CSULB campus map (OpenStreetMap) with the pickup and drop-off stops.

    The map and stop locations are real campus geography; the straight line
    between stops is a simulated route, not real shuttle routing. A text
    summary is always shown next to the map so the map is never required.
    """
    stops = mock_data.STOPS
    has_route = bool(pickup and destination and pickup != destination)

    with ui.column().classes('route-preview w-full gap-2').props('role=group aria-label="Campus route preview"'):
        ui.label('CSULB route preview').classes('text-lg font-bold')

        # Text alternative (always visible)
        if not pickup or not destination:
            ui.label(
                'Choose a pickup location and a destination. Both stops will be marked on the '
                'campus map with a line for the shuttle route.'
            ).classes('route-empty')
        elif not has_route:
            ui.label('Pickup and destination are the same stop. Choose a different destination '
                     'to see a route.').classes('route-empty')
        else:
            pickup_text = f'{pickup} ({bay})' if bay else pickup
            ui.label(f'Pickup: {pickup_text}. Drop-off: {destination}.'
                     + (f' Shuttle {shuttle}.' if shuttle else '')).classes('font-semibold')
        ui.label('Map: OpenStreetMap. The dashed line is a simulated route, not the real shuttle path.') \
            .classes('text-sm text-gray-700')

        # Frame the route, or every campus stop before a route is chosen
        shown = [pickup, destination] if has_route else list(stops)
        center, zoom = _fit_view([(stops[n]['lat'], stops[n]['lng']) for n in shown])
        m = ui.leaflet(center=center, zoom=zoom) \
            .classes('w-full h-80 rounded') \
            .props('aria-label="Map of CSULB showing shuttle stops"')

        tooltips = []  # (layer id, text, permanent)
        with m:
            # Every campus stop as a small circle, so passengers can see the stop network
            for name, info in stops.items():
                if name in (pickup, destination):
                    continue
                layer = m.generic_layer(name='circleMarker', args=[
                    [info['lat'], info['lng']],
                    {'radius': 6, 'color': '#374151', 'weight': 2, 'fillColor': '#ffffff', 'fillOpacity': 1},
                ])
                tooltips.append((layer.id, name, False))

            for role, name in (('Pickup', pickup), ('Drop-off', destination)):
                if name in stops and (role == 'Pickup' or has_route):
                    info = stops[name]
                    label = f'{role}: {name}'
                    marker = m.marker(latlng=(info['lat'], info['lng']), options={'title': label, 'alt': label})
                    tooltips.append((marker.id, label, True))

            if has_route:
                a, b = stops[pickup], stops[destination]
                m.generic_layer(name='polyline', args=[
                    [[a['lat'], a['lng']], [b['lat'], b['lng']]],
                    {'color': '#1d4ed8', 'weight': 5, 'dashArray': '10 8'},
                ])

        def on_map_ready():
            for layer_id, text, permanent in tooltips:
                m.run_layer_method(layer_id, 'bindTooltip', text, {'permanent': permanent, 'direction': 'top'})

        m.on('init', on_map_ready)
