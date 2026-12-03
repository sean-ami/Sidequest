"""Mammoths outlived the building of the Great Pyramid: vertical looping timeline, 12 units per year."""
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

K = 12
PYR, ISLE, END = 0, 4600, 560 * K


def build_film(doc):
    L, E, W = doc.L, doc.E, doc.W
    film = Film(doc.duration, fps=30, look="night"); film.fade_in = film.fade_out = 0.0
    title(film, [("MAMMOTHS", 1000, SAND), ("WERE STILL ALIVE FOR", 380, WHITE), ("THE PYRAMIDS", 740, GOLD)])
    film.add(Route((SPINE_X, PYR - 600), (SPINE_X, END + 900), t_in=L(2) - 0.6, dur=1.0, bend=0.0, width=50, rgb=SAND))
    card(film, PYR, "c. 2560 BC", ["GREAT PYRAMID", "FINISHED"], L(2) + 0.1, GOLD)
    card(film, ISLE, "WRANGEL", ["ISLAND, SIBERIA:", "THE LAST HERD"], L(3) + 0.2, TEAL)
    card(film, END, "c. 2000 BC", ["LAST MAMMOTHS", "DIE OUT"], L(4) + 0.1, RED)
    bar(film, PYR, END, W(5, "five") - 0.3, GOLD, dur=1.4)
    film.add(Counter(CARD_X, 2350, 1000, 560, W(5, "five") - 0.2, dur=1.3, caption="YEARS LATER", rgb=GOLD))
    loop_camera(film, [
        (L(2) - 0.4, 0, TITLE_Y + 300, 0.85), (L(2) + 0.5, -200, PYR + 300, 0.7), (E(2), -200, PYR + 600, 0.68),
        (L(3) + 0.8, -200, ISLE, 0.7), (L(4) + 0.4, -200, END, 0.7),
        (L(5) + 0.4, -400, END / 2, 0.5), (E(5), -400, END / 2 + 300, 0.48),
        (L(6) + 0.3, -300, END / 2 - 2500, 0.36)])
    return film
