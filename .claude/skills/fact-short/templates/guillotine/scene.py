"""France still used the guillotine when Star Wars came out: vertical looping timeline (30 units/year to 1977, then a cluster)."""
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
K = 30
Y1792, YSW, YLAST, Y1981 = 0, 185 * K, 185 * K + 2100, 185 * K + 4200


def build_film(doc):
    L, E, W = doc.L, doc.E, doc.W
    film = Film(doc.duration, fps=30, look="night"); film.fade_in = film.fade_out = 0.0
    title(film, [("GUILLOTINES", 860, RED), ("WERE STILL IN USE FOR", 380, WHITE), ("STAR WARS", 1000, GOLD)])
    film.add(Route((SPINE_X, Y1792 - 600), (SPINE_X, Y1981 + 900), t_in=L(2) - 0.6, dur=1.0, bend=0.0, width=50, rgb=SAND))
    card(film, Y1792, "1792", ["FIRST USED", "IN PARIS"], L(2) + 0.1, RED)
    card(film, YSW, "MAY 1977", ["STAR WARS", "HITS CINEMAS"], L(3) + 0.1, GOLD)
    card(film, YLAST, "SEPT 1977", ["LAST GUILLOTINE", "EXECUTION"], L(4) + 0.1, RED)
    bar(film, Y1792, YSW, L(5) + 0.1, RED, dur=1.4)
    film.add(Counter(CARD_X, YSW / 2 + 300, 1000, 185, W(5, "one") - 0.1, dur=1.3, caption="YEARS, SAME MACHINE", rgb=RED))
    card(film, Y1981, "1981", ["DEATH PENALTY", "ABOLISHED"], L(6) + 0.1, TEAL)
    loop_camera(film, [
        (L(2) - 0.4, 0, TITLE_Y + 300, 0.85), (L(2) + 0.5, -200, Y1792 + 300, 0.7), (E(2), -200, Y1792 + 600, 0.68),
        (L(3) + 0.5, -200, YSW, 0.7), (L(4) + 0.4, -200, YLAST, 0.7),
        (L(5) + 0.4, -400, YSW / 2, 0.48), (E(5), -400, YSW / 2 + 300, 0.46),
        (L(6) + 0.4, -200, Y1981, 0.7), (L(7) + 0.3, -300, Y1981 / 2 - 2500, 0.36)])
    return film
