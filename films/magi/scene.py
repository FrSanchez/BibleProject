"""Who Were the Magi? — Vertical (9:16) slate-board documentary."""
from engine import (
    BigText, Card, Film, GeoMap, MapPin, PaperDoc, PenMark,
    Print, Route, Stamp, StringLine, XMarker, RUST, MUSTARD,
)

CREAM = (242, 238, 228)
GOLD = (224, 184, 92)


def build_film(doc):
    L, E, W = doc.L, doc.E, doc.W
    film = Film(doc.duration, fps=30, look="slate")

    # Center the Middle East map (large enough for Babylon–Jerusalem–Bethlehem spacing)
    mideast = film.add(GeoMap(doc.map("mideast"), 120000, look="period"))
    bab_x, bab_y = mideast.place("Babylon")
    jer_x, jer_y = mideast.place("Jerusalem")
    beth_x, beth_y = mideast.place("Bethlehem")

    # ------------------------------------------------------------------
    # T01: COLD OPEN (Lines 1-3) — North of Babylon
    # ------------------------------------------------------------------
    ox, oy = bab_x - 1200, bab_y - 5200
    film.add(BigText("MATTHEW 2 · THE MAGI", ox, oy - 750, 130, L(1) - 0.1, rgb=GOLD, type_on=0.5))
    film.add(BigText("THREE KINGS?", ox, oy - 150, 340, L(1) + 0.1, rgb=CREAM))
    film.add(PenMark("strike", ox, oy - 150, 2100, 180, t_in=W(1, "never"), dur=0.45, width=32, rgb=RUST))

    p01 = film.add(Print("P01", ox, oy + 1650, 1850, rot=-1.5, t_in=L(2),
                         label="MAGOI · FROM THE EAST", label_t=W(2, "magoi")))
    film.add(BigText("WHO WERE THE MAGI?", ox, oy + 3550, 195, L(3) + 0.1, rgb=CREAM, type_on=0.7))
    film.add(PenMark("underline", ox, oy + 3730, 1950, 50, t_in=W(3, "look"), dur=0.45, width=22, rgb=GOLD))

    # ------------------------------------------------------------------
    # T02: OLD TESTAMENT ROOTS (Lines 4-7) — Around Babylon
    # ------------------------------------------------------------------
    film.add(MapPin(bab_x, bab_y, "BABYLON · 6TH CENTURY BC", L(4) + 0.15))

    dan_doc = film.add(PaperDoc(
        bab_x + 2100, bab_y - 1300, 1750, 1350, t_in=L(5),
        header=(("GREEK SEPTUAGINT (LXX)", 68, "label"), ("DANIEL 2:48", 115, "cond")),
        sentence="He made him ruler and chief of all the magoi of Babylon.",
    ))
    film.add(PenMark("underline", dan_doc.x, dan_doc.y + 185, 1300, 40, t_in=W(5, "magoi") - 0.1, dur=0.4, width=18, rgb=RUST))

    p02 = film.add(Print("P02", bab_x + 2200, bab_y + 1150, 1650, rot=1.6, t_in=L(6),
                         label="DANIEL IN BABYLON", label_t=W(6, "daniel")))
    film.add(StringLine((bab_x, bab_y), (p02.x - 500, p02.y - 400), t_in=L(6) + 0.2, persist=True))

    balaam_card = film.add(Card(
        bab_x + 4300, bab_y + 50, 1750, 1300, L(7),
        title="NUMBERS 24:17",
        lines=["A star shall come", "out of Jacob,", "a scepter out of Israel."],
        accent=GOLD, title_size=120, body_size=92,
    ))

    # ------------------------------------------------------------------
    # T03: THE JOURNEY WEST & CONTRAST (Lines 8-11)
    # ------------------------------------------------------------------
    film.add(Route((bab_x, bab_y), (jer_x, jer_y), t_in=L(8), dur=1.6, bend=-0.18, width=26, rgb=CREAM))
    film.add(MapPin(jer_x, jer_y, "JERUSALEM · HEROD'S COURT", L(9) + 0.1))

    micah_doc = film.add(PaperDoc(
        jer_x - 2300, jer_y - 1400, 1750, 1300, t_in=L(10),
        header=(("PROPHET MICAH", 68, "label"), ("MICAH 5:2", 115, "cond")),
        sentence="From you, Bethlehem, shall come forth a ruler over Israel.",
    ))
    film.add(XMarker(beth_x, beth_y, "BETHLEHEM · 6 MILES SOUTH", L(10) + 0.5, side="left"))
    film.add(StringLine((jer_x, jer_y), (beth_x, beth_y), t_in=W(10, "bethlehem"), persist=True))

    p04 = film.add(Print("P04", beth_x - 2400, beth_y + 1400, 1900, rot=-1.2, t_in=L(11),
                         label="OUTSIDERS PRESS ON", label_t=W(11, "outsiders")))

    # ------------------------------------------------------------------
    # T04: THE THREE GIFTS (Lines 12-18) — Anchored right at Bethlehem
    # ------------------------------------------------------------------
    gx, gy = beth_x + 2200, beth_y + 1500
    p05 = film.add(Print("P05", gx - 400, gy - 200, 1850, rot=1.2, t_in=L(12),
                         label="MATTHEW 2:11 · IN A HOUSE", label_t=W(12, "house")))
    film.add(StringLine((beth_x, beth_y), (p05.x - 600, p05.y - 500), t_in=L(12), persist=True))

    isa_card = film.add(Card(
        gx + 2000, gy - 500, 1750, 1300, L(13),
        title="ISAIAH 60:6 · PSALM 72",
        lines=["Nations shall bring", "gold and frankincense", "to the Lord."],
        accent=GOLD, title_size=110, body_size=90,
    ))

    p06 = film.add(Print("P06", gx + 900, gy + 1550, 1300, rot=-1.8, t_in=L(14),
                         label="GOLD · ROYALTY (1 KINGS 10)", label_t=W(14, "gold")))
    p07 = film.add(Print("P07", gx + 2900, gy + 1550, 1300, rot=1.8, t_in=L(15),
                         label="FRANKINCENSE · DIVINITY", label_t=W(15, "frankincense")))

    p08 = film.add(Print("P08", gx + 1300, gy + 3650, 1550, rot=-1.0, t_in=L(16),
                         label="THE THIRD GIFT · MYRRH", label_t=W(16, "myrrh")))
    film.add(Stamp("BURIAL SPICE", gx + 1300, gy + 3650, size=170, rot=-6, t_in=W(17, "burial") - 0.1, rgb=RUST))

    john_card = film.add(Card(
        gx + 3450, gy + 3650, 1650, 1150, L(17),
        title="JOHN 19:39",
        lines=["Nicodemus brought", "a mixture of myrrh", "for Jesus' burial."],
        accent=RUST, title_size=110, body_size=88,
    ))
    film.add(StringLine((p08.x + 500, p08.y), (john_card.x - 650, john_card.y), t_in=W(17, "pointing"), persist=True))

    triad_card = film.add(Card(
        gx + 2350, gy + 5300, 1950, 1250, L(18),
        title="KING · GOD · SAVIOR",
        lines=["Gold: Royal Messiah", "Frankincense: Divine Lord", "Myrrh: Mortal Sacrifice"],
        accent=GOLD, title_size=115, body_size=88,
    ))

    # ------------------------------------------------------------------
    # T05: TRADITION & EPIPHANY (Lines 19-22) — Between Bethlehem & Babylon
    # ------------------------------------------------------------------
    cx, cy = (beth_x + bab_x) / 2 + 1600, gy + 1800
    p09 = film.add(Print("P09", cx, cy - 1100, 1850, rot=1.3, t_in=L(19),
                         label="LATER TRADITION · THREE KINGS", label_t=W(19, "three")))
    names_card = film.add(Card(
        cx + 2250, cy - 1100, 1700, 1150, L(20),
        title="6TH–8TH CENTURY ART",
        lines=["Caspar, Melchior,", "and Balthazar:", "later Western names."],
        accent=CREAM, title_size=105, body_size=88,
    ))
    ccc_card = film.add(Card(
        cx + 800, cy + 1350, 1950, 1300, L(21),
        title="EPIPHANY · CCC 528",
        lines=["The Magi represent the", "first-fruits of every nation", "welcoming the Savior."],
        accent=GOLD, title_size=115, body_size=88,
    ))
    film.add(PenMark("underline", ccc_card.x, ccc_card.y + 70, 1450, 40,
                     t_in=W(22, "first") - 0.1, dur=0.45, width=20, rgb=GOLD))

    # ------------------------------------------------------------------
    # T06: CLOSE — ANOTHER WAY (Lines 23-24) — Bethlehem back to Babylon
    # ------------------------------------------------------------------
    film.add(Route((beth_x, beth_y), (bab_x, bab_y),
                   t_in=L(23), dur=1.8, bend=0.32, width=28, rgb=GOLD))
    ret_x, ret_y = (beth_x + bab_x) / 2, (beth_y + bab_y) / 2 + 1700
    film.add(BigText("MATTHEW 2:12 · ANOTHER WAY", ret_x, ret_y + 1200, 155, L(23) + 0.3, rgb=GOLD, type_on=0.7))
    film.add(BigText("CHANGED BY WHAT THEY FOUND", ret_x, ret_y + 1850, 145, L(24) + 0.1, rgb=CREAM, type_on=0.8))

    # ------------------------------------------------------------------
    # CAMERA & SPOTLIGHT
    # ------------------------------------------------------------------
    film.shot(0.0, ox, oy - 350, 0.72, rot=-0.4)
    film.shot(L(1) + 0.4, ox, oy - 350, 0.85, rot=0.3)
    film.shot(L(2) + 0.4, p01.x, p01.y, 0.95, rot=-0.5)
    film.shot(L(3) + 0.4, ox, oy + 3200, 0.82, rot=0.4)

    # T02
    film.shot(L(4) + 0.4, bab_x, bab_y, 0.78, rot=-0.3)
    film.shot(L(5) + 0.4, dan_doc.x, dan_doc.y, 0.95, rot=0.4)
    film.shot(L(6) + 0.4, p02.x, p02.y, 0.92, rot=-0.4)
    film.shot(L(7) + 0.4, balaam_card.x, balaam_card.y, 0.95, rot=0.3)

    # T03
    film.shot(L(8) + 0.3, (bab_x + jer_x) / 2, (bab_y + jer_y) / 2, 0.42, rot=0.0)
    film.shot(L(9) + 0.4, jer_x, jer_y, 0.78, rot=-0.3)
    film.shot(L(10) + 0.4, micah_doc.x, micah_doc.y, 0.92, rot=0.4)
    film.shot(L(11) + 0.4, p04.x, p04.y, 0.95, rot=-0.4)

    # T04
    film.shot(L(12) + 0.4, p05.x, p05.y, 0.92, rot=0.4)
    film.shot(L(13) + 0.4, isa_card.x, isa_card.y, 0.95, rot=-0.3)
    film.shot(L(14) + 0.4, p06.x, p06.y, 0.92, rot=0.3)
    film.shot(L(15) + 0.4, p07.x, p07.y, 0.92, rot=-0.3)
    film.shot(L(16) + 0.4, p08.x, p08.y, 0.95, rot=-0.4)
    film.shot(L(17) + 0.5, (p08.x + john_card.x) / 2, john_card.y, 0.58, rot=0.2)
    film.shot(L(18) + 0.4, triad_card.x, triad_card.y, 0.90, rot=-0.2)

    # T05
    film.shot(L(19) + 0.4, p09.x, p09.y, 0.90, rot=0.4)
    film.shot(L(20) + 0.4, names_card.x, names_card.y, 0.92, rot=-0.3)
    film.shot(L(21) + 0.4, ccc_card.x, ccc_card.y, 0.92, rot=0.2)
    film.shot(L(22) + 0.4, ccc_card.x, ccc_card.y + 80, 0.98, rot=-0.2)

    # T06 & final pull-back
    film.shot(L(23) + 0.3, ret_x, ret_y, 0.24, rot=0.0)
    film.shot(L(24) + 0.4, ret_x, ret_y + 1550, 0.68, rot=0.0)
    film.shot(E(24) + 0.2, (beth_x + bab_x) / 2, (beth_y + bab_y) / 2 + 800, 0.15, radius=42000, strength=0.05)
    film.shot(film.duration, (beth_x + bab_x) / 2, (beth_y + bab_y) / 2 + 800, 0.15, radius=42000, strength=0.05)

    return film
