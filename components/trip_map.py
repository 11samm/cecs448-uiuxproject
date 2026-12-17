import heapq
import math

from nicegui import ui

STOPS = {
    'Academic Services': (587, 855),
    'Brotman Hall': (522, 479),
    'Engineering 1': (752, 462),
    'Engineering 2': (777, 444),
    'Engineering 3': (755, 410),
    'Engineering 4': (774, 410),
    'Hillside Commons': (329, 433),
    'Hillside Dining Hall': (286, 443),
    'Hillside Village': (310, 491),
    'Kinesiology': (620, 250),
    'Liberal Arts 1': (554, 814),
    'Library': (553, 857),
    'Psychology': (580, 695),
    'The Outpost Grill': (790, 500),
    'Vivian Engineering Center': (783, 465),
}

ROADS = [
    [(312, 77), (468, 78), (925, 75), (925, 401), (924, 555), (811, 555), (741, 554), (724, 608), (730, 640), (731, 700), (730, 955), (702, 955), (550, 958), (541, 953), (533, 935), (519, 929)],
    [(519, 929), (519, 870), (520, 829), (526, 801), (528, 770), (525, 750), (519, 726), (520, 627), (527, 576), (528, 535), (510, 522), (413, 521), (353, 521), (207, 521)],
    [(312, 77), (310, 229), (318, 267), (309, 309), (266, 384), (228, 449), (208, 488), (207, 521)],
    [(468, 78), (465, 189), (464, 284), (443, 322), (411, 377), (353, 521)],
    [(413, 521), (475, 477), (492, 452), (507, 439)],
    [(811, 555), (810, 388), (729, 386), (728, 410), (723, 414), (633, 413)],
]

GRAPH : dict[tuple[float, float], list[tuple[float, float]]]= {}
for road in ROADS:
    points = [road[0]]
    for p, q in zip(road, road[1:]):
        n = max(1, int(math.dist(p, q) // 25))
        points += [(p[0] + (q[0] - p[0]) * i / n, p[1] + (q[1] - p[1]) * i / n) for i in range(1, n + 1)]
    for p, q in zip(points, points[1:]):
        GRAPH.setdefault(p, []).append(q)
        GRAPH.setdefault(q, []).append(p)

ON_ROAD = {name: min(GRAPH, key=lambda q: math.dist(p, q)) for name, p in STOPS.items()}

BLUE = '#2f80ed'
RED = '#e53935'


class TripMap:
    def __init__(self, start=None, destination=None, pickup=None, shuttle=None):
        with ui.card().classes('w-full lg:flex-1 bg-gray-600 items-center gap-0'):
            ui.label('Map').classes('text-lg text-white font-bold').props('id=map-label')
            ui.label('(Map interaction is out of scope for this project)').classes('text-xs text-white')
            ui.label('(Shuttle tracking is out of scope for this project)').classes('text-xs text-white')


            with ui.row().classes('w-full justify-center items-center'):
                with ui.element('div').classes('w-full max-w-[520px] relative'):
                    self.map = ui.html(sanitize=False).classes('flex-1 min-w-[250px] max-w-[520px]')
                    ui.html(f'<svg viewBox="0 0 290 175">{self.legend()}</svg>', sanitize=False).classes('w-[160px] absolute bottom-0 left-0')
        self.update(start, destination, pickup, shuttle)

    def update(self, start=None, destination=None, pickup=None, shuttle=None):
        svg = '<svg aria-labelledby="map-label" viewBox="0 0 1000 1069" style="width:100%;height:auto;border-radius:6px">'
        svg += '<image alt="Legend indicating map features" aria-label="Legend" href="/static/maps/campus_map.svg" width="1000" height="1069"/>'

        a, b, c = ON_ROAD.get(start) if start else None, \
                  ON_ROAD.get(pickup) if pickup else None, \
                  ON_ROAD.get(destination) if destination else None
        if a and b and a != b:
            svg += self.line(self.route(a, b), dashed=True)
        x = b or a
        if x and c:
            svg += self.line(self.route(x, c))

        for p in set(ON_ROAD.values()):
            svg += self.stop(*p)
        if c:
            svg += self.pin(*c, RED)
        if a:
            svg += self.pin(*a, BLUE)
        if shuttle and x:
            p = x
            for _ in range(3):
                p = GRAPH[p][0]
            svg += self.shuttle(*p)

        self.map.set_content(svg + '</svg>')

    def route(self, source : tuple[float, float], target : tuple[float, float]):
        previous, queue = {}, [(0, source, None)]
        while queue:
            d, p, before = heapq.heappop(queue)
            if p in previous:
                continue
            previous[p] = before
            if p == target:
                break
            for q in GRAPH[p]:
                if q not in previous:
                    heapq.heappush(queue, (d + math.dist(p, q), q, p))
        path = []
        while p:
            path.append(p)
            p = previous[p]
        return path

    def line(self, points, dashed=False):
        dash = 'stroke-dasharray="14 12"' if dashed else ''
        path = ' '.join(f'{x:.0f},{y:.0f}' for x, y in points)
        return (f'<polyline points="{path}" fill="none" stroke="{BLUE}" stroke-width="10" '
                f'stroke-linecap="round" stroke-linejoin="round" {dash}/>')

    def pin(self, x, y, color, s=1.0):
        return (f'<g transform="translate({x},{y}) scale({s})">'
                f'<path d="M0 0 C-8 -14 -20 -26 -20 -40 A20 20 0 1 1 20 -40 C20 -26 8 -14 0 0Z" '
                f'fill="{color}" stroke="white" stroke-width="4"/>'
                f'<circle cy="-40" r="8" fill="white"/></g>')

    def stop(self, x, y):
        return (f'<g transform="translate({x},{y})">'
                f'<circle r="13" fill="white" stroke="{BLUE}" stroke-width="3"/>'
                f'<rect x="-7" y="-7" width="14" height="12" rx="3" fill="{BLUE}"/>'
                f'<rect x="-5" y="-5" width="10" height="4" fill="white"/>'
                f'<circle cx="-4" cy="7" r="2" fill="{BLUE}"/><circle cx="4" cy="7" r="2" fill="{BLUE}"/></g>')

    def shuttle(self, x, y, s=1.0):
        return (f'<g transform="translate({x},{y}) scale({s})">'
                f'<rect x="-36" y="-20" width="72" height="36" rx="8" fill="white" stroke="#1e3a8a" stroke-width="3"/>'
                f'<rect x="-30" y="-14" width="44" height="12" rx="2" fill="#60a5fa"/>'
                f'<rect x="18" y="-14" width="12" height="20" rx="2" fill="#60a5fa"/>'
                f'<rect x="-36" y="4" width="72" height="5" fill="{BLUE}"/>'
                f'<circle cx="-20" cy="17" r="7" fill="#333"/><circle cx="20" cy="17" r="7" fill="#333"/></g>')

    def legend(self):
        rows = [
            (self.pin(30, 52, BLUE, 0.6), 'Your location'),
            (self.pin(30, 92, RED, 0.6), 'Destination'),
            (self.stop(30, 108), 'Shuttle stop'),
            (self.shuttle(30, 146, 0.5), 'Shuttle'),
        ]
        svg = '<rect width="290" height="175" rx="10" fill="white" stroke="#ccc" stroke-width="2"/>'
        for i, (icon, text) in enumerate(rows):
            svg += icon + (f'<text x="70" y="{36 + i * 40}" font-family="Arial" '
                           f'font-size="24" fill="#111">{text}</text>')
        return svg
