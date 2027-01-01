"""Skúša pravidlá posúvania bez internetu: python3 test_pravidla.py"""
import datetime as dt
import aktualizuj as a
D = dt.date
U = [{"kluc": k, "den": d, "mesiac": m, "nazov": k} for k, d, m in
     (("agat", 18, 5), ("lipa", 8, 6), ("ruja", 15, 9), ("sviste-spanok", 9, 5))]
def zdroje(d, pocet, vcely=True):
    return {"inat": {"agat": [(d - dt.timedelta(i % 3), d, i) for i in range(pocet)]}, "teplo": {}, "bociany": None,
            "vcelstvo": [("Agát biely", "Galanta", d)] if vcely else None, "clanky": {}}
def skus(d, z, p=None):
    p = {} if p is None else p
    a.krok(d, U, p, z)
    return p
d = D(2027, 5, 8)
assert skus(d, zdroje(d, 5))["agat"]["datum"] == "2027-05-10", "dva zdroje posunú na najbližší voľný deň"
assert skus(d, zdroje(d, 5, False)) == {}, "jeden zdroj nestačí"
assert skus(d, {"inat": {}, "teplo": {}, "bociany": None, "vcelstvo": None, "clanky": {}}) == {}, "výpadok nič neposunie"
assert skus(D(2027, 4, 1), zdroje(D(2027, 4, 1), 5)) == {}, "nie skôr ako o 21 dní"
assert skus(D(2027, 5, 20), zdroje(D(2027, 5, 20), 5)) == {}, "minulé dni sa nemenia"
p = skus(d, zdroje(d, 5)); q = dict(p); skus(D(2027, 5, 9), zdroje(D(2027, 5, 9), 9), p); assert p == q, "potvrdené sa už nehýbe"
studene = {D(r, 1, 1) + dt.timedelta(i): (5 if r == 2027 else 10) for r in range(2017, 2028) for i in range(200)}
p, x = {}, D(2027, 5, 1)
while x < D(2027, 7, 1):
    a.krok(x, U, p, {"inat": {"agat": []}, "teplo": {a.ZAPAD: studene}, "bociany": None, "vcelstvo": None, "clanky": {}}); x += dt.timedelta(3)
assert p["agat"]["datum"] == "2027-06-01", "odloží sa najviac o 14 dní"
c = {"inat": {}, "teplo": {}, "bociany": None, "vcelstvo": None}
m = D(2027, 9, 5)
assert skus(m, c | {"clanky": {"ruja": [("a.sk", "V horách sa začala ruja"), ("b.sk", "Jelene už ručia, hlásia lesníci")]}})["ruja"]["potvrdene"], "dva weby stačia pri každej správe"
assert skus(m, c | {"clanky": {"ruja": [("a.sk", "V horách sa začala ruja"), ("b.sk", "V horách sa začala ruja.")]}}) == {}, "prevzatý článok sa neráta dvakrát"
import pathlib, tempfile
with tempfile.TemporaryDirectory() as t:
    f = pathlib.Path(t) / "stav.json"
    assert a.treba(D(2027, 1, 4), f), "bez záznamu sa kontroluje"
    f.write_text('{"kontrola": "2027-01-01"}', "utf-8")
    assert [a.treba(D(2027, 1, x), f) for x in (1, 2, 3, 4, 5)] == [False, False, False, True, True], "raz za tri dni, výpadok sa dobehne"
print("Pravidlá sedia.")
