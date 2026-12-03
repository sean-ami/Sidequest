"""Mirrors on the Moon: vertical looping stack (evenly spaced, not to scale)."""
from engine import BigText, Card, Counter, Film, PenMark, Route
GOLD, TEAL, SAND, WHITE, GREEN, RED = (232, 178, 74), (64, 214, 200), (244, 226, 190), (248, 244, 236), (120, 200, 110), (230, 96, 80)
TITLE_Y = -5300
SPINE_X, BAR_X, CARD_X = -1500, -1950, 350


def title(film, rows):
    """Stack title rows centred on TITLE_Y, spacing by the sizes of neighbouring rows."""
    gaps = [0.5 * (a[1] + b[1]) + 120 for a, b in zip(rows, rows[1:])]
    y = TITLE_Y - sum(gaps) / 2 + rows[0][1] * 0.35
    for i, (text, size, rgb) in enumerate(rows):
        film.add(BigText(text, 0, y, size, -1.0, rgb=rgb, grunge=False))
        if i < len(gaps):
            y += gaps[i]


def card(film, y, head, lines, t, acc):
    film.add(Card(CARD_X, y, 3100, 1850, t, title=head, lines=lines, accent=acc, title_size=460, body_size=210))
    film.add(Route((SPINE_X, y), (CARD_X - 1550, y), t_in=t, dur=0.3, bend=0.0, width=30, rgb=acc))


def bar(film, y0, y1, t, rgb, x=BAR_X, dur=1.4):
    film.add(Route((x, y0), (x, y1), t_in=t, dur=dur, bend=0.0, width=260, rgb=rgb))


def loop_camera(film, shots):
    film.shot(0.0, 0, TITLE_Y, 0.85)
    for t, x, y, z in shots:
        film.shot(t, x, y, z) if z > 0.39 else film.shot(t, x, y, z, radius=30000, strength=0.0)
    film.shot(film.duration - 1.2, 0, TITLE_Y + 600, 0.72)
    film.shot(film.duration, 0, TITLE_Y, 0.85)
Y = [0, 2100, 4200, 6300, 8500]          # 1969, 1971, 2011, today, light-trip counter


def build_film(doc):
    L, E, W = doc.L, doc.E, doc.W
    film = Film(doc.duration, fps=30, look="night"); film.fade_in = film.fade_out = 0.0
    title(film, [("WE LEFT", 900, WHITE), ("MIRRORS", 1050, TEAL), ("ON THE MOON", 800, SAND)])
    film.add(Route((SPINE_X, Y[0] - 600), (SPINE_X, Y[3] + 900), t_in=L(2) - 0.6, dur=1.0, bend=0.0, width=50, rgb=SAND))
    card(film, Y[0], "1969", ["APOLLO 11", "MIRROR PANEL"], L(2) + 0.1, TEAL)
    card(film, Y[1], "1971", ["APOLLO 14 + 15", "TWO MORE"], L(3) + 0.1, TEAL)
    card(film, Y[2], "2011", ["ORBITER PHOTOS:", "LANDERS + TRACKS"], L(4) + 0.1, GOLD)
    card(film, Y[3], "TODAY", ["LASERS STILL", "HIT THE MIRRORS"], L(5) + 0.1, RED)
    film.add(Route((0, Y[3] + 1000), (0, Y[4] - 700), t_in=L(6) - 0.1, dur=0.6, bend=0.0, width=30, rgb=RED))
    film.add(Counter(0, Y[4], 950, 770000, W(6, "seven") - 0.1, dur=1.5, suffix=" KM", caption="THERE AND BACK", rgb=RED))
    film.add(BigText("IN 2.5 SECONDS", 0, Y[4] + 1300, 520, W(6, "two") - 0.1, rgb=WHITE, grunge=False))
    loop_camera(film, [
        (L(2) - 0.4, 0, TITLE_Y + 300, 0.85), (L(2) + 0.5, -200, Y[0] + 300, 0.7), (E(2), -200, Y[0] + 500, 0.68),
        (L(3) + 0.4, -200, Y[1], 0.7), (L(4) + 0.4, -200, Y[2], 0.7), (L(5) + 0.4, -200, Y[3], 0.7),
        (L(6) + 0.5, 0, Y[4] + 300, 0.66), (E(6), 0, Y[4] + 500, 0.64), (L(7) + 0.3, -300, Y[4] / 2 - 2500, 0.36)])
    return film
