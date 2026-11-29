#!/usr/bin/env python3
"""Kontrola statyczna list M2: python tools/check_lists_m2.py (z katalogu projektu)."""
from pathlib import Path
from collections import Counter
import csv
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
COND = ROOT / "experiment" / "conditions"
EXP = ROOT / "experiment" / "P3_QBS01.psyexp"

# Liczba prób, pauza i obecność bodźców.
totals = Counter()
for n in range(1, 5):
    with (COND / f"lista_L{n}.csv").open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 30, (n, len(rows))
    assert [int(r["proba"]) for r in rows] == list(range(1, 31)), n
    assert [int(r["proba"]) for r in rows if int(r["pauza_po"])] == [15], n
    assert Counter(r["wariant"] for r in rows) == {"barwny": 15, "achromatyczny": 15}, n
    c = Counter(r["stim_id"] for r in rows)
    assert len(c) == 8 and set(c.values()) <= {3, 4}, (n,c)
    totals.update(c)
    for r in rows:
        assert (ROOT / "experiment" / r["image"]).is_file(), (n, r["image"])
assert len(totals) == 8 and set(totals.values()) == {15}, totals

for fn, n, pause in [("trening.csv", 2, None), ("lista_DEMO.csv", 8, 4)]:
    with (COND / fn).open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == n
    if pause is not None:
        assert [int(r["proba"]) for r in rows if int(r["pauza_po"])] == [pause]

# Sprawdzenie powiązania Buildera z plikiem warunków i flagą pauzy.
t = ET.parse(EXP)
params = t.findall(".//Param")
assert any(p.get("name") == "conditionsFile" and "lista_%s.csv" in p.get("val", "") for p in params)
assert any(p.get("name") == "Begin Routine" and "pauza_po" in p.get("val", "") for p in params)
print("LISTY M2 OK: 30 prób, pauza po 15, 15/15 wariantów, 4 listy; 2 próby treningowe; DEMO 8")
