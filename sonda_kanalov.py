import re, urllib.parse, xml.etree.ElementTree as ET
import aktualizuj as a
from concurrent.futures import ThreadPoolExecutor
import functools, urllib.request
@functools.lru_cache(None)
def rychlo(u):
    with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": a.UA}), timeout=8) as f: return f.read()
a.stiahni = rychlo
H = """broz.sk rcoppresov.sopsr.sk chkobielekarpaty.sopsr.sk chkomalekarpaty.sopsr.sk chkozahorie.sopsr.sk chkodunajskeluhy.sopsr.sk chkoponitrie.sopsr.sk fajront.sk netopiere.sk petrus.sk shmu.sk spravy.stvr.sk www.ivcelarskepotreby.sk www.meteopress.sk www.povetrie.sk www.roy.sk www.sav.sk www.spolokdolany.sk www.ssd.sk trnavske.radio www.sopsr.sk daphne.sk www.imeteo.sk ekoclovek.sk""".split()
def skus(h):
    out = [f"## {h}"]; k = [f"https://{h}/feed/", f"https://{h}/rss", f"https://{h}/rss.xml"]
    try: k = [urllib.parse.urljoin(f"https://{h}/", x) for t in re.findall(r"<link[^>]+(?:rss|atom)\+xml[^>]*>", a.stranka(f"https://{h}/")) for x in re.findall(r'href="([^"]+)"', t)][:3] + k
    except Exception as e: out.append(f"titulka {e!r}"[:120])
    for u in dict.fromkeys(k):
        try:
            it = list(ET.fromstring(a.stranka(u)).iter("item")); out.append(f"OK {u} {len(it)} posledny {it[0].findtext('pubDate') if it else '-'} | {it[0].findtext('title')[:60] if it else ''}")
            if it: break
        except Exception as e: out.append(f"  {u} {e!r}"[:140])
    return "\n".join(out)
with ThreadPoolExecutor(24) as p: print("\n".join(p.map(skus, H)))
