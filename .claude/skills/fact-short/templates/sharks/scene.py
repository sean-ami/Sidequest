"""Sharks are older than trees: vertical looping timeline, 40 units per million years."""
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

K = 40
SHARK, TREE, DINO = 0, 65 * K, 217 * K


def build_film(doc):
    L, E, W = doc.L, doc.E, doc.W
    film = Film(doc.duration, fps=30, look="night"); film.fade_in = film.fade_out = 0.0
    title(film, [("SHARKS", 1100, TEAL), ("ARE OLDER THAN", 420, WHITE), ("TREES", 1100, GREEN)])
    film.add(Route((SPINE_X, SHARK - 600), (SPINE_X, DINO + 900), t_in=L(2) - 0.6, dur=1.0, bend=0.0, width=50, rgb=SAND))
    card(film, SHARK, "450 MYA", ["FIRST SHARK-LIKE", "FISH"], L(2) + 0.1, TEAL)
    card(film, TREE, "385 MYA", ["FIRST TRUE", "TREES"], L(3) + 0.1, GREEN)
    bar(film, SHARK, TREE, W(4, "head") - 1.0, TEAL, dur=0.8)
    film.add(Counter(CARD_X, (TREE + DINO) / 2 - 1200, 1000, 65, W(4, "sixty-five") - 0.2, dur=1.0, caption="MILLION YEARS HEAD START", rgb=TEAL))
    card(film, DINO, "233 MYA", ["FIRST", "DINOSAURS"], L(5) + 0.1, RED)
    bar(film, TREE, DINO, L(5) + 0.3, RED, dur=1.4)
    film.add(Counter(CARD_X, (TREE + DINO) / 2 + 900, 900, 217, W(5, "two") - 0.1, dur=1.2, caption="MILLION YEARS BEFORE DINOS", rgb=RED))
    loop_camera(film, [
        (L(2) - 0.4, 0, TITLE_Y + 300, 0.85), (L(2) + 0.5, -200, SHARK + 300, 0.7),
        (L(3) + 0.4, -200, (SHARK + TREE) / 2 + 300, 0.6), (L(4) + 0.4, -400, TREE + 1200, 0.5),
        (L(5) + 0.5, -400, (TREE + DINO) / 2, 0.45), (E(5), -400, (TREE + DINO) / 2 + 400, 0.43),
        (L(6) + 0.4, -300, DINO / 2 - 1500, 0.34)])
    return film
