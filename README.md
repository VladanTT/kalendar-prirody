# Kalendár prírody

Zvyčajné termíny prírodných úkazov na Slovensku: prílety a odlety vtákov, kvitnutie, dozrievanie a farby jesene.
Dátumy sú stredy obvyklého obdobia. Ak aspoň dva zdroje potvrdia iný termín, automatika deň posunie.

| Súbor | Na čo je |
| --- | --- |
| `kalendar-prirody.ics` | kalendár na odber, číta ho aplikácia |
| `ukazy.csv` | správy, dni a zdroje, upravuje sa iba tento súbor |
| `aktualizuj.py` | prečíta zdroje a posunie dni, texty nemení |
| `posuny.json` | posunuté dni s dôvodom, vytvorí sa pri prvom posune |
| `stav.json` | posledná kontrola a zdroje, ktoré sa nepodarilo prečítať |
| `generuj.py` | z `ukazy.csv` vytvorí kalendár: `python3 generuj.py 2027` |

## Automatická aktualizácia

Kontroluje každé tri dni z hlavnej vetvy `main`. GitHub sa zobudí denne, aby sa vynechaná kontrola dobehla na druhý deň.

- Zdroje sú spoločné: pozorovania z iNaturalist, teploty z Open-Meteo, bociany.sk, vcelstvo.sk a články z webov v `KANALY`. Každý článok sa porovná so všetkými správami.
- Články číta Copilot bez nástrojov, jeho odpoveď sa overí podľa presného citátu.
- Posun potrebuje dva zdroje, najviac 21 dní skôr alebo 14 dní neskôr. Výpadok zdroja nič neposunie.
- Berie sa západné Slovensko, pri svišťoch, medveďoch a šafranoch hory.

Skúška bez zápisu: `python3 aktualizuj.py`, skúška na minulom roku: `python3 aktualizuj.py --prehraj 2026`.

## Zmena správy

1. Uprav riadok v `ukazy.csv`. Stĺpec `kluc` nemeň, podľa neho sa úkaz rozpozná.
2. V `generuj.py` zvýš čas `STAMP`.
3. Spusti `python3 generuj.py 2027` a ulož všetky zmenené súbory.

Texty správ sú vlastné. Zdroj termínu je uvedený pri každej správe.
