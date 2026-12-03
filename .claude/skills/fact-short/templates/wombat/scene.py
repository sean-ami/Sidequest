"""Wombats poop cubes: vertical looping Short. Cubes are flat brown Cards."""
from engine import BigText, Card, Counter, Film, PenMark, Route

BROWN, DARK, SAND, WHITE, GOLD, TEAL = (140, 96, 60), (96, 64, 40), (244, 226, 190), (248, 244, 236), (232, 178, 74), (64, 214, 200)
TITLE_Y = -5300
GRID_Y, CUBE_Y, GUT_Y, STACK_Y, PRIZE_Y = 1800, 6600, 10800, 15000, 19000


def cube(film, x, y, s, t, sfx=False, rgb=BROWN):
    film.add(Card(x, y, s, s, t, rgb=rgb, radius=max(8, s * 0.08), sfx=sfx))


def build_film(doc):
    L, E, W = doc.L, doc.E, doc.W
    film = Film(doc.duration, fps=30, look="night"); film.fade_in = film.fade_out = 0.0
    film.add(BigText("WOMBATS", 0, TITLE_Y - 900, 1100, -1.0, rgb=SAND, grunge=False))
    film.add(BigText("POOP", 0, TITLE_Y + 150, 900, -1.0, rgb=WHITE, grunge=False))
    film.add(BigText("CUBES.", 0, TITLE_Y + 1200, 1100, -1.0, rgb=GOLD, grunge=False))

    # 2: a 10 x 10 grid fills up while the counter runs to 100
    t0 = W(2, "leave") - 0.2
    for i in range(100):
        r, c = divmod(i, 10)
        cube(film, -1530 + c * 340, GRID_Y - 700 + r * 340, 280, t0 + i * 0.02, sfx=(i % 25 == 0))
    film.add(Counter(0, GRID_Y - 1400, 900, 100, t0, dur=2.0, prefix="UP TO ", caption="IN ONE NIGHT", rgb=GOLD))

    # 3: one cube, measured
    cube(film, 0, CUBE_Y, 1800, L(3) + 0.1, sfx=True)
    film.add(Route((-900, CUBE_Y + 1150), (900, CUBE_Y + 1150), t_in=W(3, "two") - 0.2, dur=0.5, bend=0.0, width=30, rgb=WHITE))
    film.add(BigText("~2 CM", 0, CUBE_Y + 1650, 500, W(3, "centimeters") - 0.2, rgb=WHITE, grunge=False))

    # 4: the gut
    film.add(Card(0, GUT_Y, 3300, 2700, L(4) + 0.1, title="THE GUT", lines=["STIFF BANDS +", "STRETCHY BANDS", "= CORNERS"],
                  accent=TEAL, title_size=520, body_size=260))

    # 5: stacked on a rock, not rolling
    film.add(Card(0, STACK_Y + 1300, 3400, 500, L(5) + 0.1, rgb=(110, 110, 118), radius=180))
    for j, (x, y) in enumerate([(-900, 0), (0, 0), (900, 0), (-450, -900), (450, -900), (0, -1800)]):
        cube(film, x, STACK_Y + 600 + y, 860, W(5, "stack") - 0.1 + j * 0.12, sfx=(j % 3 == 0))
    film.add(BigText("THEY DON'T ROLL", 0, STACK_Y + 2400, 520, W(5, "roll") - 0.3, rgb=GOLD, grunge=False))

    # 6: the prize
    film.add(Card(0, PRIZE_Y, 3300, 2000, L(6) + 0.1, title="IG NOBEL", lines=["PRIZE IN PHYSICS", "2019"], accent=GOLD, title_size=480, body_size=260))

    film.shot(0.0, 0, TITLE_Y, 0.85)
    film.shot(L(2) - 0.4, 0, TITLE_Y + 300, 0.85)
    film.shot(L(2) + 0.5, 0, GRID_Y - 300, 0.72)
    film.shot(E(2), 0, GRID_Y - 400, 0.72)
    film.shot(L(3) + 0.4, 0, CUBE_Y + 400, 0.75)
    film.shot(L(4) + 0.4, 0, GUT_Y, 0.8)
    film.shot(L(5) + 0.4, 0, STACK_Y + 500, 0.72)
    film.shot(E(5), 0, STACK_Y + 700, 0.7)
    film.shot(L(6) + 0.3, 0, PRIZE_Y, 0.8)
    film.shot(L(7) + 0.4, 0, (TITLE_Y + PRIZE_Y) / 2, 0.3, radius=30000, strength=0.0)
    film.shot(film.duration - 1.2, 0, TITLE_Y + 600, 0.72)
    film.shot(film.duration, 0, TITLE_Y, 0.85)
    return film
