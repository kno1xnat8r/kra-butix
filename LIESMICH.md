# Tabata Trainer – Quelldateien

Dieser Zweig (`quelle`) enthält die Werkstatt der App. Die veröffentlichte App liegt im Zweig `main` (GitHub Pages).

## Inhalt

| Pfad | Zweck |
|---|---|
| `app.src.html` | Quellcode der App (eine Datei: HTML, CSS, JavaScript). Versionsnummer in `APP_VERSION`, Verlauf in `VERSION_LOG`. |
| `build.py` | Baut aus `app.src.html` die drei Ausführungen (siehe unten). |
| `img2/` | Die 48 Übungsbilder, Dateiname = Übungs-ID (`id` in `EXERCISES`). |
| `assets/` | Eingebettete Schriften (Audiowide, Orbitron) und das stille Video gegen das Abdunkeln. |
| `pwa/icons/` | App-Icons (normal, maskable, Apple, Favicon). |
| `animationen/` | Animationen als GIF, Dateiname = Übungs-Kennung (z. B. `kreuzheben.gif`). `build.py` wandelt sie mit ffmpeg in kleine MP4-Videos um (Ordner `anim/`, wird nicht gespeichert). |

## Bildnachweis

Die Übungsbilder (`img2/`) und das App-Icon (`pwa/icons/`) wurden mit ChatGPT (OpenAI) erzeugt und anschließend zugeschnitten und angepasst.
Schriften in `assets/`: Audiowide und Orbitron, beide unter der SIL Open Font License 1.1.

## Bauen

```bash
python3 build.py
```

Ergebnis:
1. `dist/` – die App (PWA) für GitHub Pages. Inhalt in den Zweig `main` kopieren und hochladen.
2. `/home/user/tabata-trainer-v<VERSION>-offline.html` – Offline-Einzeldatei (Zielordner als Argument änderbar: `python3 build.py ZIELORDNER`).
3. `index.html` – Claude-Vorschau (Testbühne).

## Neue Version

1. In `app.src.html` `APP_VERSION` erhöhen und oben in `VERSION_LOG` einen Eintrag ergänzen.
2. `python3 build.py`
3. Erst in der Vorschau prüfen, dann `dist/` nach `main` kopieren und hochladen.
   Der Service Worker bekommt pro Version einen neuen Cache-Namen, die App zeigt dann „Neue Version verfügbar“.
