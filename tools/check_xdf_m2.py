#!/usr/bin/env python3
"""Kontrola strumieni i markerów w zapisanym pliku M2 XDF.

Przyklad: python tools/check_xdf_m2.py sample_data/P3_QBS01_TEST-01_001_full_L1.xdf
Wymaga: pyxdf
"""
import argparse
from collections import Counter
from pathlib import Path
import pyxdf


def main():
    parser = argparse.ArgumentParser(description="Kontrola nagrania M2 XDF")
    parser.add_argument("xdf", type=Path)
    args = parser.parse_args()

    # Odczyt strumieni oraz czasu ich rejestracji
    streams, _ = pyxdf.load_xdf(str(args.xdf))
    by_name = {}
    for stream in streams:
        name = stream["info"]["name"][0]
        ts = stream["time_stamps"]
        duration = float(ts[-1] - ts[0]) if len(ts) > 1 else 0.0
        source = stream["info"].get("source_id", [""])[0]
        print(f"{name} ({source}): {len(ts)} probek, {duration:.1f} s")
        by_name.setdefault(name, []).append(stream)

    # Licznik markerow wykonania procedury
    for needed in ("LBK_Sim", "LBK_Markers"):
        if needed not in by_name:
            raise SystemExit(f"BRAK STRUMIENIA: {needed}")
    markers = [str(item[0]) for item in by_name["LBK_Markers"][0]["time_series"]]
    counts = Counter({
        "stim:onset": sum(m.startswith("stim:onset") for m in markers),
        "stim:offset": sum(m.startswith("stim:offset") for m in markers),
        "adaptation:": sum(m.startswith("adaptation:") for m in markers),
    })
    for key, count in counts.items():
        print(f"{key} {count}")
    if counts["stim:onset"] == counts["stim:offset"] == 32 and counts["adaptation:"] == 0:
        print("OK: pelny zapis 2 + 30 prob, adaptacja wylaczona")
    else:
        print("UWAGA: wynik rozni sie od oczekiwanego testu L1 adaptacja=nie")


if __name__ == "__main__":
    main()
