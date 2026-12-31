"""Z ukazy.csv vytvorí kalendár na odber. Použitie: python3 generuj.py 2027"""
import csv, datetime as dt, json, pathlib, sys

HERE = pathlib.Path(__file__).parent
STAMP = "20261227T130000Z"  # zvýšiť pri každej zmene textov; posunuté dni majú vlastný čas


def esc(s):
    return s.replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,").replace("\n", "\\n")


def fold(line):
    """RFC 5545: riadok má najviac 75 bajtov, znak UTF-8 sa nesmie rozdeliť."""
    out, cur = [], b""
    for ch in line:
        b = ch.encode()
        if len(cur) + len(b) > 75:
            out.append(cur)
            cur = b" "
        cur += b
    return b"\r\n".join(out + [cur])


def main(years):
    lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Kalendar//Kalendar prirody SK//SK",
             "CALSCALE:GREGORIAN", "METHOD:PUBLISH", "X-WR-CALNAME:Kalendár prírody",
             "X-WR-CALDESC:Zvyčajné termíny prírodných úkazov na Slovensku",
             "REFRESH-INTERVAL;VALUE=DURATION:P1D", "X-PUBLISHED-TTL:P1D"]
    with open(HERE / "ukazy.csv", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f, delimiter=";"))
    f = HERE / "posuny.json"
    posuny = json.loads(f.read_text("utf-8")) if f.exists() else {}
    for year in years:
        for r in rows:
            day, stamp = dt.date(year, int(r["mesiac"]), int(r["den"])), STAMP
            if p := posuny.get(str(year), {}).get(r["kluc"]):
                day, stamp = dt.date.fromisoformat(p["datum"]), p["zmenene"]
            lines += ["BEGIN:VEVENT", f"UID:{r['kluc']}-{year}@kalendar-prirody", f"DTSTAMP:{stamp}",
                      f"DTSTART;VALUE=DATE:{day:%Y%m%d}",
                      f"DTEND;VALUE=DATE:{day + dt.timedelta(1):%Y%m%d}",
                      f"SUMMARY:{esc(r['nazov'])}",
                      "DESCRIPTION:" + esc(f"{r['veta']}\nZdroj: {r['zdroj']}"),
                      f"URL:{r['odkaz']}", "TRANSP:TRANSPARENT", "END:VEVENT"]
    lines.append("END:VCALENDAR")
    (HERE / "kalendar-prirody.ics").write_bytes(b"\r\n".join(map(fold, lines)) + b"\r\n")


if __name__ == "__main__":
    main([int(a) for a in sys.argv[1:]] or [2027])
