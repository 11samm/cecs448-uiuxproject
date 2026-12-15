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

class TripMap:
    def __init__(self, start=None, destination=None, pickup=None, shuttle=None):
        self.map = ui.html(sanitize=False).classes('w-full max-w-[520px]')
        self.update(start, destination, pickup, shuttle)

    def update(self, start=None, destination=None, pickup=None, shuttle=None):
        svg = '<svg viewBox="0 0 1000 1069" style="width:100%;height:auto;border-radius:6px">'
        svg += '<image href="/static/maps/campus_map.svg" width="1000" height="1069"/>'

        a, b, c = STOPS.get(start), STOPS.get(pickup), STOPS.get(destination)
        if a and b and a != b:
            svg += self.line(a, b, dashed=True)
        if (b or a) and c:
            svg += self.line(b or a, c)

        if a:
            svg += self.marker(a, 'You', start, '#2563eb')
        if b and b != a:
            svg += self.marker(b, 'Pickup', pickup, '#16a34a')
        if c:
            svg += self.marker(c, 'Destination', destination, '#dc2626')
        if shuttle and (b or a):
            x, y = b or a
            svg += self.marker((x - 90, y + 90), shuttle, 'on the way', '#9333ea')

        self.map.set_content(svg + '</svg>')

    def line(self, p, q, dashed=False):
        dash = 'stroke-dasharray="12 10"' if dashed else ''
        return (f'<line x1="{p[0]}" y1="{p[1]}" x2="{q[0]}" y2="{q[1]}" '
                f'stroke="#111" stroke-width="8" stroke-linecap="round" {dash}/>')

    def marker(self, p, label, name, color):
        x, y = p
        return (f'<circle cx="{x}" cy="{y}" r="16" fill="{color}" stroke="white" stroke-width="5"/>'
                f'<text x="{x}" y="{y - 26}" text-anchor="middle" font-family="Arial" font-size="26" '
                f'font-weight="bold" fill="{color}" stroke="white" stroke-width="6" paint-order="stroke">'
                f'{label}: {name}</text>')
