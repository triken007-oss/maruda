# Maruda

Szopni asystent głosowy — ten sam charakter co **Marudek** na M5StickS3,
ale działający na zwykłym telefonie z Androidem. Za darmo, bez serwera.

## Co jest w środku

```
maruda/
├── docs/                  # 🍎 PWA — instalowalna "apka" (GitHub Pages)
│   ├── index.html         #   główna apka (animowany szop, push-to-talk)
│   ├── manifest.webmanifest
│   ├── sw.js              #   service worker (instalowalność)
│   └── maruda.png         #   wizerunek
├── maruda.py              # 🖥️ wersja Termux (terminal, bez apki)
├── MARUDA_TUTORIAL.md     #   instrukcja PL
├── MARUDA_TUTORIAL_EN.md  #   instrukcja EN
└── gen_maruda.py          #   generator obrazka
```

## 🍎 Wersja PWA (apka)

**Link:** https://triken007-oss.github.io/maruda/

1. Otwórz link w Chrome na Androidzie
2. Menu ⋮ → **„Dodaj do ekranu głównego"** / **„Zainstaluj aplikację"**
3. W apce: ⚙ → wklej **klucz Gemini** (darmowy: `aistudio.google.com` → Get API key)
4. Przytrzymaj przycisk i mów — Maruda odpowiada głosem

Tryby: `marudny` / `gejowy` / `skurwiel` / `pomocnik` — zmiana w ustawieniach
albo komendą głosową „tryb ...".

**Dane:** tylko klucz Gemini, raz, w `localStorage` telefonu.
Żaden serwer, zero kont, zero złotych.

## 🖥️ Wersja Termux

Dla tych co wolą terminal:

```bash
pkg install python termux-api
python maruda.py --persona gejowy
```

Instrukcja krok po kroku: `MARUDA_TUTORIAL.md` (PL) / `MARUDA_TUTORIAL_EN.md` (EN).

## Jak to działa

```
mikrofon ──► MediaRecorder ──► WAV 16kHz ──► Gemini API (STT + osobowość)
                                              │
                                    {"heard": "...", "reply": "..."}
                                              ▼
                              speechSynthesis (PWA) / termux-tts-speak (Termux)
```

Klucz Gemini jest **użytkownika** — apka go nie zawiera.

## Licencja

MIT — rób co chcesz, Maruda jest dla wszystkich.
