# M2 – raport z pełnej sesji kontrolnej L1

**Pakiet:** P3 – QBS01 „Qualia, barwa i subiektywne doświadczenie”  
**Data:** 2026-11-29  
**Test wykonała i udokumentowała:** DK  
**Środowisko:** MacBook Air, PsychoPy, MouseGaze, symulator `mix` (4 Hz, seed `20261123`), LSL i LabRecorder.  
**Status:** zweryfikowany zapis testowy z wyłączoną adaptacją, nie sesja z aparaturą LBK.

## Parametry

`participant=TEST-01`, `session=001`, `grupa=artysci`, `lista=L1`, `adaptacja=nie`. Dwie próby treningowe, następnie 30 prób głównych z pauzą po 15. próbie (pauza z danych **63,74 s**). W każdym trialu obraz 4000 ms, ekran szary 1000 ms i trzy odpowiedzi SAM (walencja, pobudzenie, dominacja) w skali 1–9.

## Pliki

- `sample_data/P3_QBS01_TEST-01_001_full_L1.xdf` – strumienie `LBK_Sim` i `LBK_Markers`.
- `experiment/data/P3_QBS01_TEST-01_001_2026-11-29_2114.csv` – dane PsychoPy (32 wiersze prób, w tym 2 treningowe i 30 głównych; oprócz nich 3 wiersze techniczne).
- `experiment/data/P3_QBS01_TEST-01_001_2026-11-29_2114_markers.csv` – kopia 243 markerów.
- `experiment/data/P3_QBS01_TEST-01_001_2026-11-29_2114.hdf5` – dane MouseGaze/ioHub.

## Wyniki

| Kryterium | Wynik | Status |
|---|---|---|
| K1 – ekspozycja | 3995,4–4012,5 ms, 32 obrazy | SPEŁNIONE |
| K4 – adaptacja wyłączona | 0 `adaptation:`; 1–3 ms przed obrazem | SPEŁNIONE |
| K5 – kompletność | 32 onset i 32 offset; komplet SAM; 32 `qc_flag=ok` | SPEŁNIONE |
| XDF `LBK_Sim` | 2299 próbek, 574,5 s (`LBK_Sim_P3`) | zapisany |
| XDF `LBK_Markers` | 243 próbki, 552,0 s (`LBK_Markers_P3`) | zapisany |

Przebieg z **włączoną adaptacją** i markerami R1–R4 testowano wcześniej na krótkiej liście `DEMO`; osobny plik `sample_data/P3_QBS01_TEST-01_001_demo.xdf` oraz wykres `docs/img/m2_timeline_demo.png`. Pełny zapis L1 służy do pokazania zgodności procedury, dokładności czasowej i wyłącznika. Nie należy traktować braku markerów `adaptation:` jako błędu w tym teście.

## Jak odtworzyć kontrolę (Windows i macOS)

Z katalogu projektu, w środowisku Python z bibliotekami `pandas` i `pyxdf`:

```bash
python tools/check_session.py experiment/data/P3_QBS01_TEST-01_001_2026-11-29_2114.csv
python tools/check_xdf_m2.py sample_data/P3_QBS01_TEST-01_001_full_L1.xdf
```

Pierwszy skrypt powinien wyświetlić `K1`, `K4`, `K5` jako `SPELNIONE`. Drugi powinien wyświetlić oba strumienie, 32 markerów początku i końca obrazu oraz zero markerów adaptacji.

**Ograniczenia:** wyniki dotyczą testu lokalnego na symulatorze. Przed M3 potrzebna jest sesja z EyeLogic i GSR/EDA w LBK, a ostateczne rozstrzygnięcia protokołu należy potwierdzić z prowadzącym.
