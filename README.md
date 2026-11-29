# LBK P3 – „Qualia, barwa i subiektywne doświadczenie” (QBS01) · M2

Diana Kalinina (DK) – 164014 · Oleksandr Shamak (OS) – 161578 · pakiet P3 „Obraz, ocena, pobudzenie”

**Podział wkładu M2:** OS – kod eksperymentu, LSL, adaptacja i techniczne testy DEMO; DK – redakcja Build Book, instrukcje, pełny test L1 na macOS, analiza CSV/XDF i raport wyników. Szczegóły w rozdziale 0 oraz w krokach 8.5–8.6 Build Booka.

**GitHub:** https://github.com/dklnNn/LBK-P3 · **M2:** https://github.com/dklnNn/LBK-P3/releases/tag/M2 (po utworzeniu tagu).

Eksperyment PsychoPy badania głównego: trening (2 próby) + blok główny (30 prób z listy L1–L4: bodźce A–D barwne i achromatyczne, obraz 4000 ms → szary ekran 1000 ms → SAM 1–9, przerwa po 15. próbie), znaczniki i EDA przez LSL do XDF, rozpoznawanie stanu, wskaźnik jakości sygnału i reguły adaptacji z wyłącznikiem. Pełna dokumentacja: **[BUILD_BOOK.md](BUILD_BOOK.md)** (rozdz. 1 – instalacja, 3 – budowa i uruchomienie).

**Ważne o protokole:** lista główna ma 30 prób (15 barwnych + 15 achromatycznych). Przy 8 wariantach nie da się uzyskać równej liczby powtórzeń każdego wariantu w pojedynczej liście, dlatego zastosowano 3–4 powtórzenia, a brakujące warianty rotują między L1–L4. To robocze rozwiązanie do zatwierdzenia przez LBK; nie zmieniano sekwencji ciepłe/zimne na trzy bloki. Plik DEMO i archiwalne zapisy pozostają krótkimi testami, **nie są dowodem wykonania pełnej 30-próbowej sesji**.

**Materiały LBK:** gotowe obrazy są w `experiment/stimuli/`, więc prezentacja źródłowa nie jest potrzebna do uruchomienia. Skrypt `tools/make_stimuli.py` służy tylko do ponownego wygenerowania obrazów z legalnie dostępnej kopii `Badania_EyeTracking.pptx` pobranej z kursu. Źródłowego PPTX nie dołączamy do paczki ani publicznego repozytorium bez zgody LBK.

## Wymagania

- Windows 10/11, **PsychoPy 2026.2.5** Standalone (Python 3.10, zawiera pylsl) – w przykładach zainstalowany w `D:\psychopy`
- **LabRecorder 1.18.0** (github.com/labstreaminglayer/App-LabRecorder)
- do osi czasu z XDF: `D:\psychopy\python.exe -m pip install -r overlay\requirements.txt`

## Uruchomienie (MouseGaze + symulator)

1. Symulator EDA → LSL (zostawić otwarte):
   ```
   D:\psychopy\python.exe lsl\sim_to_lsl.py --scenario mix --seed 20261123
   ```
2. PsychoPy → Builder → otworzyć `experiment\P3_QBS01.psyexp` → **Run**. Pojawia się okno startowe – **jeszcze nie klikać OK**.
3. LabRecorder → **Update** → zaznaczyć `LBK_Markers` i `LBK_Sim` **z własnego komputera** (w sieci mogą być strumienie innych zespołów o tej samej nazwie) → **Start**.
4. Okno startowe: `participant` = pseudonim (np. TEST-01), `session`, `grupa`, `lista` (L1–L4; **DEMO** = 8 prób do pokazu), `adaptacja` = tak / nie → **OK**.
5. Instrukcja: odczekać ok. 10 s (linia bazowa EDA) → spacja. Po każdym obrazie zaznaczyć 3 skale i nacisnąć spację.
6. Po „Dziękujemy”: LabRecorder **Stop**, symulator Ctrl+C.
7. Oś czasu: `D:\psychopy\python.exe overlay\timeline_xdf.py <plik.xdf>`

MouseGaze: wzrok = kursor myszy; **przytrzymanie prawego przycisku** = utrata śledzenia (test reguły R2 i artefaktu). Konsola Runnera = widok eksperymentatora (`[ADAPTACJA …]`, `[JAKOSC …]`). Klawisz `c` – wznowienie przy pauzie R2, `Esc` – przerwanie.

## Kontrola przed oddaniem (M2)

1. `D:\psychopy\python.exe tools\check_lists_m2.py` – kontrola plików i referencji w `.psyexp`.
2. `D:\psychopy\python.exe experiment\test_adaptation.py` – test reguł R1–R4.
3. Przetestować na Windows w PsychoPy `lista = L1` i `adaptacja = nie`: powinny wystąpić 2 próby treningowe, 30 głównych, jedna pauza po 15. i 0 adaptacji. Wykonać nagranie `LBK_Sim` + `LBK_Markers` w LabRecorder.
4. **Status (2026-11-29):** pełna próba `L1` została wykonana na MacBooku: 2 treningowe + 30 głównych, `adaptacja=nie`, 32/32 markery onset/offset, kompletny SAM, K1/K4/K5 spełnione. Dane: `experiment/data/*_2114.csv`, `sample_data/P3_QBS01_TEST-01_001_full_L1.xdf`. Raport: `docs/M2_raport_pelna_sesja.md`. Historyczne DEMO z `adaptacja=tak` pozostaje jako dowód działania reguł.
5. Po potwierdzeniu spójności na komputerze – commit i **tag M2**. Zmiana plików po utworzeniu tagu nie zmienia wersji oznaczonej tym tagiem.

## Zawartość

| Ścieżka | Co |
|---|---|
| `experiment/P3_QBS01.psyexp` | eksperyment (Builder) |
| `experiment/state.py` | rozpoznawanie stanu + wskaźnik jakości sygnału |
| `experiment/adaptation.py` | reguły adaptacji R1–R4 (wyłącznik: pole `adaptacja`) |
| `experiment/markers.py` | strumień znaczników `LBK_Markers` |
| `experiment/test_adaptation.py` | test reguł bez sprzętu (`WSZYSTKIE TESTY OK`) |
| `experiment/conditions/` | `trening.csv`, `lista_L1…L4.csv`, `lista_DEMO.csv` |
| `experiment/stimuli/` | bodźce A–D, wersje `_achro`, obrazy treningowe |
| `tools/make_stimuli.py`, `tools/make_lists.py` | odtworzenie bodźców i list z materiałów LBK |
| `lsl/sim_to_lsl.py` | most symulator → LSL (`LBK_Sim`) |
| `overlay/timeline_xdf.py` | oś czasu EDA + znaczniki + adaptacje z XDF |
| `sample_data/` | wyniki testów (symulator + MouseGaze) |
| `docs/` | tabela reguł, materiały M1, KL-D, zrzuty |

Dane z aparatury LBK nie trafiają do repozytorium.
