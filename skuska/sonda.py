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

A = "https://api.inaturalist.org/v1/"
def api(p, **q):
    time.sleep(1.1); return json.loads(get(A + p + "?" + urllib.parse.urlencode(q))[2])
Z, T = "11978,11983,11980,97231", "97230,97228"
TAXA = [("snezienky","Galanthus nivalis",Z,1),("skovranky","Alauda arvensis",Z,0),("lieska","Corylus avellana",Z,1),("bociany","Ciconia ciconia",Z,0),
 ("zaby","Anura",Z,0),("ropucha","Bufo bufo",Z,0),("poniklece","Pulsatilla",Z,1),("safrany","Crocus",T,1),("pupavy","Taraxacum",Z,1),("lastovicky","Hirundo rustica",Z,0),("ceresne","Prunus avium",Z,1),
 ("sviste","Marmota marmota",T,0),("kukucka","Cuculus canorus",Z,0),("jablone","Malus",Z,1),("dazdovniky","Apus apus",Z,0),("agat","Robinia pseudoacacia",Z,1),
 ("lipa","Tilia",Z,1),("svetlusky","Lampyridae",Z,0),("cucoriedky","Vaccinium myrtillus",Z,1),("ruja","Cervus elaphus",Z,0),("buciny","Fagus sylvatica",Z,1)]
for k, n, m, kv in TAXA:
    try:
        r = api("taxa", q=n, per_page=5)["results"]; t = next(x for x in r if x["name"] == n)
        for rok in (2025, 2026):
            q = dict(taxon_id=t["id"], place_id=m, d1=f"{rok}-01-01", d2=f"{rok}-12-31", interval="week", date_field="observed")
            def h(**e): return {a[5:]: b for a, b in api("observations/histogram", **q, **e)["results"]["week"].items() if b}
            print(k, t["id"], n, rok, "vsetky", sum(h().values()), json.dumps(h()))
            if kv: x = h(term_id=12, term_value_id=13); print("   kvet", sum(x.values()), json.dumps(x))
    except Exception as e: print("CHYBA", k, repr(e))
b = get("https://www.bociany.sk/nestcards/firstarrival")[2].decode("utf-8","replace"); i = b.find("2026"); print("\n### bociany", b[i-1500:i+2500])
b = get("https://vcelstvo.sk/web/pozorovania-rastlin/")[2].decode("utf-8","replace"); i = b.find("<table"); print("\n### vcelstvo", b[i:i+3000]); print(re.findall(r'href="[^"]*(?:strana|page)[^"]*"', b)[:5])
b = get("https://trnavske.radio/")[2].decode("utf-8","replace"); print("\n### radio", re.findall(r'<link[^>]+rss[^>]+>', b)[:4])
b = get("https://www.teraz.sk/rss")[2].decode("utf-8","replace"); print("\n### teraz", sorted(set(re.findall(r'teraz\.sk/rss/[\w-]+\.rss', b))))
