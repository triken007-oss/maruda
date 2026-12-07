# MARUDA — szopni asystent na Twoim Androidzie (za darmo, w 15 minut)

Maruda to ten sam szop co na M5StickS3, ale **żyje w Twoim telefonie**.
Żaden serwer, żadna subskrypcja, żadnych złotych — tylko darmowy klucz Gemini.

**Co potrafi:** słucha po polsku, odpowiada głosem (sarkastycznie albo jak sobie
wybierziesz), zna czas i pogodę, ma 4 tryby osobowości.

---

## Krok 1 — Zainstaluj Termux

**Uwaga:** NIE z Google Play (jest nieaktualny). Pobierz z **F-Droid**:

1. Zainstaluj aplikację **F-Droid** (darmowy sklep aplikacji):
   wejdź na `f-droid.org` w przeglądarce telefonu i pobierz APK,
   albo od razu: `https://f-droid.org/packages/com.termux/` → **Pobierz APK**
2. W F-Droid wyszukaj **Termux** i zainstaluj
3. Odpal Termux — przy pierwszym uruchomieniu poczekaj ~30 s, samo dogra pakiety

## Krok 2 — Zainstaluj dodatki

W Termux wpisz (Enter po każdej linii):

```bash
pkg update -y && pkg install -y python termux-api
```

To wszystko. Mikrofon i głośnik działają przez systemowy Android —
przy pierwszym nagrywaniu Termux zapyta o zgodę, naciśnij **Zezwól**.

## Krok 3 — Zdobądź darmowy klucz Gemini

1. Na telefonie (albo komputerze) wejdź na **`aistudio.google.com`**
2. Zaloguj się kontem Google
3. Kliknij **Get API key → Create API key**
4. Skopiuj klucz (wygląda jak `AIza...`) — **nikomu go nie pokazuj**

## Krok 4 — Pobierz Marudę na telefon

W przeglądarce telefonu otwórz ten link i pobierz plik:

```
https://raw.githubusercontent.com/triken007-oss/maruda/main/maruda.py
```

Potem w Termux:

```bash
cp ~/storage/downloads/maruda.py ~/
```

Całą instrukcję (ten plik) też pobierzesz stamtąd:
`https://raw.githubusercontent.com/triken007-oss/maruda/main/MARUDA_TUTORIAL.md`

## Krok 5 — Odpal Marudę

```bash
python maruda.py
```

Przy pierwszym uruchomieniu poprosi o **klucz Gemini** — wklej go.
Zapisze się w `~/.maruda_key` i więcej nie będzie pytać.

Potem:

```
ENTER = nagrywaj, q = koniec >
```

Naciśnij **Enter**, Maruda powie „nagrywam... mów!" — mów do telefonu
(max 12 s), puść, on pomyśli ~3-5 s i **odpowie głosem**.

## Tryby osobowości

```bash
python maruda.py --persona gejowy     # kampowy, dramatyczny
python maruda.py --persona skurwiel   # wulgarny szewc
python maruda.py --persona pomocnik   # uprzejmy asystent
python maruda.py --persona marudny    # domyślny, marudny szop
```

W trakcie rozmowy powiesz mu „**tryb gejowy**" / „**tryb skurwiel**"
i sam się przełączy.

## Czas nagrania

Domyślnie 12 s. Dłużej:

```bash
python maruda.py --sec 25
```

## Rozwiązywanie problemów

| Objaw | Rozwiązanie |
|---|---|
| `termux-microphone-record: command not found` | `pkg install termux-api` i **zrestartuj Termux** |
| Nie słychać / cichy | Ustawienia Android → Aplikacje → Termux → Uprawnienia → Mikrofon = Zezwól |
| `401 / API key not valid` | Zły klucz — usuń `~/.maruda_key` i odpal ponownie |
| `timeout / Cloud` | Brak internetu albo limit darmowego API — poczekaj minutę |
| Odpowiada wolno (~10 s) | Normalne — Gemini myśli; na Wi-Fi szybciej |
| Brak głosu | `pkg install termux-api` + sprawdź czy `termux-tts-speak test` działa |

## Wskazówki

- **Bateria:** Maruda działa tylko gdy Termux jest otwarty — to celowe
  (zero zużycia w tle). Zostaw Termux w tle, działa dalej.
- **Klawatura zamiast głosu:** Maruda rozumie też pisany tekst? — na razie
  nie, w przyszłości dodamy.
- **Prywatność:** audio idzie do Google Gemini (jak każdy asystent AI).
  Klucz jest Twój, limit darmowy — nie da się go „przekroczyć" poza dzienny.

---

*Maruda v1.0 — ten sam charakter co Marudek na M5StickS3.*
