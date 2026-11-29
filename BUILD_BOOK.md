# BUILD BOOK – pakiet P3 „Obraz, ocena, pobudzenie”, badanie QBS01

**Etap:** M2 – Eksperyment i obrona · **Data aktualizacji:** 2026-11-29  
**Zakres:** rozdziały 0–8, 10, 14 i 15 (wersja robocza M2). Rozdziały 9, 11–13 i 16 – w M3.

## 0. Metryczka
- **Pakiet:** P3 – Obraz, ocena, pobudzenie.
- **Badanie główne:** „Qualia, barwa i subiektywne doświadczenie” (kod QBS01). **Badanie drugie:** „Reklama spod ręki człowieka czy algorytmu?” (poza zakresem M2).
- **Protokół badania głównego:** `Badania_EyeTracking.pptx`, slajdy 3–14 oraz 22 (na slajdzie tytułowym oznaczenie „2025”); uzupełniająco plakat `Badanie_Eyetracking_Qualia_Barwa_i_Subiektywne_Doswiadczenie_2026.jpeg` (kod QBS01, „2026”). Obowiązująca wersja wymaga potwierdzenia LBK (pyt. 14.22). Materiały źródłowe są dostępne na platformie kursu LBK; nie są dołączane do tego pakietu. Gotowe bodźce znajdują się w `experiment/stimuli/`.
- **Zespół:** DK – Diana Kalinina - 164014; OS - Oleksandr Shamak - 161578.
- **Podział pracy w M2:** **OS** – opracowanie techniczne i implementacja eksperymentu PsychoPy (rozdz. 3–5), integracja LSL i symulatora (6), klasyfikacja stanu, jakość sygnału i adaptacja (7–8), techniczne testy DEMO oraz format danych (10). **DK** – przygotowanie, redakcja i weryfikacja dokumentacji odtworzeniowej (Build Book, rozdz. 0–8, 10, 14–15), opis mapy protokołu, pytania do LBK, instrukcje uruchomienia i materiały do obrony, odtworzenie pełnej sesji na macOS (2 próby treningowe i 30 głównych), zapis CSV/XDF i sprawdzenie K1/K4/K5 (krok 8.6). **DK/OS** – wspólne uzgodnienie i sprawdzenie poprawek list do 30 prób, dokumentacji oraz zgodności z protokołem. Przy każdym kroku oddzielamy wkład techniczny od redakcji dokumentacji; zespół powinien potwierdzić ostateczne autorstwo.
- **Sposób oznaczania wkładu:** „opracowanie techniczne” oznacza przygotowanie kodu, konfiguracji i testów; „redakcja dokumentacji” oznacza przygotowanie opisu, instrukcji i weryfikację odtwarzalności. Nie oznacza to równego podziału każdej linijki kodu. Kroki testowe DK (8.6) są opisane oddzielnie.
- **Repozytorium:** https://github.com/dklnNn/LBK-P3  
- **Wersja do oddania M2:** tag `M2` · https://github.com/dklnNn/LBK-P3/releases/tag/M2
- **Stanowisko, na którym zbudowano i przetestowano M2:** Windows 11 Pro 10.0.22631, ekran 1536×864 (skalowanie 125 %), okno testowe 1280×720 (ok. 45 kl./s). **PsychoPy 2026.2.5** (Standalone, Python 3.10.11), pylsl 1.18.6, pyxdf 1.18.0, LabRecorder 1.18.0.
- **Stanowisko z KL-A:** MacBook Air 13″ (M5), macOS Tahoe 26.6, 2560 × 1664 px, 60 Hz; PsychoPy 2025.2.4beta przez Rosetta 2; Python 3.9.6. Wersja PsychoPy do ujednolicenia (pyt. 14.5) – eksperyment M2 wymaga 2026.2.5.
- **Stanowisko laboratoryjne LBK:** Windows; rozdzielczość, odświeżanie i Monitor Center – do uzupełnienia na sesji integracyjnej (krok 1.6).
- **Aparatura LBK:** EyeLogic (wzrok), GSR/EDA, ECG, oddech. Wersje sterowników – do sprawdzenia w LBK.
- **Ziarno losowania:** brak losowania w trakcie sesji (listy deterministyczne, rozdz. 4); obrazy treningowe generowane z ziarnem 20261130 / 20261131; symulator w testach `--seed 20261123`.

## 1. Instalacja od zera

Docelowy czytelnik: osoba znająca Pythona, przy czystym komputerze z Windows (stanowisko LBK). Wszystkie polecenia uruchamia się w PowerShell z folderu repozytorium (`LBK-P3`).

### Krok 1.1 – PsychoPy 2026.2.5 (Windows)
**Opracowanie techniczne:** OS · **Redakcja dokumentacji:** DK · **Data:** 2026-11-29
- **Cel:** zainstalować tę samą wersję PsychoPy, w której zbudowano `experiment/P3_QBS01.psyexp`.
- **Gdzie:** psychopy.org → Download → **StandalonePsychoPy 2026.2.5** dla Windows (Python 3.10). Instalacja testowa: `D:\psychopy` (dowolny folder bez polskich znaków).
- **Ustawienia:** instalator domyślny. Wersja Pythona w środku: **3.10.11**.
- **Jak sprawdzić:** `D:\psychopy\python.exe -c "import psychopy; print(psychopy.__version__)"` → `2026.2.5`.
- **Typowe problemy:** skrót z menu Start może wywołać `Scripts\psychopy.exe` i błąd **„uv trampoline failed to canonicalize script path”**. Obejście: skrót do `D:\psychopy\pythonw.exe` z argumentem `-m psychopy_app` (albo uruchomienie tego polecenia w PowerShell). Na Macu zespół używał 2025.2.4 – plik `.psyexp` zapisano w 2026.2.5, więc w LBK należy użyć 2026.2.5 (pyt. 14.5).

### Krok 1.2 – pylsl (LSL w Pythonie PsychoPy)
**Opracowanie techniczne:** OS · **Redakcja dokumentacji:** DK · **Data:** 2026-11-29
- **Cel:** eksperyment wysyła znaczniki i odczytuje EDA przez LSL.
- **Gdzie:** pylsl jest dołączony do PsychoPy 2026.2.5 (nie trzeba instalować).
- **Jak sprawdzić:** `D:\psychopy\python.exe -c "import pylsl; print(pylsl.__version__)"` → `1.18.6`.

### Krok 1.3 – LabRecorder 1.18.0
**Opracowanie techniczne:** OS · **Redakcja dokumentacji:** DK · **Data:** 2026-11-29
- **Cel:** nagrywanie wszystkich strumieni LSL do jednego pliku XDF.
- **Gdzie:** github.com/labstreaminglayer/App-LabRecorder → Releases → `LabRecorder-1.18.0-Win_amd64.zip`; rozpakować do folderu bez spacji w nazwie.
- **Jak sprawdzić:** uruchomić `LabRecorder.exe` → okno z listą strumieni (pusta, dopóki nic nie nadaje).
- **Typowe problemy:** przy pierwszym uruchomieniu (oraz po przeniesieniu folderu) Windows pyta o dostęp do sieci. Do nagrywania na jednym komputerze dostęp sieciowy nie jest potrzebny – można anulować; na stanowisku z kilkoma komputerami decyzję podejmuje administrator LBK.

### Krok 1.4 – Biblioteki nakładki (odczyt XDF, wykresy)
**Opracowanie techniczne:** OS · **Redakcja dokumentacji:** DK · **Data:** 2026-11-29
- **Cel:** skrypt `overlay/timeline_xdf.py` (oś czasu z XDF).
- **Ustawienia:** `D:\psychopy\python.exe -m pip install -r overlay\requirements.txt` (pyxdf 1.18.0, matplotlib 3.10.9, pandas 2.3.3).
- **Jak sprawdzić:** `D:\psychopy\python.exe -c "import pyxdf; print(pyxdf.__version__)"` → `1.18.0`.

### Krok 1.5 – Bodźce i pliki warunków
**Opracowanie techniczne:** OS · **Redakcja dokumentacji:** DK · **Data:** 2026-11-29
- **Cel:** odtworzyć `experiment/stimuli/` i `experiment/conditions/` z materiałów LBK.
- **Ustawienia:**
  1. Wypakować repozytorium z gotowymi plikami PNG w `experiment/stimuli/` (10 obrazów), nie trzeba mieć źródłowego PPTX do uruchomienia.
  2. W PowerShell z katalogu repozytorium: `D:\psychopy\python.exe tools\make_lists.py`.
  3. **Opcjonalne odtworzenie bodźców:** po uzyskaniu oryginalnej prezentacji z kursu LBK uruchomić `D:\psychopy\python.exe tools\make_stimuli.py "C:\sciezka\do\Badania_EyeTracking.pptx"`. Nie umieszczamy plików źródłowych w repozytorium bez zgody LBK.
- **Jak sprawdzić:** w `experiment/stimuli/` jest 10 plików PNG 1920×1080 (A–D, A–D `_achro`, `P3_trening_1/2`); w `experiment/conditions/` – `trening.csv` (2 wiersze), `lista_L1…L4.csv` (po 30 wierszy), `lista_DEMO.csv` (8 wierszy).

### Krok 1.6 – Monitor (stanowisko LBK)
**Opracowanie techniczne:** OS · **Redakcja dokumentacji:** DK · **Data:** 2026-11-29
- **Cel:** zgodność z protokołem: 24″, 1920×1080, 60 Hz, odległość 60 cm (sl. 22).
- **Gdzie:** PsychoPy → Tools → Monitor Center → nowy profil `LBK_24`: rozdzielczość 1920×1080, szerokość ekranu w cm (zmierzyć), odległość 60 cm.
- **Status:** do uzupełnienia na sesji w LBK (wartości zmierzone). Na komputerze testowym: 1536×864 (skalowanie 125 %), ok. 45 kl./s w oknie.
- **Jak sprawdzić:** w logu PsychoPy po starcie `Measured refresh rate` ≈ 60 Hz.

## 2. Mapa protokół → PsychoPy

### Krok 2.1 – Źródła protokołu badania głównego
**Opracowanie dokumentacji:** DK · **Analiza merytoryczna:** OS · **Data:** 2026-11-23
- **Cel:** ustalić, które pliki pakietu P3 są protokołem badania głównego (QBS01).
- **Gdzie:** folder „Pakiet P3 – materiały badań LBK”.

| Plik | Co zawiera | Data / wersja |
|---|---|---|
| `Badania_EyeTracking.pptx` | protokół badania głównego: slajdy 3–14 (hipotezy, projekt, grupa, bodźce A–D, ankieta, analiza) i 22 (sprzęt); slajdy 15–21 – badanie drugie | slajd 1: „PROJEKT BADAWCZY · 2025”, brak daty pliku w treści |
| `Badanie_Eyetracking_Qualia_Barwa_i_Subiektywne_Doswiadczenie_2026.jpeg` | plakat rekrutacyjny, kod badania **QBS01**, ok. 35 min, kryteria | 2026 |
| `Bodziec A.PNG` … `Bodziec D.PNG` | podgląd bodźców (ok. 715×476 / 594×476 px) | – |
| `Zalacznik_A/B/D_*.docx`, `Badanie9_*` | dotyczą **badania drugiego** (Badanie 9 – reklama AI/człowiek), nie badania głównego | – |

Bodźce w eksperymencie wzięto z oryginałów w prezentacji (slajdy 9–12, 1536×1024 i ok. 1400×1122 px), bo pliki `Bodziec *.PNG` mają niską rozdzielczość.
- **Jak sprawdzić:** slajd 3 prezentacji ma tytuł „BADANIE 1 – Qualia, Barwa i Subiektywne Doświadczenie”; załączniki A, B, D mają w nagłówku „Badanie 9”.

### Krok 2.2 – Mapa element protokołu → routine/komponent → parametry → status
**Opracowanie dokumentacji:** DK · **Analiza merytoryczna:** OS · **Data:** 2026-11-23
- **Cel:** każdy ekran/węzeł protokołu ma odpowiednik w eksperymencie P3 (`experiment/P3_QBS01.psyexp`) albo opisane odstępstwo.
- **Gdzie:** Builder → Flow: `instrukcja` → pętla `trening` [`obraz` → `szary` → `sam`] → `koniec_treningu` → pętla `trials` [`gate` → `obraz` → `szary` → `sam` → `pauza`] → `koniec`.

| # | Element protokołu (źródło) | Routine / komponent | Parametry | Status |
|---|---|---|---|---|
| 1 | Świadoma zgoda (sl. 7 – kryteria włączenia) | brak | – | **odstępstwo – do dodania**: ekran zgody w eksperymencie (wymóg KL-G); treść zgody dla badania głównego nie jest w pakiecie (Zał. B dotyczy Badania 9) → pyt. 14.18 |
| 2 | Screening: test Ishihary, kwestionariusz CSS-15 (sl. 6) | brak (poza PsychoPy) | – | **do decyzji LBK** – na papierze przed sesją czy w eksperymencie? → pyt. 14.11 |
| 3 | Dane uczestnika: podgrupa Artyści / STEM / Kontrolna (sl. 7) | okno startowe (`Experiment info`) | participant, session, **grupa**, lista, adaptacja | **zgodne (M2)** – pole `grupa` dodane; kod osoby tylko pseudonim |
| 4 | Kalibracja eye-trackera 9-punktowa (sl. 6) | brak (MouseGaze nie wymaga) | – | **do dodania** komponent kalibracji ioHub/EyeLogic przed instrukcją; walidacja – kryterium nieokreślone → pyt. 14.10 |
| 5 | Instrukcja: swobodna eksploracja wzrokowa (sl. 6) | `instrukcja` (`instr_text`, `instr_key`) | tekst własny, klawisz `space`; tu liczona linia bazowa EDA (pierwsze 10 s dobrych próbek) | **zgodne** (treść instrukcji nie jest podana w protokole – do zatwierdzenia → pyt. 14.17) |
| 6 | Bodziec, ekspozycja 4 s (sl. 6, 22) | `obraz` / `stim` (Image) | 4000 ms (= 240 klatek przy 60 Hz), `size (1.7778, 1)` w jednostkach `height`, obraz 1920×1080 z szarym tłem; znaczniki `stim:onset`/`stim:offset` na odświeżeniu ekranu | **zgodne** (zmierzone 3992–4019 ms przy ok. 45 kl./s w oknie; w LBK zmierzyć przy 60 Hz) |
| 7 | ISI 1 s, szary ekran (sl. 6) | `szary` / `blank` | 1000 ms, tło `[0,0,0]` rgb (= szary 128) | **zgodne**; jasność/kolor szarego ekranu nie są określone → pyt. 14.15 |
| 8 | Bodźce A–D: pejzaż ciepły/zimny, twarz ciepła/zimna (sl. 8) | plik warunków `conditions/lista_L1…L4.csv` | kolumny `stim_id, image, kategoria, tonacja`; pliki `stimuli/P3_A..D_*.png` | **zgodne co do zestawu**; niezgodność z deklaracją „identyczne strukturalnie” → pyt. 14.6 |
| 9 | 30 prób × (4 s + 1 s) (sl. 6) | pętla `trials` (sequential, nReps 1), `conditions/lista_L1…L4.csv` | 30 prób (15 barwnych + 15 achromatycznych); 3–4 powtórzenia wariantu | **zgodne co do liczby prób**; rozkład wariantów roboczy, do zatwierdzenia przez LBK → pyt. 14.7, 14.23 |
| 10 | Warunek kontrolny: wersje achromatyczne (sl. 6, H4) | `stimuli/*_achro.png`, kolumna `wariant` | `tools/make_stimuli.py`, luminancja Y zachowana; cykle barwne/achromatyczne naprzemiennie | **zrealizowane roboczo (M2)** → pyt. 14.8 |
| 11 | Kontrbalansowanie – kwadraty łacińskie (sl. 6) | pole `lista` w oknie startowym | listy L1–L4 z kwadratu łacińskiego (`tools/make_lists.py`) | **zrealizowane roboczo (M2)**; przypisanie list → pyt. 14.9 |
| 12 | Pauza po 15 próbach (sl. 6) | routine `pauza` (kolumna `pauza_po`) | po próbie 15, tempo uczestnika (spacja), `pauza_s` | **zgodne co do miejsca pauzy**; długość wymaga decyzji LBK → pyt. 14.7 |
| 13 | Ankieta SAM 9-stopniowa: walencja, pobudzenie, dominacja (sl. 6, 13) | `sam` / `sam_val`, `sam_aro`, `sam_dom` (Slider) | ticks 1–9, opisy słowne na końcach, zakończenie spacją po zaznaczeniu 3 skal | **odstępstwo**: SAM po każdym obrazie, a protokół mówi raz „po każdym bloku bodźców” (sl. 6), raz o reakcji „na obraz” (sl. 13); brak piktogramów SAM → pyt. 14.12 |
| 14 | Ankieta post-experimentum – Blok B (Likert 1–7, 4 pozycje) (sl. 13) | brak | – | **do dodania** (Slider 1–7); czy po każdym obrazie, czy raz na końcu → pyt. 14.13 |
| 15 | Blok C – pytania otwarte (2) (sl. 13) | brak | – | **do dodania** (Textbox); j.w. → pyt. 14.13 |
| 16 | Blok D – metapoznanie (2 pytania, bez skali) (sl. 13) | brak | – | **do dodania**; format odpowiedzi nieokreślony → pyt. 14.13 |
| 17 | Sonda uwagowa dot-probe – czas reakcji (sl. 6) | brak | – | **do decyzji LBK**: brak opisu procedury → pyt. 14.14 |
| 18 | GSR – pobudzenie (sl. 6, 22: Shimmer3 GSR+) | `state.py` (LSL `LBK_Sim` lokalnie), LabRecorder → XDF | strumień Physio, 4 Hz w symulatorze | **zgodne lokalnie**; urządzenie, nazwa strumienia i częstotliwość w LBK nieznane → pyt. 14.4 |
| 19 | Eye-tracker ≥ 120 Hz, dokładność < 0,5° (sl. 22: Tobii / EyeLink) | ustawienia eksperymentu → Eyetracking: MouseGaze (lokalnie) / EyeLogic (LBK) | ioHub; `et_start` / `et_stop` (Eyetracker Record) | **odstępstwo** – w LBK jest EyeLogic, nie Tobii/EyeLink → pyt. 14.16 |
| 20 | Monitor 24", 1920×1080, 60 Hz, 60 cm (sl. 22) | ustawienia okna + Monitor Center | okno 1920×1080, pełny ekran, jednostki `height` | **do ustawienia** profilu w Monitor Center na stanowisku LBK |
| 21 | AOI-1…AOI-4: centrum, tło górne, tło dolne, peryferie (sl. 8) | brak (analiza poza eksperymentem / ROI) | – | **do uzupełnienia**: brak współrzędnych AOI dla badania głównego → pyt. 14.19 |
| 22 | Łączny czas ~35 min z przerwami (sl. 6, plakat) | – | sama część bodźcowa: 30 × 5 s = 2,5 min + SAM | **niespójność** – czym wypełnione jest 35 min → pyt. 14.7 |
| 23 | (poza protokołem) warstwa adaptacyjna | `gate` (`gate_code`, `gate_text`) | tylko między próbami; wyłącznik `adaptacja = tak/nie`; R1–R4 | **dodatek zgodny z zasadą nienaruszalności** – nie zmienia ekspozycji, kolejności ani treści |
| 24 | Zakończenie | `koniec` (`end_text`, `et_stop`) | 3 s, tekst własny | **zgodne**; brak treści debriefingu dla badania głównego |
| 25 | (wymóg M2) trening | pętla `trening`, `conditions/trening.csv`, `koniec_treningu` | 2 próby, obrazy neutralne `P3_trening_1/2.png` | **dodatek (M2)** – protokół nie opisuje treningu → pyt. 14.23 |

- **Jak sprawdzić:** otwórz `experiment/P3_QBS01.psyexp` w Builderze; każda routine z kolumny 3 istnieje we Flow, a parametry (np. `stim` → Stop: duration 4.0 s, `blank` → 1.0 s) są zgodne z tabelą.
- **Typowe problemy:** status „do dodania” oznacza element protokołu jeszcze niezaimplementowany (plan do M2), nie błąd.

## 3. Budowa eksperymentu krok po kroku

Plik: `experiment/P3_QBS01.psyexp` (Builder). Moduły Pythona w tym samym folderze: `markers.py`, `state.py`, `adaptation.py`.

### Krok 3.1 – Ustawienia eksperymentu
**Opracowanie techniczne:** OS · **Redakcja dokumentacji:** DK · **Data:** 2026-11-29
- **Gdzie:** Builder → ikona koła zębatego (Experiment Settings).
- **Ustawienia:**
  - *Basic → Experiment info:* `participant` (pseudonim, domyślnie `TEST-01`), `session` (`001`), `grupa` (artysci / STEM / kontrolna), `lista` (L1, L2, L3, L4, DEMO), `adaptacja` (tak / nie – **wyłącznik**).
  - *Screen:* Full-screen window = tak, Window size = [1920, 1080], Units = `height`, kolor tła `[0,0,0]` rgb (szary 128).
  - *Input:* Keyboard backend = **ioHub** (wymagane przy eye-trackerze).
  - *Eyetracking:* Device = **MouseGaze** (lokalnie) / EyeLogic (LBK); MouseGaze: Move = Continuous, **Blink button = RIGHT_BUTTON** (przytrzymanie prawego przycisku = utrata śledzenia).
  - *Data:* Data filename = `u'data/P3_QBS01_%s_%s_%s' % (expInfo['participant'], expInfo['session'], data.getDateStr(format='%Y-%m-%d_%H%M'))`; zapis: wide CSV, **hdf5 = tak** (dane wzroku ioHub).
- **Jak sprawdzić:** po uruchomieniu w `experiment/data/` powstaje `P3_QBS01_TEST-01_001_RRRR-MM-DD_GGMM.csv`, `.log`, `.psydat`, `.hdf5` oraz `…_markers.csv`.

### Krok 3.2 – Flow
**Opracowanie techniczne:** OS · **Redakcja dokumentacji:** DK · **Data:** 2026-11-29
- **Gdzie:** Builder → Flow.
- **Ustawienia:** `instrukcja` → pętla **`trening`** [`obraz` → `szary` → `sam`] → `koniec_treningu` → pętla **`trials`** [`gate` → `obraz` → `szary` → `sam` → `pauza`] → `koniec`.
  - pętla `trening`: sequential, nReps 1, Conditions = `conditions/trening.csv`;
  - pętla `trials`: sequential, nReps 1, Conditions = `$'conditions/lista_%s.csv' % expInfo['lista']` (lista z okna startowego).
  - Routines `obraz`, `szary`, `sam` są wspólne dla obu pętli; faza jest rozpoznawana w kodzie przez `currentLoop.name`.
- **Jak sprawdzić:** CSV ma 2 wiersze z `faza = trening` i 30 (DEMO: 8) z `faza = glowna`.

### Krok 3.3 – `instrukcja` (start, moduły LBK, linia bazowa)
**Opracowanie techniczne:** OS · **Redakcja dokumentacji:** DK · **Data:** 2026-11-29
- **Komponenty:** `lbk_setup` (Code), `et_start` (Eyetracker Record, Start Only), `instr_text` (Text), `instr_key` (Keyboard, `space`).
- **Code `lbk_setup`:**
  - *Before Experiment:* `import markers`, `from state import StateEstimator`, `from adaptation import Adaptation`, `markers.open_outlet()` – strumień `LBK_Markers` powstaje **przed oknem startowym**, żeby LabRecorder złapał `exp:start`.
  - *Begin Experiment:* `adapt_on = expInfo['adaptacja'] == 'tak'`; `state = StateEstimator(use_physio=True, eyetracker=eyetracker, on_change=…)` (szuka strumienia `LBK_Sim` do 3 s); `adapt = Adaptation(enabled=adapt_on, …)`; znacznik `exp:start|study=P3|badanie=QBS01|participant=…|session=…|group=…|list=…|adaptation=0/1`; w konsoli konfiguracja (`[LBK] adaptacja = TAK | strumien EDA: jest | eye-tracker: jest`).
  - *Each Frame:* `state.tick()` – w czasie instrukcji zbiera się linia bazowa EDA (pierwsze 10 s dobrych próbek).
  - *End Routine:* `block:start|block=trening`. *End Experiment:* `exp:end`, zapis `…_markers.csv`.
- **Jak sprawdzić:** w konsoli Runnera linia `[LBK] … strumien EDA: jest` (gdy działa symulator).

### Krok 3.4 – `obraz` (bodziec 4000 ms)
**Opracowanie techniczne:** OS · **Redakcja dokumentacji:** DK · **Data:** 2026-11-29
- **Komponenty (kolejność ważna):** `obraz_code` (Code) → `stim` (Image) → `obraz_timer` (Code).
- **`stim`:** Image = `$image` (set every repeat), Size = `(1.7778, 1)` (`height`, pełny ekran 16:9), Start 0 s, Stop **duration 4.0 s**.
- **`obraz_code`:** Begin Routine – `faza`, `trial_n = currentLoop.thisN + 1`, znacznik `trial:start|phase=…|trial=…|stim=…|variant=…`, `stim:onset` przez `win.callOnFlip` (dokładnie w chwili odświeżenia ekranu). Each Frame – `state.tick()`, licznik klatek z ważnym wzrokiem (do `gaze_valid_pct`), przy utracie śledzenia ≥ 0,5 s **tylko** znacznik `artifact:tracking_loss` i kolumna `tracking_loss_stim = 1` (ekspozycja bez zmian).
- **`obraz_timer`:** Begin Routine – `routineTimer.reset()`. Musi być **pod** `stim`: obraz jest już załadowany, więc 4000 ms liczy się od zakończenia ładowania PNG. Bez tego ekspozycja wynosiła ok. 3910 ms.
- **Jak sprawdzić:** różnica `stim:offset − stim:onset` w znacznikach = 4000 ms ± 1 klatka (kryterium K1).

### Krok 3.5 – `szary` (ISI 1000 ms) i wskaźnik jakości
**Opracowanie techniczne:** OS · **Redakcja dokumentacji:** DK · **Data:** 2026-11-29
- **Komponenty:** `szary_code` (Code), `blank` (Text pusty, duration 1.0 s).
- **`szary_code`:** Begin – `stim:offset` przez `win.callOnFlip`. End – wskaźnik jakości próby (rozdz. 7): `gaze_valid_pct`, `eda_valid_pct`, `qc_flag` → kolumny CSV, znacznik `quality|…` i linia w konsoli `[JAKOSC] glowna 3: wzrok 100% | EDA 95% | qc=ok`.

### Krok 3.6 – `sam` (3 skale SAM 1–9)
**Opracowanie techniczne:** OS · **Redakcja dokumentacji:** DK · **Data:** 2026-11-29
- **Komponenty:** `sam_val`, `sam_aro`, `sam_dom` (Slider: ticks 1–9, granularity 1, Force end = nie, size (1.2, 0.04)), teksty pytań, `sam_hint`, `sam_code`.
- **`sam_code`:** co klatkę `sam_kb.getKeys(['space'], waitRelease=True)`; routine kończy się dopiero, gdy zaznaczono **wszystkie 3** skale i naciśnięto spację (spacja wcześniej jest ignorowana). End – znaczniki `resp|q=SAM_valence|val=…|rt=…|phase=…|trial=…`.
- **Typowe problemy:** `waitRelease=False` gubiło krótkie naciśnięcia (wspólny bufor klawiatury ioHub) – dlatego `True`.

### Krok 3.7 – `gate` (miejsce adaptacji) i `pauza`
**Opracowanie techniczne:** OS · **Redakcja dokumentacji:** DK · **Data:** 2026-11-29
- **`gate`** (tylko w pętli `trials`, przed obrazem): `adapt.gate_begin()`; gdy zwraca `skip` → `continueRoutine = False` (0 klatek – przebieg wg protokołu). Szczegóły w rozdz. 8.
- **`pauza`** (po `sam`): działa tylko w wierszu z `pauza_po = 1` (po próbie 15; w DEMO po 4). Tekst „Przerwa… naciśnij SPACJĘ”, znaczniki `pause:start` / `pause:end`, kolumna `pauza_s`.
- **Jak sprawdzić:** w L1 przerwa pojawia się raz, po 15. ocenie SAM.

### Krok 3.8 – `koniec_treningu`, `koniec`
**Opracowanie techniczne:** OS · **Redakcja dokumentacji:** DK · **Data:** 2026-11-29
- `koniec_treningu`: tekst + spacja; znaczniki `block:end|block=trening`, `block:start|block=1|list=…`.
- `koniec`: `block:end|block=1`, `et_stop` (Stop Only), tekst 3 s.

### Krok 3.9 – Uruchomienie (MouseGaze + symulator)
**Opracowanie techniczne:** OS · **Redakcja dokumentacji:** DK · **Data:** 2026-11-29
1. PowerShell 1: `D:\psychopy\python.exe lsl\sim_to_lsl.py --scenario mix --seed 20261123` (zostawić otwarte).
2. PsychoPy → Builder → otworzyć `experiment/P3_QBS01.psyexp` → Run. Pojawia się okno startowe – **jeszcze nie klikać OK**.
3. LabRecorder → Update → zaznaczyć `LBK_Markers` i `LBK_Sim` → plik np. `sample_data\P3_QBS01_TEST-01_001.xdf` → Start.
4. Okno startowe: participant `TEST-01`, session `001`, grupa, lista `L1` (pokaz: `DEMO`), adaptacja `tak` → OK.
5. Na instrukcji odczekać ok. 10 s (linia bazowa EDA), spacja.
6. Po „Dziękujemy” – LabRecorder Stop, symulator Ctrl+C.
- **Jak sprawdzić:** `D:\psychopy\python.exe overlay\timeline_xdf.py sample_data\P3_QBS01_TEST-01_001.xdf` → PNG z osią czasu (EDA, obrazy, adaptacje).
- **Weryfikacja na macOS (DK, 2026-11-29):** z katalogu projektu `python3 -m venv .venv`, następnie `.venv/bin/python -m pip install pylsl pandas pyxdf`; uruchomić symulator w osobnym oknie: `PYLSL_LIB=/Library/Frameworks/lsl.framework/Versions/A/lsl .venv/bin/python lsl/sim_to_lsl.py --scenario mix --seed 20261123`. PsychoPy Standalone uruchomić z `PYLSL_LIB=/Library/Frameworks/lsl.framework/Versions/A/lsl /Applications/PsychoPy.app/Contents/MacOS/PsychoPy`. W LabRecorder wybrać `LBK_Sim` i `LBK_Markers`, rozpocząć zapis przed kliknięciem OK w PsychoPy i zatrzymać po ekranie końca. Potwierdzony przebieg: rozdział 8.6. Konfiguracja Windows z kroku 1 pozostaje podstawą odtwarzania w LBK.

## 4. Pliki warunków, listy, randomizacja

### Krok 4.1 – Kolumny plików warunków
**Opracowanie techniczne:** OS · **Redakcja dokumentacji:** DK · **Data:** 2026-11-29
- **Kolumny:** `proba` (1–30), `stim_id` (A…D lub A_achro…D_achro; trening T1/T2), `wariant` (barwny / achromatyczny / trening), `image` (ścieżka względna od `.psyexp`), `kategoria` (pejzaz / twarz), `tonacja` (ciepla / zimna), `cykl` (1–8), `pauza_po` (1 = przerwa po tej próbie).
- **Przykład (`lista_L2.csv`):**

| proba | stim_id | wariant | image | kategoria | tonacja | cykl | pauza_po |
|---|---|---|---|---|---|---|---|
| 1 | B | barwny | stimuli/P3_B_pejzaz_zimna.png | pejzaz | zimna | 1 | 0 |
| 2 | C | barwny | stimuli/P3_C_twarz_ciepla.png | twarz | ciepla | 1 | 0 |
| 5 | C_achro | achromatyczny | stimuli/P3_C_twarz_ciepla_achro.png | twarz | ciepla | 2 | 0 |

### Krok 4.2 – Listy L1–L4 (kwadrat łaciński)
**Opracowanie techniczne:** OS · **Redakcja dokumentacji:** DK · **Data:** 2026-11-29
- **Cel:** kontrbalansowanie kolejności (sl. 6) bez losowania w trakcie sesji.
- **Mechanizm (`tools/make_lists.py`):** **30 prób** w bloku głównym: 15 barwnych i 15 achromatycznych, ze stałą przerwą **po próbie 15**. Kolejność A–D oparto o wiersze kwadratu łacińskiego `ABCD / BCDA / CDAB / DABC`; pierwsze 6 cykli zawiera po 4 obrazy, a cykle 7 (barwne) i 8 (achromatyczne) po 3. Pomijana ostatnia pozycja obu końcowych cykli rotuje między listami L1–L4. W każdej liście każdy z ośmiu wariantów występuje 3 lub 4 razy; łącznie w czterech listach każdy występuje **15 razy**. Nie twierdzimy, że istnieje pełna równowaga liczby powtórzeń w jednej liście, bo 30 nie dzieli się przez 8. Pomijanie dwóch pozycji jest rozwiązaniem roboczym do zatwierdzenia przez LBK (14.7–14.9).
- **Ziarno losowania:** brak – kolejność deterministyczna (ten sam plik = ta sama kolejność).
- **Wybór listy:** pole `lista` w oknie startowym; przypisanie list uczestnikom – rotacja L1→L4 w obrębie grupy (do potwierdzenia, pyt. 14.9).
- **Status:** liczba prób i miejsce pauzy zgodne z wymaganiem protokołu; rozkład wariantów pozostaje propozycją zespołu do zatwierdzenia.
- **Jak sprawdzić:** `D:\psychopy\python.exe tools\check_lists_m2.py` → `LISTY M2 OK: 30 prób, pauza po 15, 15/15 wariantów`; test nie zastępuje pełnego przebiegu PsychoPy.

### Krok 4.3 – Trening i lista DEMO
**Opracowanie techniczne:** OS · **Redakcja dokumentacji:** DK · **Data:** 2026-11-29
- `trening.csv`: 2 próby na **neutralnych obrazach abstrakcyjnych** (`P3_trening_1/2.png`, generowane z ziarnem 20261130/20261131) – nie A–D, żeby nie eksponować bodźców badania przed blokiem głównym.
- `lista_DEMO.csv`: pierwsze 8 prób L1 (4 barwne + 4 achromatyczne), pauza po 4 – **tylko do pokazu i szybkich testów**, nie do zbierania danych.

### Krok 4.4 – Bodźce i wersje achromatyczne
**Opracowanie techniczne:** OS · **Redakcja dokumentacji:** DK · **Data:** 2026-11-29
- **Źródło:** oryginały ze slajdów 9–12 `Badania_EyeTracking.pptx` (1536×1024, ok. 1400×1122) – wyższa rozdzielczość niż `Bodziec *.PNG`.
- **Przetwarzanie (`tools/make_stimuli.py`):** skalowanie proporcjonalne do wysokości 1080 px (LANCZOS), środek kadru 1920×1080, tło szare 128.
- **Achromatyczne:** w każdym pikselu zachowana luminancja względna Y (sRGB → liniowe, wagi Rec.709), barwa usunięta. Sprawdzenie: średnie Y barwny / achromatyczny: A 0,1248 / 0,1247; B 0,0887 / 0,0887; C 0,2002 / 0,2002; D 0,1772 / 0,1772.
- **Status:** metoda robocza (pyt. 14.8).

## 5. Wzrok

### Krok 5.1 – MouseGaze (komputer domowy / pokaz)
**Opracowanie techniczne:** OS · **Redakcja dokumentacji:** DK · **Data:** 2026-11-29
- **Ustawienia:** Experiment Settings → Eyetracking → Device = MouseGaze; Move = Continuous (pozycja myszy = pozycja wzroku); Blink = RIGHT_BUTTON; Saccade threshold 0,5.
- **Symulacja utraty śledzenia:** przytrzymanie prawego przycisku myszy > 0,5 s.
- **Jak sprawdzić:** przytrzymanie podczas obrazu → w konsoli `utrata sledzenia w trakcie obrazu - artefakt, przebieg bez zmian`; podczas przerwy przed obrazem (przy adaptacji) → komunikat „Proszę patrzeć na ekran”.

### Krok 5.2 – Zapis i odczyt wzroku
**Opracowanie techniczne:** OS · **Redakcja dokumentacji:** DK · **Data:** 2026-11-29
- Zapis: ioHub → `experiment/data/<plik>.hdf5` (włączone w ustawieniach Data); `et_start` w `instrukcja`, `et_stop` w `koniec`.
- Odczyt w eksperymencie: `state.py` co klatkę `eyetracker.getPos()`; `None` = brak ważnej próbki.
- Wskaźnik: `gaze_valid_pct` = odsetek klatek ekspozycji z ważną próbką (rozdz. 7).

### Krok 5.3 – EyeLogic (stanowisko LBK)
**Opracowanie techniczne:** OS · **Redakcja dokumentacji:** DK · **Data:** 2026-11-29
- **Status:** do wykonania na sesji w LBK. Wymagana wtyczka PsychoPy dla EyeLogic (ioHub) i EyeLogic Server – wersje do wpisania w rozdz. 1. Zmiana w eksperymencie: Eyetracking → Device = EyeLogic (jedno ustawienie).
- **Kalibracja:** 9-punktowa (sl. 6) – komponent kalibracji ioHub do dodania przed `instrukcja`; kryterium walidacji – pyt. 14.10. MouseGaze kalibracji nie wymaga.
- **AOI:** AOI-1…4 opisane słownie (sl. 8); współrzędne – pyt. 14.19.

## 6. LSL i GSR

### Krok 6.1 – Strumienie
**Opracowanie techniczne:** OS · **Redakcja dokumentacji:** DK · **Data:** 2026-11-29

| Nazwa | Typ | Kanały | Częstotliwość | Źródło |
|---|---|---|---|---|
| `LBK_Markers` | Markers | 1, string | nieregularny | `experiment/markers.py` (PsychoPy) |
| `LBK_Sim` | Physio | 5, float32: hr [bpm], eda_us [µS], rr_ms [ms], focus [0–1], quality (1 ok / 0,5 noisy / 0 lost) | 4 Hz | `lsl/sim_to_lsl.py` |
| GSR/EDA LBK | do odczytania w LabRecorder | – | – | urządzenie LBK (pyt. 14.4) |

- Na stanowisku LBK: nazwę/typ/source_id strumienia GSR wpisuje się w `experiment/state.py` (`STREAM_NAME`, `STREAM_TYPE`, `STREAM_SOURCE_ID`), numer kanału EDA w `CH`.
- **Typowe problemy:** LSL widzi strumienie z **całej sieci lokalnej**. W teście 2026-11-29 LabRecorder nagrał dodatkowo `LBK_Sim` z innego komputera w sieci (source_id `lbk_sim_p1`, symulator innego zespołu), z innymi kanałami. Dlatego `state.py` wybiera strumień po nazwie, typie **i** `source_id = LBK_Sim_P3`, `overlay/timeline_xdf.py` wybiera strumienie po `source_id`, a w LabRecorder zaznacza się strumienie z własnym hostem (kolumna host / source_id). W konsoli na starcie widać, z którym strumieniem połączono: `strumien EDA: LBK_Sim/LBK_Sim_P3@<host>`.

### Krok 6.2 – Most symulator → LSL
**Opracowanie techniczne:** OS · **Redakcja dokumentacji:** DK · **Data:** 2026-11-29
- **Polecenie:** `D:\psychopy\python.exe lsl\sim_to_lsl.py --scenario mix --seed 20261123`
- **Opcje:** `--scenario spokoj|stres|skupienie|zmeczenie|mix`, `--offset S` (pominięcie pierwszych S sekund), `--blackout 75:12` (od 75. do 87. s symulowana utrata kontaktu czujnika: quality = 0, NaN), `--noise`, `--dropout`.
- Etykieta fazy symulatora jest tylko wypisywana w konsoli – **nie** trafia do LSL.
- **Jak sprawdzić:** w konsoli `LBK_Sim: mix, 4.0 Hz…` i zmiany faz; w LabRecorder po Update widać `LBK_Sim`.

### Krok 6.3 – Słownik znaczników
**Opracowanie techniczne:** OS · **Redakcja dokumentacji:** DK · **Data:** 2026-11-29

| Znacznik | Kiedy |
|---|---|
| `exp:start\|study=P3\|badanie=QBS01\|participant=…\|session=…\|group=…\|list=…\|adaptation=0/1` | start (po oknie startowym) |
| `block:start\|block=trening` / `block:end\|block=trening` / `block:start\|block=1\|list=L1` / `block:end\|block=1` | granice bloków |
| `trial:start\|phase=glowna\|trial=3\|stim=C_achro\|variant=achromatyczny` | początek próby |
| `stim:onset\|stim=…\|phase=…\|trial=…` / `stim:offset\|…` | odświeżenie ekranu z obrazem / z szarym ekranem |
| `quality\|trial=…\|phase=…\|gaze_pct=98\|eda_pct=100\|qc=ok` | wskaźnik jakości próby |
| `resp\|q=SAM_valence\|val=6.0\|rt=2.143\|phase=…\|trial=…` (też SAM_arousal, SAM_dominance) | koniec ocen SAM |
| `pause:start\|trial=16` / `pause:end\|trial=16` | przerwa w połowie bloku |
| `state:physio_arousal_high\|info=eda=4.75`, `state:gaze_lost`, `state:physio_unknown\|info=no_signal`, `state:fatigue` | zmiana stanu (rozdz. 7) |
| `adaptation:<reguła>\|rule=R1\|phase=start\|trial=…\|…` / `phase=end\|dur_s=…\|end=…` / `phase=info` (R3) | decyzje adaptacji (rozdz. 8) |
| `artifact:tracking_loss\|trial=…\|phase=…` | utrata śledzenia w trakcie obrazu |
| `exp:end` | koniec |

### Krok 6.4 – LabRecorder → XDF
**Opracowanie techniczne:** OS · **Redakcja dokumentacji:** DK · **Data:** 2026-11-29
- **Kolejność:** symulator → PsychoPy (okno startowe otwarte) → LabRecorder Update + Start → OK w oknie startowym → po sesji Stop.
- Wariant wiersza poleceń: `LabRecorderCLI.exe <plik.xdf> "name='LBK_Sim'" "name='LBK_Markers'"` (Enter kończy nagrywanie).
- **Jak sprawdzić:** w LabRecorder status „Recording”, dwa strumienie zaznaczone; po sesji `overlay\timeline_xdf.py <plik.xdf>` rysuje EDA i znaczniki.

## 7. Jakość sygnału i stan

### Krok 7.1 – Linia bazowa i stany fizjologiczne
**Opracowanie techniczne:** OS · **Redakcja dokumentacji:** DK · **Data:** 2026-11-29
- **Plik:** `experiment/state.py` (wszystkie progi jako stałe na początku pliku).
- **Linia bazowa EDA:** mediana z pierwszych **10 s** próbek `quality = ok` od startu eksperymentu (ekran instrukcji). Uzasadnienie: mediana jest odporna na pojedyncze odpowiedzi fazowe (SCR) i artefakty.
- **Wygładzanie:** średnia EDA z ostatnich **2 s** dobrych próbek.
- **Stany:** `unknown` – brak strumienia, brak linii bazowej albo brak dobrych próbek > **2 s**; `noisy` – ≥ **50 %** próbek w oknie 2 s ma `quality = noisy`; `arousal_high` – wejście, gdy EDA > baza + max(**0,50 µS**; **25 %** bazy), wyjście, gdy EDA < baza + max(**0,20 µS**; **10 %**) (**histereza** – zapobiega migotaniu stanu przy wartościach blisko progu); w pozostałych przypadkach `baseline`.
- **Wzrok:** `lost` po **0,5 s** bez ważnej próbki (krótsze przerwy, np. mrugnięcia, ignorowane); powrót `ok` po **1 s** ważnych próbek.
- **Zmęczenie:** średnie `focus` (10 s) < **0,30** i HR < HR bazowe − **3 bpm** (tylko symulator).
- **Status:** progi robocze dobrane na symulatorze (pyt. 14.2).

### Krok 7.2 – Wskaźnik jakości sygnału (na próbę)
**Opracowanie techniczne:** OS · **Redakcja dokumentacji:** DK · **Data:** 2026-11-29
- `gaze_valid_pct` = odsetek klatek ekspozycji (4000 ms) z ważną próbką wzroku.
- `eda_valid_pct` = liczba próbek EDA z `quality = ok` w oknie ekspozycji ÷ liczba oczekiwana (nominalna częstotliwość strumienia × 4 s) × 100 %. Liczone po 1 s szarego ekranu, żeby doszły opóźnione próbki.
- `qc_flag` (format LBK): **ok**, gdy gorszy z dwóch sygnałów ≥ **80 %**; **sprawdzic** 50–80 %; **odrzucic** < **50 %**. Brak jednego sygnału nie obniża oceny; brak obu → `sprawdzic`.
- Wyświetlanie: konsola Runnera (widok eksperymentatora) `[JAKOSC] glowna 5: wzrok 100% | EDA 95% | qc=ok`; znacznik `quality|…`; kolumny CSV.
- **Jak sprawdzić:** podczas `--blackout` symulatora próba z ekspozycją w czasie utraty ma `eda_valid_pct` < 50 i `qc_flag = odrzucic`; przytrzymanie prawego przycisku przez cały obraz → `gaze_valid_pct` ≈ 0.

### Krok 7.3 – Jak odtworzyć wyniki
**Opracowanie techniczne:** OS · **Redakcja dokumentacji:** DK · **Data:** 2026-11-29
- Test logiki reguł bez sprzętu: `D:\psychopy\python.exe experiment\test_adaptation.py` → `WSZYSTKIE TESTY OK`.
- Test na symulatorze: krok 3.9 z `--blackout 75:12`; po sesji `overlay\timeline_xdf.py` – widać przerwę w EDA, znacznik `state:physio_unknown` i R3.

## 8. Reguły adaptacji

### Krok 8.1 – Tabela reguł i zgodność z zasadą nienaruszalności
**Opracowanie techniczne:** OS · **Redakcja dokumentacji:** DK · **Data:** 2026-11-29
Zmienna badana (nienaruszalna): treść obrazu, ekspozycja 4000 ms, szary ekran 1000 ms, kolejność z listy, skale SAM. Adaptacja działa wyłącznie w routine `gate` – przed kolejnym obrazem.

| Reguła | Stan | Zmiana | Uzasadnienie | Limit | Zgodność |
|---|---|---|---|---|---|
| R1 `eda_gate` | `arousal_high` | ekran neutralny (szary, bez tekstu) do powrotu EDA poniżej progu wyjścia | reakcja EDA na poprzedni obraz nie nakłada się na okno 1–4 s kolejnego | 1× na przerwę, maks. 20 s | zgodna – zmienia tylko długość przerwy |
| R2 `tracking_pause` | gaze `lost` | pauza „Proszę patrzeć na ekran”; koniec po 1 s ważnego wzroku albo klawisz eksperymentatora `c` | obraz bez śledzenia = bezużyteczne dane wzroku | 1× na przerwę; przerywa trwające R1, potem R1 jest wznawiane | zgodna – obraz nie jest powtarzany ani wydłużany |
| R3 `signal_unknown` | `unknown` / `noisy` | brak bramkowania, przerwa wg protokołu (0 s), komunikat dla eksperymentatora | nie decydujemy na podstawie złego sygnału | komunikat co ≥ 30 s | zgodna |
| R4 `fatigue_break` | `fatigue` | propozycja przerwy w tempie uczestnika (spacja, maks. 60 s) | zmęczenie obniża jakość ocen SAM | 1× na sesję, nie przed próbą 2 | zgodna |
| N1 (odrzucona) | gaze `lost` w trakcie obrazu | wydłużenie ekspozycji | – | – | narusza – zmienia 4000 ms |
| N2 (odrzucona) | `arousal_high` | pominięcie / przesunięcie obrazu | – | – | narusza – zmienia kolejność |
| N3 (odrzucona) | `arousal_high` w trakcie obrazu | skrócenie ekspozycji | – | – | narusza – czas ekspozycji |
| N4 (odrzucona) | `arousal_high` | podmiana na wersję achromatyczną | – | – | narusza – treść bodźca |
| N5 (odrzucona) | `fatigue` | pominięcie SAM | – | – | narusza – usuwa pomiar |

### Krok 8.2 – Moduł `adaptation.py` i wywołanie z Code Component
**Opracowanie techniczne:** OS · **Redakcja dokumentacji:** DK · **Data:** 2026-11-29
- **Rozdzielenie:** `state.py` tylko rozpoznaje stan; `adaptation.py` tylko decyduje; `markers.py` tylko wysyła znaczniki.
- **API:** `gate_begin(trial, state.snapshot())` → `"skip"` / `"run"`; `gate_frame(snapshot, keys)` → `True`, gdy przerwa może się skończyć; `gate_end(snapshot, czas)` → kolumny CSV.
- **Parametry:** `R1_TIMEOUT_S = 20`, `R2_RESUME_KEY = "c"`, `R3_MSG_EVERY_S = 30`, `R4_MIN_TRIAL = 2`, `R4_MAX_S = 60`.

### Krok 8.3 – Wyłącznik i wyjaśnialność
**Opracowanie techniczne:** OS · **Redakcja dokumentacji:** DK · **Data:** 2026-11-29
- Pole `adaptacja = nie` → `gate_begin()` zawsze `skip`: brak znaczników `adaptation:`, przerwa przed obrazem 0 klatek, kolumna `adapt_enabled = 0`. Odczyt sygnałów, znaczniki `state:` i wskaźnik jakości działają nadal (to pomiar, nie zmiana przebiegu).
- Bez strumienia EDA przy `adaptacja = tak` → R3: przebieg wg protokołu; eksperyment nie wymaga danych biometrycznych.
- Komunikat „dlaczego” w konsoli Runnera i w logu PsychoPy, np. `[ADAPTACJA R1 eda_gate] proba 3: EDA 5.85 uS > prog (linia bazowa 3.21 uS) - ekran neutralny do powrotu EDA ponizej 3.53 uS, maks. 20 s` oraz `[ADAPTACJA R1] koniec po 20.0 s (timeout)`.

### Krok 8.4 – Znaczniki i kolumny
**Opracowanie techniczne:** OS · **Redakcja dokumentacji:** DK · **Data:** 2026-11-29
- Znacznik: `adaptation:<nazwa>|rule=R1|phase=start|trial=3|eda_us=5.85|base_us=3.21`; koniec: `…|phase=end|dur_s=20.02|end=timeout|eda_us=6.94`. Powody końca: `eda_returned`, `timeout`, `signal_unknown`, `signal_noisy`, `gaze_restored`, `experimenter_key`, `participant_key`, `preempted_by_R2`.
- Kolumny: `adapt_enabled`, `adapt_rules` (np. `R2;R1`), `adapt_n` (bez R3), `adapt_reason`, `adapt_gate_s`, `state_physio`, `state_gaze`, `eda_gate_us`, `eda_base_us`.

### Krok 8.5 – Test i jak poznać, że działa
**Opracowanie techniczne:** OS · **Redakcja dokumentacji:** DK · **Data:** 2026-11-29
- Krok 3.9 z `adaptacja = tak`, lista DEMO lub L1, symulator `--blackout 75:12`; w trakcie: prawy przycisk przytrzymany podczas szarego ekranu przerwy (R2) i podczas obrazu (artefakt).
- **Oczekiwany wynik:** w konsoli linie `[ADAPTACJA R1 …]`, `[ADAPTACJA R2 …]`, `[ADAPTACJA R3 …]`; w XDF znaczniki `adaptation:` z fazami start/end; oś czasu (`overlay\timeline_xdf.py`) pokazuje pasy R1/R2 między obrazami, a obrazy mają stałe 4 s.
- Ten sam przebieg z `adaptacja = nie` → 0 znaczników `adaptation:`, `adapt_gate_s` ≤ 0,001 s.
- **Archiwalny wynik testu M2 (2026-11-29, OS), przed zmianą list L1–L4:** lista DEMO, adaptacja `tak`, symulator `mix --blackout 75:12`, MouseGaze – `sample_data/P3_QBS01_TEST-01_001_*`, oś czasu `docs/img/m2_timeline_demo.png`. Wystąpiły: R1 → R2 (przerwało R1) → R1 wznowione (przed próbą 1, razem 29,9 s), R4 przed próbą 2 (9,8 s, spacja), artefakt w trakcie obrazu 2 (`gaze_valid_pct` 64,9 → `qc_flag = sprawdzic`), R1 przed próbami 6 (1,7 s) i 7 (20 s, timeout); utrata sygnału EDA w treningu 2 → `eda_valid_pct` 0, `qc_flag = odrzucic`. Ekspozycje 10 obrazów: 3996,0–4006,1 ms.
- **Archiwalny test `adaptacja = nie`** (`sample_data/killswitch_test/`): 0 znaczników `adaptation:`, `adapt_gate_s` ≤ 0,003 s, wskaźnik jakości działał (wszystkie próby `ok`), ekspozycje 3997,7–4006,3 ms, połączenie z właściwym strumieniem `LBK_Sim/LBK_Sim_P3@HOME-PC` mimo drugiego `LBK_Sim` w sieci.

**Uwaga do K4 (z M1):** wyłącznik blokuje wyłącznie reguły adaptacji (`adaptation:`), nie wyłącza monitorowania stanu (`state:`). Zaktualizowane kryterium opisano w `docs/archiwum/M1_mapa_i_pytania.md` (historyczne kryterium i dopisek z M2).


### Krok 8.6 – Weryfikacja pełnego bloku L1 (zapis po korekcie 30 prób)
**Autor testu i opracowania wyników:** DK · **Data:** 2026-11-29

- **Cel:** potwierdzić, że po zmianie list L1–L4 z 32 na 30 prób działa kompletny przebieg (trening + blok główny), trzy odpowiedzi SAM, synchronizacja LSL/XDF i wyłącznik adaptacji.
- **Stanowisko:** MacBook Air, PsychoPy Standalone uruchomiony lokalnie, MouseGaze, symulator LSL (`mix`, `--seed 20261123`, 4 Hz), LabRecorder.
- **Parametry startowe:** `participant=TEST-01`, `session=001`, `grupa=artysci`, `lista=L1`, `adaptacja=nie`; po 15. próbie głównej zarejestrowano pauzę **63,74 s**, wznowioną ręcznie. Czas pauzy jest wynikiem tej sesji, nie narzuconym limitem protokołu.
- **Pliki dowodowe:** `experiment/data/P3_QBS01_TEST-01_001_2026-11-29_2114.csv`, `…_markers.csv`, `… .hdf5` (rzeczywista nazwa `P3_QBS01_TEST-01_001_2026-11-29_2114.hdf5`) oraz `sample_data/P3_QBS01_TEST-01_001_full_L1.xdf`.
- **Uruchomienie sprawdzenia CSV i markerów** z katalogu głównego repozytorium: `python tools/check_session.py experiment/data/P3_QBS01_TEST-01_001_2026-11-29_2114.csv` (potrzebny pakiet `pandas`).
- **Uruchomienie sprawdzenia XDF:** `python tools/check_xdf_m2.py sample_data/P3_QBS01_TEST-01_001_full_L1.xdf` (potrzebny pakiet `pyxdf`).

| Kontrola | Wynik sesji | Ocena |
|---|---|---|
| Liczba prób i faz | 2 treningowe + 30 głównych = **32** | kompletne |
| K1 – czas ekspozycji | 32 pomiary `stim:onset` → `stim:offset`, **3995,4–4012,5 ms** | **SPEŁNIONE** (4000 ms ± jedna klatka @60 Hz) |
| SAM | po 3 odpowiedzi dla każdej z 32 prób | **SPEŁNIONE** |
| K4 – wyłącznik adaptacji | `adaptacja=nie`, **0** znaczników `adaptation:`, przerwa `gate` **1–3 ms** | **SPEŁNIONE** |
| K5 – kompletność | 32 `stim:onset`, 32 `stim:offset`; **32 `qc_flag=ok`** | **SPEŁNIONE** |
| XDF: `LBK_Sim` | **2299 próbek**, **574,5 s**, `source_id=LBK_Sim_P3` | zapis poprawny |
| XDF: `LBK_Markers` | **243 próbki markerów**, **552,0 s**, `source_id=LBK_Markers_P3` | zapis poprawny |

**Dlaczego w XDF jest 0 adaptacji?** Jest to **zamierzony test wyłącznika**, a nie niepowodzenie reguł R1–R4. Przykład *działania z włączoną adaptacją* pokazuje osobne wcześniejsze nagranie `sample_data/P3_QBS01_TEST-01_001_demo.xdf` i wykres `docs/img/m2_timeline_demo.png` opisane w kroku 8.5. Znaczniki `state:` mogą występować przy wyłączonej adaptacji, ponieważ monitorowanie stanu nie jest adaptacją.

- **Jak sprawdzić:** `tools/check_session.py` wyświetla `K1`, `K4`, `K5` jako `SPELNIONE`; `tools/check_xdf_m2.py` wykazuje 2 strumienie, 32 onset i offset oraz 0 `adaptation:`.
- **Ograniczenie:** nagranie wykonano na MouseGaze i symulatorze, nie na aparaturze LBK. Nie potwierdza kalibracji EyeLogic ani pomiaru na stanowisku laboratoryjnym. Wariant 30 prób i rozkład bodźców nadal wymagają zatwierdzenia przez LBK (rozdz. 14.23).

## 10. Dane wyjściowe

### Krok 10.1 – Pliki
**Opracowanie techniczne:** OS · **Redakcja dokumentacji:** DK · **Data:** 2026-11-29
| Plik | Zawartość |
|---|---|
| `experiment/data/P3_QBS01_<kod>_<sesja>_<RRRR-MM-DD_GGMM>.csv` | dane PsychoPy, 1 wiersz = 1 próba (trening + blok główny) |
| `…_markers.csv` | kopia wszystkich znaczników (`t_lsl`, `marker`) |
| `….hdf5` | dane wzroku ioHub |
| `….log`, `….psydat` | log PsychoPy, obiekt eksperymentu |
| `sample_data/<nazwa>.xdf` | LabRecorder: `LBK_Markers` + strumień EDA (wspólny zegar LSL) |

Nagrań z aparatury LBK nie umieszczamy w repozytorium (zostają na dysku LBK).

**Przykład pełnej sesji M2 (MouseGaze + symulator):** `sample_data/P3_QBS01_TEST-01_001_full_L1.xdf` oraz komplet CSV/markerów/hdf5 w `experiment/data/` z datą `2026-11-29_2114`; szczegóły w kroku 8.6 i `docs/M2_raport_pelna_sesja.md`. Są to **dane testowe**, nie nagrania z aparatury LBK.

### Krok 10.2 – Słownik zmiennych CSV
**Opracowanie techniczne:** OS · **Redakcja dokumentacji:** DK · **Data:** 2026-11-29

| Kolumna | Znaczenie | Jednostka | Przykład |
|---|---|---|---|
| `participant`, `session`, `grupa`, `lista`, `adaptacja` | z okna startowego | – | TEST-01, 001, STEM, L1, tak |
| `faza` | trening / glowna | – | glowna |
| `proba`, `stim_id`, `wariant`, `image`, `kategoria`, `tonacja`, `cykl`, `pauza_po` | z pliku warunków (rozdz. 4) | – | 5, C_achro, achromatyczny, … |
| `trening.thisN` / `trials.thisN` | indeks próby w pętli (od 0) | – | 4 |
| `stim.started`, `stim.stopped` | początek/koniec obrazu (zegar PsychoPy) | s | 63.512 |
| `sam_val.response`, `sam_aro.response`, `sam_dom.response` | oceny SAM: walencja, pobudzenie, dominacja | 1–9 | 6 |
| `sam_val.rt`, `sam_aro.rt`, `sam_dom.rt` | czas od początku ekranu SAM do oceny | s | 2.143 |
| `gaze_valid_pct`, `eda_valid_pct` | wskaźnik jakości (rozdz. 7) | % | 100.0, 95.0 |
| `qc_flag` | ok / sprawdzic / odrzucic | – | ok |
| `tracking_loss_stim` | utrata śledzenia w trakcie obrazu | 0/1 | 0 |
| `adapt_enabled`, `adapt_rules`, `adapt_n`, `adapt_reason`, `adapt_gate_s` | adaptacja przed obrazem (rozdz. 8) | –, –, liczba, tekst, s | 1, R1, 1, …, 3.39 |
| `state_physio`, `state_gaze`, `eda_gate_us`, `eda_base_us` | stan przy przerwie przed obrazem | –, –, µS, µS | baseline, ok, 2.39, 3.21 |
| `pauza_s` | długość przerwy w połowie bloku | s | 12.4 |

### Krok 10.3 – Klucze złączenia
**Opracowanie techniczne:** OS · **Redakcja dokumentacji:** DK · **Data:** 2026-11-29
- CSV ↔ XDF: `participant` + `session` (znacznik `exp:start`) oraz `faza` + numer próby (`trial` w znacznikach = `proba` w pętli głównej, liczony od 1).
- Czas: znaczniki i EDA mają wspólny zegar LSL (`t_lsl`); `stim:onset` jest wysyłany w chwili odświeżenia ekranu.
- **Jak sprawdzić:** liczba znaczników `stim:onset` w XDF = liczba wierszy CSV (2 + 30 przy pełnej liście L1–L4; 2 + 8 przy DEMO).

## 14. Odstępstwa i pytania do LBK
W opisie pakietu P3 podano, że obraz jest wyświetlany przez **4000 ms**, a następnie szary ekran przez **1000 ms**; przewidziano oceny SAM i pomiar GSR/EDA. Warstwa adaptacyjna może wydłużać przerwę lub wprowadzać ekran neutralny, ale **nie może zmieniać czasu ekspozycji obrazu ani kolejności bodźców**. Poniższe kwestie wymagają uzgodnienia z LBK i nie zostały samodzielnie rozstrzygnięte. 

**Proponowane rozwiązania zespołu** to nasze warianty robocze do oceny przez prowadzącego, **nie oficjalne odpowiedzi LBK**. Nie wdrażamy zmian ingerujących w protokół bez zatwierdzenia. Każde pytanie pozostaje otwarte do czasu otrzymania decyzji.

### Pytanie 14.1 – Liczba prób i kontrbalansowanie
**Autorka pytania i dokumentacji:** DK · **Data:** 2026-10-12 · **Status:** otwarte
W opisie pojawiają się cztery obrazy, ale nie ma ostatecznej liczby prób. Ile powtórzeń należy zastosować i jak dokładnie ustalić kolejność?

**Proponowane rozwiązanie zespołu (do zatwierdzenia przez LBK):** W M2 listy `conditions/lista_L1…L4.csv` mają po **30 prób**, zgodnie ze slajdem 6. Kolejność A–D oparto na kwadracie łacińskim; warianty kolorystyczne i achromatyczne występują po 3–4 razy na listę. **Szczegółowy rozkład powtórzeń oraz przypisanie list uczestnikom nadal wymagają zatwierdzenia przez LBK** (14.7 i 14.9).
**Odpowiedź LBK:** oczekuje na odpowiedź prowadzącego.
**Status rozstrzygnięcia:** otwarte – do potwierdzenia przez LBK.

### Pytanie 14.2 – Powrót EDA do linii bazowej
**Opracowanie dokumentacji:** DK · **Analiza i przygotowanie pytania:** OS · **Data przydzielenia:** 2026-10-12 · **Status:** propozycja pytania, do sprawdzenia przez OS
Jak wyznaczać linię bazową EDA, jaki przyjąć próg powrotu do niej i maksymalny czas czekania przed kolejnym bodźcem?

**Proponowane rozwiązanie zespołu (do zatwierdzenia przez LBK):** W prototypie technicznym proponujemy linię bazową jako medianę EDA z **pierwszych 10 s poprawnych próbek**, wygładzanie EDA w oknie **2 s** i histerezę: wejście w podwyższone pobudzenie, gdy EDA przekracza bazę o `max(0,50 µS; 25% bazy)`, oraz powrót, gdy spadnie poniżej `baza + max(0,20 µS; 10% bazy)`. Neutralny ekran między próbami może trwać **maksymalnie 20 s**; po przekroczeniu limitu zapisujemy znacznik `timeout` i kontynuujemy. Są to parametry **testowe**, wynikające ze szkicu `state.py` i `adaptation.py`, a nie progi zatwierdzone do badań LBK.
**Odpowiedź LBK:** oczekuje na odpowiedź prowadzącego.
**Status rozstrzygnięcia:** otwarte – do potwierdzenia przez LBK.

### Pytanie 14.3 – Utrata śledzenia wzroku
**Autorka pytania i dokumentacji:** DK · **Data:** 2026-10-12 · **Status:** otwarte
Jaki czas utraty sygnału powinien wywoływać pauzę? Czy przerwę wolno wprowadzać wyłącznie między próbami, żeby zachować 4000 ms ekspozycji obrazu?

**Proponowane rozwiązanie zespołu (do zatwierdzenia przez LBK):** W testach przyjmujemy sygnał `gaze_lost` po **0,5 s** nieważnych próbek, a powrót `gaze_ok` po **1 s** prawidłowego śledzenia. Gdy utrata następuje w trakcie obrazu, **nie zatrzymujemy ani nie wydłużamy jego 4000 ms**; zapisujemy zdarzenie i ewentualną pauzę realizujemy dopiero przed kolejną próbą. Eksperymentator może wznowić przebieg w sytuacji awaryjnej, a przyczyna decyzji trafia do logu.
**Odpowiedź LBK:** oczekuje na odpowiedź prowadzącego.
**Status rozstrzygnięcia:** otwarte – do potwierdzenia przez LBK.

### Pytanie 14.4 – Aparatura i synchronizacja
**Opracowanie dokumentacji:** DK · **Analiza i przygotowanie pytania:** OS · **Data przydzielenia:** 2026-10-12 · **Status:** propozycja pytania, do sprawdzenia przez OS
Jakie są nazwy, typy, częstotliwości strumieni LSL dla EDA i EyeLogic na stanowisku LBK? Jakie są wymagania dotyczące kalibracji?

**Proponowane rozwiązanie zespołu (do zatwierdzenia przez LBK):** W domu korzystamy ze strumienia symulatora `LBK_Sim` (typ `Physio`, **4 Hz**) i z `LBK_Markers` dla znaczników zdarzeń. Podczas sesji w LBK sprawdzimy rzeczywiste nazwy, liczbę kanałów, typ, częstotliwość oraz znaczniki czasu EyeLogic i GSR/EDA; zapiszemy je w rozdziałach 1, 5 i 6. Wykonamy 9-punktową kalibrację oka, jeśli obsługuje ją użyty sterownik, i jednoczesny zapis strumieni do XDF. **Nazw i parametrów aparatury laboratoryjnej nie zakładamy z góry.**
**Odpowiedź LBK:** oczekuje na odpowiedź prowadzącego.
**Status rozstrzygnięcia:** otwarte – do potwierdzenia przez LBK.

### Pytanie 14.5 – Wersja PsychoPy
**Autorka pytania i dokumentacji:** DK · **Data:** 2026-10-12 · **Status:** otwarte
Na Macu uruchomiono instalator 2025.2.4, a aplikacja pokazała oznaczenie 2025.2.4beta. Jaką dokładną wspólną wersję należy przyjąć dla zespołu i stanowiska LBK?

**Proponowane rozwiązanie zespołu (do zatwierdzenia przez LBK):** Na czas rozwoju projektu zapisujemy dokładną wersję uruchamianej aplikacji (obecnie pokazuje `2025.2.4beta`) oraz osobno wersję Pythona w jej środowisku. Proponujemy przetestować i przyjąć jedną stabilną wersję PsychoPy wspólną dla zespołu i stanowiska LBK przed M2, następnie utrwalić ją w `README` i Build Booku. Nie uznajemy numeru pliku instalatora za wystarczające potwierdzenie wersji programu.
**Odpowiedź LBK:** oczekuje na odpowiedź prowadzącego.
**Status rozstrzygnięcia:** otwarte – do potwierdzenia przez LBK.

### Pytanie 14.6 – Struktura par bodźców
**Opracowanie dokumentacji:** DK · **Analiza i autor pytania:** OS · **Data:** 2026-11-23 · **Status:** otwarte
Protokół (sl. 8) mówi, że A/B i C/D są „identyczne strukturalnie (kompozycja, luminancja CIELAB), różnią się wyłącznie tonacją (kanał H w HSL)”. Dostarczone obrazy to różne sceny (A: jesień z drzewem i płotem, B: zima ze świerkami) i **różne osoby (C: kobieta, D: mężczyzna)**; średnia jasność L* różni się: A 29,2 vs B 24,9, C 47,2 vs D 42,5 (policzone na oryginałach ze slajdów 9–12). Płeć twarzy jest więc pomieszana z tonacją. Czy to ostateczne bodźce, czy LBK dostarczy pary z jedną kompozycją przebarwioną w kanale H?

**Proponowane rozwiązanie zespołu (do zatwierdzenia przez LBK):** Do czasu decyzji LBK zachowujemy **oryginalne dostarczone obrazy A–D**, oznaczając je jako materiał do demonstracji, a nie potwierdzone pary różniące się wyłącznie barwą. Przed badaniem właściwym proponujemy przygotować lub otrzymać od LBK pary z **tą samą kompozycją i osobą**, różniące się kontrolowaną tonacją; porównać luminancję i sposób wyświetlania. Samodzielne podmienienie obrazów zmieniłoby bodźce i wymaga zatwierdzenia przez LBK.
**Odpowiedź LBK:** oczekuje na odpowiedź prowadzącego.
**Status rozstrzygnięcia:** otwarte – do potwierdzenia przez LBK.

### Pytanie 14.7 – Liczba prób i czas sesji
**Opracowanie dokumentacji:** DK · **Analiza i autor pytania:** OS · **Data:** 2026-11-23 · **Status:** otwarte
„30 prób × 4 s + 1 s ISI” przy 4 bodźcach (+4 achromatycznych) – ile powtórzeń każdego bodźca, w jakim układzie, co jest w 15. i 16. próbie (pauza) i jak długa ma być pauza? Czym wypełnione jest pozostałe ~30 min z deklarowanych ~35 min?

**Proponowane rozwiązanie zespołu (do zatwierdzenia przez LBK):** Przyjmujemy, że **30 prób** z protokołu jest liczbą zastosowaną w wersji M2; lista `DEMO` (8 prób) pozostaje **wyłącznie testem technicznym**. Przygotowaliśmy listy L1–L4 zawierające identyfikator obrazu, warunek, numer próby i pauzę po 15. próbie. Liczby powtórzeń, włączenie achromatów, długość przerwy oraz czynności składające się na około 35 minut muszą zostać podane przez LBK; do tego czasu nie deklarujemy, że demonstracja odtwarza pełny protokół.
**Odpowiedź LBK:** oczekuje na odpowiedź prowadzącego.
**Status rozstrzygnięcia:** otwarte – do potwierdzenia przez LBK.

### Pytanie 14.8 – Warunek achromatyczny
**Opracowanie dokumentacji:** DK · **Analiza i autor pytania:** OS · **Data:** 2026-11-23 · **Status:** otwarte
Ile prób achromatycznych, przemieszane z barwnymi czy w osobnym bloku, przed czy po? Kto generuje wersje (skrypt zespołu – jaką metodą: luminancja Rec.709 czy L* CIELAB)?

**Proponowane rozwiązanie zespołu (do zatwierdzenia przez LBK):** Proponujemy przygotować kontrolne kopie obrazów w skali szarości **w osobnych plikach**, pozostawiając barwne oryginały bez zmian. Każdą wersję oznaczymy kolumnami `stim_id` i `warunek` w pliku CSV oraz sprawdzimy jednakowe rozmiary i poprawne przypisanie. Wybór metody konwersji i sposobu wplecenia achromatów (blok czy losowanie między próbami) pozostaje do zatwierdzenia przez LBK, ponieważ wpływa na porównanie warunków.
**Odpowiedź LBK:** oczekuje na odpowiedź prowadzącego.
**Status rozstrzygnięcia:** otwarte – do potwierdzenia przez LBK.

### Pytanie 14.9 – Kwadraty łacińskie
**Opracowanie dokumentacji:** DK · **Analiza i autor pytania:** OS · **Data:** 2026-11-23 · **Status:** otwarte
Kwadrat 4×4 dla 4 bodźców, czy dla 8 (z achromatycznymi)? Jak przypisywać listy do uczestników (kolejność zgłoszeń, losowanie, w obrębie podgrup)?

**Proponowane rozwiązanie zespołu (do zatwierdzenia przez LBK):** Dla **czterech barwnych bodźców A–D** proponujemy cztery listy z kolejnością z kwadratu łacińskiego `ABCD / BCDA / CDAB / DABC` jako **wstępny przykład techniczny**, nie ostateczny plan 30 prób. Każdy uczestnik otrzymałby listę według ustalonej rotacji w obrębie grupy, a numer listy zapisujemy w CSV. Jeśli obowiązuje osiem obrazów z achromatami, trzeba zaprojektować nowe kontrbalansowanie i potwierdzić je z LBK.
**Odpowiedź LBK:** oczekuje na odpowiedź prowadzącego.
**Status rozstrzygnięcia:** otwarte – do potwierdzenia przez LBK.

### Pytanie 14.10 – Kalibracja i walidacja
**Opracowanie dokumentacji:** DK · **Analiza i autor pytania:** OS · **Data:** 2026-11-23 · **Status:** otwarte
Protokół podaje kalibrację 9-punktową, ale bez kryterium walidacji (badanie 2 ma < 0,5°). Jaki próg błędu walidacji akceptujemy dla EyeLogic i ile prób rekalibracji?

**Proponowane rozwiązanie zespołu (do zatwierdzenia przez LBK):** Proponujemy wykonać **kalibrację 9-punktową** i po niej osobną walidację, zapisując błąd, wynik `akceptacja/ponowna kalibracja` oraz liczbę podejść. Progu **0,5°** z opisu innego badania nie przenosimy automatycznie na EyeLogic; ostateczne kryterium i dopuszczalną liczbę powtórzeń uzgodnimy na stanowisku LBK. MouseGaze traktujemy jedynie jako symulację do testów interfejsu.
**Odpowiedź LBK:** oczekuje na odpowiedź prowadzącego.
**Status rozstrzygnięcia:** otwarte – do potwierdzenia przez LBK.

### Pytanie 14.11 – Screening
**Opracowanie dokumentacji:** DK · **Analiza i autor pytania:** OS · **Data:** 2026-11-23 · **Status:** otwarte
Test Ishihary i CSS-15 – na papierze przed sesją, w osobnym narzędziu, czy w eksperymencie PsychoPy? Kto decyduje o wykluczeniu przy wyniku pozytywnym?

**Proponowane rozwiązanie zespołu (do zatwierdzenia przez LBK):** Proponujemy przeprowadzać test Ishihary i kwestionariusz CSS-15 **przed właściwą sesją** w osobnym kroku screeningu, bez wpisywania danych osobowych w wyniki PsychoPy. Do eksperymentu trafiałby wyłącznie pseudonim i dopuszczona grupa uczestnika. Zasady kwalifikacji i wykluczenia, interpretację wyników oraz osobę podejmującą decyzję musi określić LBK; nie tworzymy własnych kryteriów medycznych.
**Odpowiedź LBK:** oczekuje na odpowiedź prowadzącego.
**Status rozstrzygnięcia:** otwarte – do potwierdzenia przez LBK.

### Pytanie 14.12 – Moment i forma SAM
**Opracowanie dokumentacji:** DK · **Analiza i autor pytania:** OS · **Data:** 2026-11-23 · **Status:** otwarte
SAM „po każdym bloku bodźców” (sl. 6) czy po każdym obrazie (sl. 13: „reakcja na obraz”)? Czym jest „blok” w badaniu bez bloków? Piktogramy SAM (manekiny) czy skala z opisami słownymi?

**Proponowane rozwiązanie zespołu (do zatwierdzenia przez LBK):** Jako rozwiązanie techniczne przewidujemy w PsychoPy **trzy skale SAM 1–9** (walencja, pobudzenie, dominacja) i zapis odpowiedzi z czasem reakcji. W obecnym prototypie ekran `sam` występuje **po pojedynczym obrazie**, jednak przed zamknięciem M2 należy ustalić, czy w badaniu właściwym ma być **po każdym bloku**. Proponujemy użyć oryginalnych piktogramów SAM, o ile LBK ma do nich odpowiednie materiały i prawa; do tego czasu skale opisowe są rozwiązaniem demonstracyjnym.
**Odpowiedź LBK:** oczekuje na odpowiedź prowadzącego.
**Status rozstrzygnięcia:** otwarte – do potwierdzenia przez LBK.

### Pytanie 14.13 – Ankieta post-experimentum (bloki B–D)
**Opracowanie dokumentacji:** DK · **Analiza i autor pytania:** OS · **Data:** 2026-11-23 · **Status:** otwarte
Po każdym obrazie czy raz po sesji? Pozycje odnoszą się do „tego obrazu” – którego, jeśli raz na końcu? Format odpowiedzi w bloku D (skala czy pytanie otwarte)?

**Proponowane rozwiązanie zespołu (do zatwierdzenia przez LBK):** Proponujemy potraktować bloki **B–D** jako oddzielną ankietę końcową, ponieważ protokół nazywa ją *post-experimentum*. Pytania odwołujące się do „tego obrazu” powinny jednak wskazywać konkretny `stim_id` (np. miniatura i identyfikator) albo zostać odpowiednio przeredagowane **po zgodzie LBK**. W bloku B użyjemy skali 1–7, w C pól tekstowych; w D format pozostawiamy do rozstrzygnięcia. Nie zmieniamy treści pytań samodzielnie.
**Odpowiedź LBK:** oczekuje na odpowiedź prowadzącego.
**Status rozstrzygnięcia:** otwarte – do potwierdzenia przez LBK.

### Pytanie 14.14 – Dot-probe
**Opracowanie dokumentacji:** DK · **Analiza i autor pytania:** OS · **Data:** 2026-11-23 · **Status:** otwarte
Wymieniony jako miara dodatkowa bez opisu procedury (bodźce, czasy, położenie sondy, liczba prób). Czy jest częścią tego badania i kto dostarczy procedurę?

**Proponowane rozwiązanie zespołu (do zatwierdzenia przez LBK):** Nie dodajemy `dot-probe` do głównego przebiegu bez kompletnej procedury, ponieważ mogłoby to zmienić uwagę i pobudzenie uczestnika, a więc zakłócić badanie. Przygotujemy miejsce na osobną routine dopiero po otrzymaniu od LBK materiałów, czasu prezentacji, mapy klawiszy i liczby prób. Na etapie M1 oznaczamy tę miarę jako **niezaimplementowaną / wymaga decyzji**.
**Odpowiedź LBK:** oczekuje na odpowiedź prowadzącego.
**Status rozstrzygnięcia:** otwarte – do potwierdzenia przez LBK.

### Pytanie 14.15 – Szary ekran ISI
**Opracowanie dokumentacji:** DK · **Analiza i autor pytania:** OS · **Data:** 2026-11-23 · **Status:** otwarte
Jaki kolor/luminancja szarego ekranu (np. średnia luminancja bodźców)? Czy przed bodźcem ma być punkt fiksacji (ważne dla miary kolejności pierwszej fiksacji – start wzroku z różnych miejsc)?

**Proponowane rozwiązanie zespołu (do zatwierdzenia przez LBK):** W wersji demonstracyjnej pozostawiamy **szary ekran 1000 ms** (`rgb [0,0,0]` w PsychoPy) i stałe ustawienia wyświetlacza. Proponujemy, by LBK podało dokładną wartość szarości lub luminancji oraz zdecydowało, czy punkt fiksacji jest częścią protokołu. **Nie wprowadzamy punktu fiksacji na własną rękę**, ponieważ zmienia pozycję początkową wzroku i może wpłynąć na wskaźniki AOI.
**Odpowiedź LBK:** oczekuje na odpowiedź prowadzącego.
**Status rozstrzygnięcia:** otwarte – do potwierdzenia przez LBK.

### Pytanie 14.16 – Sprzęt
**Opracowanie dokumentacji:** DK · **Analiza i autor pytania:** OS · **Data:** 2026-11-23 · **Status:** otwarte
Protokół zaleca Tobii Pro Fusion / EyeLink 1000 Plus (≥ 120 Hz) i Shimmer3 GSR+. W LBK są EyeLogic i urządzenie GSR LBK – jaka częstotliwość próbkowania i dokładność, czy to akceptowalne odstępstwo?

**Proponowane rozwiązanie zespołu (do zatwierdzenia przez LBK):** Wersję lokalną testujemy na MouseGaze i symulatorze. W LBK użyjemy **EyeLogic i dostępnego czujnika GSR/EDA**, jeśli prowadzący zatwierdzi odstępstwo od aparatury wymienionej w prezentacji. Przed integracją zbierzemy parametry: częstotliwość próbkowania, deklarowaną dokładność wzroku, format strumienia LSL i synchronizację czasową. Różnice między sprzętem protokołu a wyposażeniem LBK opisujemy jawnie w Build Booku.
**Odpowiedź LBK:** oczekuje na odpowiedź prowadzącego.
**Status rozstrzygnięcia:** otwarte – do potwierdzenia przez LBK.

### Pytanie 14.17 – Treść instrukcji i debriefingu
**Opracowanie dokumentacji:** DK · **Analiza i autor pytania:** OS · **Data:** 2026-11-23 · **Status:** otwarte
Protokół nie podaje tekstu instrukcji ani debriefingu dla badania głównego. Czy używamy własnych (do zatwierdzenia)?

**Proponowane rozwiązanie zespołu (do zatwierdzenia przez LBK):** Przygotujemy krótką neutralną instrukcję: uczestnik ogląda obraz swobodnie, nie musi szukać określonych elementów i odpowiada na pytania zgodnie z własnym odczuciem. Debriefing poda cel ogólny, sposób wykorzystania danych i kontakt do LBK, bez ujawniania hipotezy przed sesją. Ostateczną treść obu ekranów prześlemy do **zatwierdzenia przez LBK** przed sesją z uczestnikami.
**Odpowiedź LBK:** oczekuje na odpowiedź prowadzącego.
**Status rozstrzygnięcia:** otwarte – do potwierdzenia przez LBK.

### Pytanie 14.18 – Zgoda
**Opracowanie dokumentacji:** DK · **Analiza i autor pytania:** OS · **Data:** 2026-11-23 · **Status:** otwarte
Załącznik B (formularz zgody) dotyczy Badania 9. Czy jest formularz zgody dla badania głównego (QBS01), czy przygotowujemy go na wzór Zał. B?

**Proponowane rozwiązanie zespołu (do zatwierdzenia przez LBK):** Przygotujemy **oddzielny formularz zgody dla QBS01** z zakresem danych (wzrok, EDA i odpowiedzi), celem, zasadą dobrowolności, możliwością wycofania oraz miejscem i okresem przechowywania. Ekran w PsychoPy powinien umożliwić odmowę, która kończy sesję bez pomiaru. Formularza dotyczącego Badania 9 nie będziemy przedstawiać jako zgody na QBS01; ostateczny wzór i procedurę ochrony danych zatwierdzi LBK.
**Odpowiedź LBK:** oczekuje na odpowiedź prowadzącego.
**Status rozstrzygnięcia:** otwarte – do potwierdzenia przez LBK.

### Pytanie 14.19 – AOI
**Opracowanie dokumentacji:** DK · **Analiza i autor pytania:** OS · **Data:** 2026-11-23 · **Status:** otwarte
AOI-1…AOI-4 opisane słownie (sl. 8) bez współrzędnych. Czy LBK dostarczy współrzędne (w pikselach bodźca 1536×1024 / 1400×1122), czy wyznaczamy je sami?

**Proponowane rozwiązanie zespołu (do zatwierdzenia przez LBK):** Proponujemy przygotować definicje **AOI-1…AOI-4 osobno dla każdego obrazu** na podstawie zatwierdzonych plików źródłowych, w układzie współrzędnych obrazu. W analizie przeliczymy je na współrzędne ekranu z uwzględnieniem skalowania i szarych pasów, a definicje zapiszemy do plików pomocniczych. Granice AOI i zasadę zaliczania fiksacji powinien potwierdzić LBK przed analizą wyników.
**Odpowiedź LBK:** oczekuje na odpowiedź prowadzącego.
**Status rozstrzygnięcia:** otwarte – do potwierdzenia przez LBK.

### Pytanie 14.20 – Wielkość bodźca na ekranie
**Opracowanie dokumentacji:** DK · **Analiza i autor pytania:** OS · **Data:** 2026-11-23 · **Status:** otwarte
Bodźce mają różne proporcje (3:2 pejzaże, ok. 5:4 twarze). Pokazujemy je w maksymalnej wysokości 1080 px z szarymi pasami (stan obecny), czy w stałym rozmiarze/kącie widzenia?

**Proponowane rozwiązanie zespołu (do zatwierdzenia przez LBK):** W prototypie wyświetlamy obrazy **bez rozciągania**, centralnie i z zachowaniem proporcji; wolne miejsce wypełnia szare tło. Dokumentujemy rozmiar prezentacji, jednostki PsychoPy `height`, rozdzielczość oraz odległość uczestnika. Przed badaniem LBK musi zatwierdzić, czy ważniejsza jest stała wysokość w pikselach, czy stały kąt widzenia — nie możemy samodzielnie zmienić wielkości bodźca między warunkami.
**Odpowiedź LBK:** oczekuje na odpowiedź prowadzącego.
**Status rozstrzygnięcia:** otwarte – do potwierdzenia przez LBK.

### Pytanie 14.21 – Analiza H4
**Opracowanie dokumentacji:** DK · **Analiza i autor pytania:** OS · **Data:** 2026-11-23 · **Status:** otwarte
„Test t-Studenta dla prób niezależnych” przy projekcie wewnątrzgrupowym – które grupy porównujemy (podgrupy ekspertyzy?). Wpływa to na to, jakie zmienne musi zapisać eksperyment.

**Proponowane rozwiązanie zespołu (do zatwierdzenia przez LBK):** W CSV zachowamy dla **każdej próby** kod uczestnika, grupę, `stim_id`, wariant barwny/achromatyczny, kolejność, trzy odpowiedzi SAM i czasy reakcji, aby później dobrać poprawną metodę analizy. Jeśli porównywane są **te same osoby w różnych warunkach**, proponujemy analizę dla pomiarów zależnych lub model z powtarzanymi pomiarami; test dla prób niezależnych byłby odpowiedni tylko przy porównaniu niezależnych grup. Wybór testu i hipotezy H4 uzgadniamy z LBK, bez samodzielnej zmiany planu statystycznego.
**Odpowiedź LBK:** oczekuje na odpowiedź prowadzącego.
**Status rozstrzygnięcia:** otwarte – do potwierdzenia przez LBK.

### Pytanie 14.22 – Wersja protokołu
**Opracowanie dokumentacji:** DK · **Analiza i autor pytania:** OS · **Data:** 2026-11-23 · **Status:** otwarte
Prezentacja ma oznaczenie „2025”, plakat „2026”, kod QBS01. Który plik i data są wersją obowiązującą?

**Proponowane rozwiązanie zespołu (do zatwierdzenia przez LBK):** Do prac M1 przyjmujemy roboczo **prezentację `Badania_EyeTracking.pptx` (oznaczenie 2025)** jako źródło szczegółów procedury, a plakat z 2026 r. jedynie jako materiał informacyjny. Prosimy LBK o wskazanie obowiązującej wersji, jej daty i plików bodźców; po potwierdzeniu wpiszemy identyfikator wersji do `BUILD_BOOK.md`, plików warunków i dziennika zmian. Do tego czasu status protokołu pozostaje **niepotwierdzony**.
**Odpowiedź LBK:** oczekuje na odpowiedź prowadzącego.
**Status rozstrzygnięcia:** otwarte – do potwierdzenia przez LBK.

### Pytanie 14.23 – Robocze rozstrzygnięcia przyjęte na M2
**Autor analizy technicznej:** OS · **Dokumentacja:** DK · **Data aktualizacji:** 2026-11-29 · **Status:** robocze – do potwierdzenia przez LBK
Na potrzeby M2 przygotowano listy z **30 próbami i pauzą po 15.**. Liczba i położenie przerwy odpowiadają slajdowi 6. Nie rozstrzyga to jednak wszystkich wątpliwości protokołu:
- **Kontrbalansowanie (14.1, 14.7–14.9):** po 15 prób barwnych i achromatycznych. Każdy wariant A–D (barwny i achromatyczny) pojawia się 3 lub 4 razy w pojedynczej liście; brakujące po jednej pozycji w cyklu 7 i 8 rotują między L1–L4. Wspólny rozkład dla 4 list jest zrównoważony (15 prezentacji każdego wariantu). Wymaga akceptacji LBK.
- **Achromatyczne (14.8):** generowane z zachowaniem luminancji Y (Rec.709), rozdz. 4.4 – metoda robocza.
- **Trening:** 2 próby na neutralnych obrazach, wymóg M2.
- **SAM (14.12):** trzy skale po każdym obrazie, bez piktogramów – pozostaje pytaniem do LBK.
- **Przerwa:** po 15. próbie, w tempie uczestnika (spacja); czas jest w `pauza_s`, długość do zatwierdzenia.
- **Demonstracja:** `lista_DEMO.csv` (8 prób z pauzą po 4.) oraz archiwalne nagrania z 29.11 pokazują działanie techniczne. **Pełny blok 30 prób po zmianie list został następnie zarejestrowany i zweryfikowany w sesji TEST-01 / 001 / L1 / adaptacja=nie z 2026-11-29; wyniki w rozdz. 8.6 oraz `docs/M2_raport_pelna_sesja.md`.**
**Odpowiedź LBK:** oczekuje na odpowiedź prowadzącego.

## 15. Dziennik zmian

| Data | Kto | Co | Dlaczego |
|---|---|---|---|
| 2026-11-23 | OS | Bodźce A–D z oryginałów ze slajdów 9–12 (zamiast `Bodziec *.PNG`), nazwy wg protokołu | wyższa rozdzielczość, zgodność z oznaczeniami A–D |
| 2026-11-29 | OS | Eksperyment `P3_QBS01.psyexp`: trening, blok z list L1–L4, pauza, pole `grupa`, nazwy plików LBK, zapis hdf5 | zakres M2 |
| 2026-11-29 | OS | Wersje achromatyczne i obrazy treningowe (`tools/make_stimuli.py`), listy (`tools/make_lists.py`) | warunek kontrolny H4, kontrbalansowanie |
| 2026-11-29 | OS | Wskaźnik jakości sygnału na próbę (`gaze_valid_pct`, `eda_valid_pct`, `qc_flag`) | wymaganie M2 |
| 2026-11-29 | OS | Wyłącznik wyłącza tylko adaptację; odczyt sygnałów i wskaźnik jakości działają w obu trybach | jakość sygnału to pomiar, nie zmiana przebiegu |
| 2026-11-29 | OS | Wybór strumienia EDA po `source_id` (`state.py`, `timeline_xdf.py`) | w sieci był strumień `LBK_Sim` innego zespołu |
| 2026-11-29 | DK/OS | Naprawa formatowania tabel Markdown w rozdz. 2 | brak wiersza `|---|` – tabele nie renderowały się na GitHubie |
| 2026-11-29 | OS | Test: DEMO z adaptacją (XDF, oś czasu) i z `adaptacja = nie` – rozdz. 8.5, `sample_data/` | weryfikacja M2 |
| 2026-11-29 | DK/OS | Korekta M2: listy L1–L4 30 prób, przerwa po 15.; poprawione README, Build Book, kryterium K4 oraz ścieżki do źródeł | zgodność z liczbą prób i miejscem pauzy w protokole; bez zmian sekwencji ciepłe/zimne |
| 2026-11-29 | DK | Przeprowadzenie pełnej sesji L1: 2 próby treningowe + 30 głównych, pauza po 15. próbie; zapis XDF i CSV; weryfikacja K1/K4/K5 i strumieni LSL | potwierdzenie kompletnych danych M2 po korekcie list |
| 2026-11-29 | DK | Uzupełnienie Build Book – krok 8.6, raport pełnej sesji oraz instrukcja odtworzenia wyników na macOS | dokumentacja testu przeprowadzonego na MacBooku i rozdzielenie wyników DEMO / pełnego bloku |
