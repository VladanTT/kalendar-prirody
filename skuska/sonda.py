"""Jednorazová sonda: čo je z GitHubu dostupné. Nič nemení."""
import json, re, time, urllib.parse, urllib.request, urllib.robotparser, collections
UA = "Mozilla/5.0 (compatible; NatureCalendarBot/1.0)"
def get(u):
    r = urllib.request.Request(u, headers={"User-Agent": UA, "Accept-Language": "sk"})
    with urllib.request.urlopen(r, timeout=40) as f: return f.status, f.headers.get("content-type"), f.read()
def robots(u):
    p = urllib.parse.urlsplit(u); rp = urllib.robotparser.RobotFileParser()
    try:
        rp.parse(get(f"{p.scheme}://{p.netloc}/robots.txt")[2].decode("utf-8", "replace").splitlines()); return rp.can_fetch("NatureCalendarBot", u)
    except urllib.error.HTTPError as e: return e.code in (404, 410)
    except Exception as e: return f"? {e}"
for u in ["https://www.bociany.sk/nestcards/firstarrival", "https://vcelstvo.sk/web/pozorovania-rastlin/",
  "https://chkomalekarpaty.sopsr.sk/feed/", "https://chkobielekarpaty.sopsr.sk/feed/", "https://trnavske.radio/feed/", "https://daphne.sk/feed/",
  "https://www.uvzsr.sk/web/uvz/pelova-situacia-v-sr-za-aktualny-tyzden", "https://www.teraz.sk/rss/regiony.rss", "https://www.teraz.sk/rss",
  "https://api.open-meteo.com/v1/forecast?latitude=48.37&longitude=17.6&daily=temperature_2m_mean&timezone=auto"]:
    ok = robots(u); print("\n###", u, "robots:", ok)
    if ok is not True: continue
    try:
        s, c, b = get(u); t = b.decode("utf-8", "replace"); print(s, c, len(b))
        t = re.sub(r"(?s)<(script|style).*?</\1>", " ", t); print(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", t))[:1200])
    except Exception as e: print("CHYBA", e)
A = "https://api.inaturalist.org/v1/"
def api(p, **q):
    time.sleep(1.2); return json.loads(get(A + p + "?" + urllib.parse.urlencode(q))[2])
print("\n### iNaturalist miesta")
for q in ["Slovakia", "Bratislavsky", "Trnavsky", "Nitriansky", "Trenciansky", "Presovsky", "Zilinsky"]:
    try: print(q, [(r["id"], r["display_name"], r.get("place_type"), r.get("admin_level")) for r in api("places/autocomplete", q=q, per_page=6)["results"]])
    except Exception as e: print("CHYBA", q, e)
