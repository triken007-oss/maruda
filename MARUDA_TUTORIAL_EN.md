# MARUDA — a raccoon voice assistant on YOUR Android phone (free, ~15 min)

Maruda is the same snarky raccoon as on the M5StickS3, but **living inside
your phone**. No server, no subscription, no cost — just a free Gemini API key.

**What it does:** listens in Polish, answers out loud (snarky or whatever
mode you pick), knows the time and weather, has 4 personalities.

---

## Step 1 — Install Termux

**IMPORTANT:** NOT from Google Play (it's outdated). Get it from **F-Droid**:

1. Install the **F-Droid** app (free app store):
   open `f-droid.org` in the phone browser and download the APK,
   or go straight to `https://f-droid.org/packages/com.termux/` → **Download APK**
2. In F-Droid, search **Termux** and install it
3. Launch Termux — on first run wait ~30 s, it fetches packages by itself

## Step 2 — Install the addons

In Termux, type (press Enter after each line):

```bash
pkg update -y && pkg install -y python termux-api
```

That's it. Mic and speaker go through the Android system —
the first time you record, Termux asks for permission, tap **Allow**.

## Step 3 — Get a free Gemini API key

1. On your phone (or computer) open **`aistudio.google.com`**
2. Sign in with your Google account
3. Click **Get API key → Create API key**
4. Copy the key (looks like `AIza...`) — **don't share it with anyone**

## Step 4 — Download Maruda to your phone

In the phone browser open this link and download the file:

```
https://raw.githubusercontent.com/triken007-oss/maruda/main/maruda.py
```

Then in Termux:

```bash
cp ~/storage/downloads/maruda.py ~/
```

This whole instruction set is also downloadable from:
`https://raw.githubusercontent.com/triken007-oss/maruda/main/MARUDA_TUTORIAL_EN.md`

## Step 5 — Launch Maruda

```bash
python maruda.py
```

On first run it asks for your **Gemini key** — paste it.
It saves it to `~/.maruda_key` and won't ask again.

Then:

```
ENTER = record, q = quit >
```

Press **Enter**, Maruda says "recording... talk!" — speak into the phone
(max 12 s), release, it thinks ~3-5 s and **answers out loud**.

## Personality modes

```bash
python maruda.py --persona gejowy     # campy, dramatic
python maruda.py --persona skurwiel   # vulgar, no limits
python maruda.py --persona pomocnik   # polite assistant
python maruda.py --persona marudny    # default, snarky raccoon
```

Mid-conversation just say "**tryb gejowy**" / "**tryb skurwiel**"
and it switches by itself.

## Recording length

Default is 12 s. Longer:

```bash
python maruda.py --sec 25
```

## Troubleshooting

| Symptom | Fix |
|---|---|
| `termux-microphone-record: command not found` | `pkg install termux-api` and **restart Termux** |
| Can't hear / silent | Android Settings → Apps → Termux → Permissions → Microphone = Allow |
| `401 / API key not valid` | Bad key — delete `~/.maruda_key` and run again |
| `timeout / Cloud` | No internet or free API limit — wait a minute |
| Slow reply (~10 s) | Normal — Gemini is thinking; faster on Wi-Fi |
| No voice | `pkg install termux-api` + check `termux-tts-speak test` works |

## Tips

- **Battery:** Maruda only runs while Termux is open — that's on purpose
  (zero background drain). Leave Termux in the background, it keeps working.
- **Privacy:** audio goes to Google Gemini (like every AI assistant).
  The key is yours, the free limit can't really be "exceeded".

---

*Maruda v1.0 — same character as Marudek on the M5StickS3.*
