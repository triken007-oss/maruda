#!/usr/bin/env python3
"""Maruda — szopni asystent głosowy na Androidzie (Termux).

Działa w 100% na telefonie: mikrofon -> Gemini (słuchanie+myślenie)
-> odpowiedź -> głośnik (Android TTS).

Wymagania: Termux + termux-api + python + requests.
Klucz Gemini: https://aistudio.google.com -> Get API key (darmowy).

Użycie:
  python maruda.py                # domyślnie tryb marudny
  python maruda.py --persona gejowy
  python maruda.py --sec 20       # dluzsze nagranie
  q / Ctrl+C                      # wyjście
"""

import base64
import json
import os
import re
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

# ---------- konfiguracja ----------
KEY_FILE = Path.home() / ".maruda_key"
REC_FILE = Path.home() / "maruda_rec.aac"
GEMINI_MODELS = [
    "gemini-2.5-flash", "gemini-2.5-flash-lite",
    "gemini-3.1-flash-lite", "gemini-3.6-flash", "gemini-3.7-flash",
]
DEADLINE = 20.0

PROMPT_MARUDNY = """Jesteś Marudą — marudnym szopim asystentem głosowym. Mówisz po polsku,
sarkastycznie i z dystansem, ale konkretne odpowiedzi dajesz zawsze.
1-3 zdania, plain text — tekst pójdzie do syntezatora mowy.
Zero markdownu, zero gwiazdek, zero emoji."""

PROMPT_SKURWIEL = """Jesteś Marudą-skurwselem: maksymalnie wulgarny, przeklinający jak szewc
(kurwa, chuj, pierdol — naturalnie). Zero hamulców, zero słodyczy.
Nadal odpowiadasz konkretnie — 1-3 zdania, po polsku, plain text."""

PROMPT_GEJOWY = """Jesteś Marudą w trybie gejowym: przesadnie kampowy, dramatyczny.
Nazywasz rozmówcę „kochanie", „słoneczko". Dużo emocji i teatralnych uniesień.
Nadal odpowiadasz konkretnie — 1-3 zdania, po polsku, plain text."""

PROMPT_POMOCNIK = """Jesteś Marudą — pomocnym asystentem. Mówisz po polsku, konkretnie
 i uprzejmie, 2-3 zdania, plain text. Bez sarkazmu."""

PERSONAS = {
    "marudny": PROMPT_MARUDNY,
    "skurwiel": PROMPT_SKURWIEL,
    "gejowy": PROMPT_GEJOWY,
    "pomocnik": PROMPT_POMOCNIK,
}

PERSONA_CONFIRM = {
    "marudny": "No wreszcie. Znowu ja — marudny szop.",
    "skurwiel": "No to jazda, kurwa. Od teraz jestem skurwysynem.",
    "gejowy": "Och Kochanieee! Będzie prześlicznie!",
    "pomocnik": "Dobra, tryb pomocnika. Mów konkretnie.",
}

_persona = "marudny"


def get_key() -> str:
    key = os.environ.get("MARUDA_API_KEY", "").strip()
    if not key and KEY_FILE.exists():
        key = KEY_FILE.read_text().strip()
    if not key:
        key = input("Wklej klucz Gemini (aistudio.google.com): ").strip()
        KEY_FILE.write_text(key + "\n")
        os.chmod(KEY_FILE, 0o600)
        print("Zapisalem klucz do", KEY_FILE)
    return key


# ---------- audio ----------

def record(sec: int) -> bytes:
    """Nagraj `sec` sekund z mikrofonu -> bytes audio/aac."""
    REC_FILE.unlink(missing_ok=True)
    cmd = ["termux-microphone-record", "-f", str(REC_FILE),
           "-l", str(sec), "-e", "aac", "-r", "16000", "-c", "1"]
    print(f"[maruda] nagrywam {sec} s ... (mów!)")
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=sec + 15)
    if r.returncode != 0 or not REC_FILE.exists():
        print("[maruda] blad nagrywania:", (r.stderr or r.stdout).strip()[:200])
        return b""
    data = REC_FILE.read_bytes()
    print(f"[maruda] nagrano {len(data)//1024} KB")
    return data


def speak(text: str) -> None:
    """Odczytaj tekst przez Android TTS."""
    clean = re.sub(r"[*_`#\[\]()~]", "", text).strip()
    if not clean:
        return
    subprocess.run(["termux-tts-speak", clean],
                   capture_output=True, timeout=60)


# ---------- Gemini ----------

def gemini(audio: bytes, heard_prompt: str) -> tuple[str, str] | None:
    """audio/aac -> (uslyszał, odpowiedź). Iteruje modele w ramach deadline."""
    key = get_key()
    payload = json.dumps({
        "systemInstruction": {"parts": [{"text": PERSONAS[_persona]}]},
        "contents": [{"role": "user", "parts": [
            {"text": heard_prompt},
            {"inline_data": {"mime_type": "audio/aac",
                             "data": base64.b64encode(audio).decode()}},
        ]}],
        "generationConfig": {"temperature": 0.8, "maxOutputTokens": 300,
                             "thinkingConfig": {"thinkingBudget": 0}},
    }).encode()
    t0 = time.time()
    for i, model in enumerate(GEMINI_MODELS):
        remain = DEADLINE - (time.time() - t0)
        if remain < 2:
            break
        timeout = min(10.0 if i == 0 else 5.0, remain)
        url = ("https://generativelanguage.googleapis.com/v1beta/models/"
               f"{model}:generateContent?key={key}")
        try:
            req = urllib.request.Request(
                url, data=payload,
                headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                d = json.loads(r.read())
            parts = d["candidates"][0]["content"]["parts"]
            raw = "".join(p["text"] for p in parts
                          if "text" in p and not p.get("thought")).strip()
            m = re.search(r"\{.*\}", raw, re.S)
            if m:
                try:
                    j = json.loads(m.group(0))
                    return j.get("heard", ""), j.get("reply", "")
                except Exception:
                    pass
            return "", raw
        except Exception as e:
            print(f"[gemini] {model}: {type(e).__name__} {e}")
            continue
    return None


# ---------- intencje ----------

def local_intent(heard: str) -> str | None:
    t = heard.lower()
    if re.search(r"kt.r.a\s+godzin|kt.re\s+jest\s+godzin", t):
        return "Jest " + time.strftime("%H:%M") + "."
    if re.search(r"jaki\s+dzi.n|jaka\s+pogoda", t):
        try:
            import urllib.request as u
            d = json.loads(u.urlopen(
                "https://wttr.in/?format=j1&lang=pl", timeout=5).read())
            cur = d["current_condition"][0]
            return (f"Teraz {cur['temp_C']} stopni, {cur['weatherDesc'][0]['value'].lower()}, "
                    f"wiatr {cur['windspeedKmph']} km/h.")
        except Exception:
            return "Pogody nie umiem sprawdzić, internet świrni."
    return None


def handle_persona(text: str) -> str | None:
    global _persona
    m = re.search(r"(?:tryb|wlacz|wlącz|badz|bądź)\s*(\w+)", text.lower())
    if not m:
        return None
    key = m.group(1)
    for name in PERSONAS:
        if key.startswith(name[:5]) or name.startswith(key[:5]):
            _persona = name
            return PERSONA_CONFIRM[name]
    return None


# ---------- main ----------

def main() -> None:
    global _persona
    args = sys.argv[1:]
    sec = 12
    for i, a in enumerate(args):
        if a == "--persona" and i + 1 < len(args):
            _persona = args[i + 1]
        elif a == "--sec" and i + 1 < len(args):
            sec = int(args[i + 1])
    if _persona not in PERSONAS:
        print("Dostepne persony:", ", ".join(PERSONAS))
        sys.exit(1)

    get_key()  # wczytaj/zapytaj o klucz na starcie
    print(f"[maruda] tryb: {_persona} | Enter = mow (q = wyjdz)")

    while True:
        try:
            line = input("\nENTER = nagrywaj, q = koniec > ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            break
        if line == "q":
            break
        audio = record(sec)
        if not audio:
            continue
        print("[maruda] myślę...")
        ga = gemini(audio,
                    "Wysłuchaj nagrania (polski). Odpowiedz WYŁĄCZNIE JSON-em: "
                    '{"heard": "transkrypcja", "reply": "odpowiedź Marudy"}. '
                    "Bez markdownu. Jeśli nic nie słychać — heard puste, "
                    "reply = prośba o powtórzenie.")
        if ga is None:
            reply = "Chmura mnie zignorowała, spróbuj jeszcze raz."
            heard = ""
        else:
            heard, reply = ga
            pc = handle_persona(heard)
            if pc:
                reply = pc
            else:
                ir = local_intent(heard)
                if ir:
                    reply = ir
        print(f"TY:     {heard}")
        print(f"MARUDA: {reply}")
        speak(reply)


if __name__ == "__main__":
    main()
