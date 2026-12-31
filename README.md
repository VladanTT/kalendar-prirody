# Kalendár prírody

Zvyčajné termíny prírodných úkazov na Slovensku: prílety a odlety vtákov, kvitnutie, dozrievanie a farby jesene.
Dátumy sú stredy obvyklého obdobia, nie predpoveď ani aktuálne pozorovania.

| Súbor | Na čo je |
| --- | --- |
| `kalendar-prirody.ics` | kalendár na odber, číta ho aplikácia |
| `ukazy.csv` | správy, dni a zdroje, upravuje sa iba tento súbor |
| `generuj.py` | z `ukazy.csv` vytvorí kalendár: `python3 generuj.py 2027` |

## Zmena správy

1. Uprav riadok v `ukazy.csv`. Stĺpec `kluc` nemeň, podľa neho sa úkaz rozpozná.
2. V `generuj.py` zvýš čas `STAMP`.
3. Spusti `python3 generuj.py 2027` a ulož všetky zmenené súbory.

Texty správ sú vlastné. Zdroj termínu je uvedený pri každej správe.
