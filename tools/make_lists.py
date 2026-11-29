#!/usr/bin/env python3
"""Lista warunków QBS01 do M2.

Uruchom z katalogu głównego projektu: python tools/make_lists.py

Trening = 2 neutralne obrazy. L1-L4 = po 30 prób, z pauzą po 15. próbie.
4 barwne + 4 achromatyczne warianty są prezentowane po 3–4 razy na listę.
Jest to robocze zrównoważenie do potwierdzenia przez LBK (Build Book 14.7–14.9).
Kwadrat łaciński steruje kolejnością A–D; dla cykli 7 i 8 pomijamy
ostatnią pozycję, po jednej z każdej tonacji. Pozwala to uzyskać 15+15
prób oraz rotować brakujący wariant między czterema listami.
Bez losowania podczas eksperymentu.
"""
import csv
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "experiment" / "conditions"
LATIN = ["ABCD", "BCDA", "CDAB", "DABC"]
STIM = {
    "A": ("P3_A_pejzaz_ciepla", "pejzaz", "ciepla"),
    "B": ("P3_B_pejzaz_zimna", "pejzaz", "zimna"),
    "C": ("P3_C_twarz_ciepla", "twarz", "ciepla"),
    "D": ("P3_D_twarz_zimna", "twarz", "zimna"),
}
FIELDS = ["proba", "stim_id", "wariant", "image", "kategoria", "tonacja", "cykl", "pauza_po"]
PAUSE_AFTER = 15


def main_list(n):
    # Kolejność cykli oparta na przesunięciach kwadratu łacińskiego.
    rows = []
    for c in range(8):
        order = LATIN[(n - 1 + c) % 4]
        # Ostatni cykl barwny i ostatni achromatyczny mają po 3 próby.
        if c >= 6:
            order = order[:3]
        variant = "barwny" if c % 2 == 0 else "achromatyczny"
        for sid in order:
            name, cat, tone = STIM[sid]
            suffix = "" if variant == "barwny" else "_achro"
            nr = len(rows) + 1
            rows.append({
                "proba": nr,
                "stim_id": sid + suffix,
                "wariant": variant,
                "image": f"stimuli/{name}{suffix}.png",
                "kategoria": cat,
                "tonacja": tone,
                "cykl": c + 1,
                "pauza_po": 1 if nr == PAUSE_AFTER else 0,
            })

    assert len(rows) == 30
    assert Counter(r["wariant"] for r in rows) == {"barwny": 15, "achromatyczny": 15}
    assert sum(r["pauza_po"] for r in rows) == 1
    return rows


def write(name, rows):
    # Te same kolumny co w pętli PsychoPy Builder.
    with (OUT / name).open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)
    print(f"{name}: {len(rows)} prób")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    write("trening.csv", [
        {"proba": i, "stim_id": f"T{i}", "wariant": "trening",
         "image": f"stimuli/P3_trening_{i}.png", "kategoria": "trening",
         "tonacja": "neutralna", "cykl": 0, "pauza_po": 0}
        for i in (1, 2)
    ])
    all_rows = []
    for n in range(1, 5):
        rows = main_list(n)
        all_rows.append(rows)
        write(f"lista_L{n}.csv", rows)
        if n == 1:
            # DEMO to osobny skrót testowy: przerwa po próbie 4.
            demo = [dict(r, pauza_po=1 if r["proba"] == 4 else 0) for r in rows[:8]]
            write("lista_DEMO.csv", demo)
    # Łączna liczba prezentacji każdego wariantu w L1-L4 jest taka sama (15).
    totals = Counter(r["stim_id"] for rows in all_rows for r in rows)
    assert len(totals) == 8 and set(totals.values()) == {15}, totals


if __name__ == "__main__":
    main()
