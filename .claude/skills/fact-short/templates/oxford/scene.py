"""Oxford is older than the Aztec Empire: vertical looping timeline, 20 units per year."""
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
K = 24
Y1096, Y1325, Y1428, Y1521 = 0, 229 * K, 332 * K, 425 * K


def build_film(doc):
    L, E, W = doc.L, doc.E, doc.W
    film = Film(doc.duration, fps=30, look="night"); film.fade_in = film.fade_out = 0.0
    title(film, [("OXFORD", 1100, SAND), ("IS OLDER THAN THE", 400, WHITE), ("AZTECS", 1100, GOLD)])
    film.add(Route((SPINE_X, Y1096 - 600), (SPINE_X, Y1521 + 900), t_in=L(2) - 0.6, dur=1.0, bend=0.0, width=50, rgb=SAND))
    card(film, Y1096, "1096", ["TEACHING AT", "OXFORD"], L(2) + 0.1, TEAL)
    card(film, Y1325, "1325", ["AZTECS FOUND", "TENOCHTITLAN"], L(3) + 0.1, GOLD)
    bar(film, Y1096, Y1325, L(4) + 0.1, TEAL, dur=1.3)
    film.add(Counter(CARD_X, Y1325 / 2 + 300, 1000, 229, W(4, "two") - 0.1, dur=1.2, caption="YEARS", rgb=TEAL))
    card(film, Y1428, "1428", ["AZTEC EMPIRE", "FORMS"], L(5) + 0.1, GOLD)
    card(film, Y1521, "1521", ["EMPIRE FALLS", "OXFORD LIVES ON"], L(6) + 0.1, RED)
    loop_camera(film, [
        (L(2) - 0.4, 0, TITLE_Y + 300, 0.85), (L(2) + 0.5, -200, Y1096 + 300, 0.7), (E(2), -200, Y1096 + 600, 0.68),
        (L(3) + 0.5, -200, Y1325, 0.7), (L(4) + 0.4, -400, Y1325 / 2, 0.5), (E(4), -400, Y1325 / 2 + 300, 0.48),
        (L(5) + 0.4, -200, Y1428, 0.7), (L(6) + 0.4, -200, Y1521, 0.7), (L(7) + 0.3, -300, Y1521 / 2 - 2500, 0.36)])
    return film
