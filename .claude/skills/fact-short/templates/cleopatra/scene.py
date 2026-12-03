"""Closer to the iPhone: a vertical (9:16) looping timeline. Distance on screen is proportional to years.
The last frame matches the first, and there are no fades, so the Short loops seamlessly."""
from engine import BigText, Card, Counter, Film, Route

GOLD, TEAL, SAND, WHITE = (232, 178, 74), (64, 214, 200), (244, 226, 190), (248, 244, 236)
K = 2.0                                   # world units per year
PYR, CLEO, IPH = 0, 2491 * K, (2491 + 2075) * K
TITLE_Y = -5300
SPINE_X, BAR_X, CARD_X = -1500, -1950, 350


def build_film(doc):
    L, E, W = doc.L, doc.E, doc.W
    film = Film(doc.duration, fps=30, look="night")
    film.fade_in = film.fade_out = 0.0     # seamless loop

    # title: fully in before frame one so the first and last frames match
    film.add(BigText("CLEOPATRA", 0, TITLE_Y - 700, 1000, -1.0, rgb=SAND, grunge=False))
    film.add(BigText("WAS CLOSER TO", 0, TITLE_Y + 50, 420, -1.0, rgb=WHITE, grunge=False))
    film.add(BigText("THE IPHONE", 0, TITLE_Y + 900, 1000, -1.0, rgb=TEAL, grunge=False))

    film.add(Route((SPINE_X, PYR - 600), (SPINE_X, IPH + 600), t_in=L(2) - 0.6, dur=1.0, bend=0.0, width=50, rgb=SAND))

    marks = [(PYR, "c. 2560 BC", ["GREAT PYRAMID", "PHARAOH KHUFU"], L(2) + 0.1, GOLD),
             (CLEO, "69 BC", ["CLEOPATRA", "IS BORN"], L(3) + 0.05, GOLD),
             (IPH, "2007", ["THE IPHONE", "IS UNVEILED"], W(5, "two") - 0.2, TEAL)]
    for y, title, lines, t, acc in marks:
        film.add(Card(CARD_X, y, 3100, 1850, t, title=title, lines=lines, accent=acc, title_size=480, body_size=210))
        film.add(Route((SPINE_X, y), (CARD_X - 1550, y), t_in=t, dur=0.3, bend=0.0, width=30, rgb=acc))

    # the two gaps, drawn to scale, with big counters between the cards
    film.add(Route((BAR_X, PYR), (BAR_X, CLEO), t_in=W(4, "already") - 0.3, dur=1.6, bend=0.0, width=260, rgb=GOLD))
    film.add(Counter(CARD_X, CLEO / 2 + 250, 1000, 2491, W(4, "almost") - 0.2, dur=1.4, caption="YEARS", rgb=GOLD))
    film.add(Route((BAR_X, CLEO), (BAR_X, IPH), t_in=W(6, "about") - 0.3, dur=1.3, bend=0.0, width=260, rgb=TEAL))
    film.add(Counter(CARD_X, (CLEO + IPH) / 2 + 250, 1000, 2075, W(6, "about") - 0.2, dur=1.4, caption="YEARS", rgb=TEAL))

    # camera
    film.shot(0.0, 0, TITLE_Y, 0.85)
    film.shot(L(2) - 0.4, 0, TITLE_Y + 300, 0.85)
    film.shot(L(2) + 0.5, -200, PYR + 300, 0.7)
    film.shot(E(2) - 0.1, -200, PYR + 600, 0.68)
    film.shot(L(3) + 0.4, -200, CLEO, 0.7)
    film.shot(L(4) + 0.5, -400, CLEO / 2, 0.52)
    film.shot(E(4), -400, CLEO / 2 + 300, 0.5)
    film.shot(L(5) + 0.4, -200, IPH, 0.7)
    film.shot(L(6) + 0.5, -400, (CLEO + IPH) / 2, 0.52)
    film.shot(L(7) + 0.4, -300, IPH / 2, 0.4, radius=30000, strength=0.0)
    film.shot(film.duration - 1.2, 0, TITLE_Y + 600, 0.72)
    film.shot(film.duration, 0, TITLE_Y, 0.85)
    return film
