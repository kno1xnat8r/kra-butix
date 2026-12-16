# Tabata Trainer: Übergabe an eine neue Sitzung

Stand: **v4.14** (16.12.2026, in `quelle`, noch nicht auf `main`). Dieses Dokument fasst Absprachen, Entscheidungen und bekannte Fallstricke zusammen, die nicht aus dem Code allein hervorgehen. Technische Bauanleitung: `LIESMICH.md`.

## Zusammenarbeit

- Sprache: **Deutsch**. Rolle: kritischer, aber fairer Sparringspartner. Widersprechen, wenn etwas unlogisch ist; Fakten, Einschätzungen und Vermutungen klar trennen.
- **Erst Rückfragen klären, dann bauen.** Bei Unklarheiten fragen, nicht raten.
- **Design-Änderungen:** zuerst Screenshots zeigen (Vergleich vorher/nachher), erst nach Zustimmung einbauen.
- **Ablauf jeder Änderung:**
  1. In `quelle` umsetzen, `APP_VERSION` erhöhen, Eintrag oben in `VERSION_LOG`.
  2. `python3 build.py`, mit Playwright testen (Chromium ist vorinstalliert).
  3. Claude-Vorschau (Artifact) aktualisieren, `quelle` pushen.
  4. Erst nach **„hochladen“** der Nutzerin bzw. des Nutzers: `dist/` nach `main` kopieren und pushen.
  5. Offline-Datei `tabata-trainer-v<VERSION>-offline.html` als Datei mitschicken.
- **Versionen:** kleine Änderung = zweite Stelle +1 (4.12 → 4.13, auch zweistellig: 4.9 → 4.10), großer Umbau = erste Stelle +1. Unveröffentlichte Zwischenstände heißen z. B. „3.5-Entwurf“.
- Bei jeder Antwort sagen, was getestet wurde und was nicht (vor allem: nicht auf echtem iPad/Android getestet).

## Umgebung und Veröffentlichung

- Repository `kno1xnat8r/kra-butix` (öffentlich). Zweige:
  - `main`: veröffentlichte App, GitHub Pages: https://kno1xnat8r.github.io/kra-butix/ — nur Build-Ergebnis, nicht von Hand bearbeiten.
  - `quelle`: Quellcode, Bilder, Animationen, Build-Skript.
- GitHub Pages ist auf `main` / `(root)` eingestellt. Pages-Einstellungen sind für Claude über die API gesperrt; die Nutzerin bzw. der Nutzer ändert sie selbst.
- Commits als `Claude <noreply@anthropic.com>`, sonst zeigt GitHub „Unverified“.
- Push nur möglich, wenn die Claude-GitHub-App für das Repository installiert ist (ist sie).
- Die Cloud-Umgebung erreicht `github.io` nicht; ob eine Version live ist, kann nur die Nutzerin bzw. der Nutzer prüfen.
- Drei Ausführungen aus einem Quellcode (`BUILD`): `app` (PWA), `offline` (Einzeldatei, alles eingebettet), `vorschau` (Claude-Artifact, gelbes Schild „VORSCHAU“). Die Claude-Vorschau ist ein privates Artifact der Nutzerin bzw. des Nutzers; aktueller Link: https://claude.ai/artifact/MK4DjRg6oaYLxaoSRtWerT (Slug `a47c2528-b162-43d7-8e83-ccc3316cb360`, Fähigkeit `downloads` für die Sicherungsdatei angemeldet). Veröffentlichen mit `publish_files` aus einer Kopie im Scratchpad (`index.html`, `img2/`, `anim/`), da Dateien außerhalb des Arbeitsordners abgelehnt werden.
- Geräte: Android-Handy (App über **Chrome** installiert, damit kein Brave-Abzeichen), **iPad** (Safari, Home-Bildschirm-App).

## Inhalt und Regeln der App

- 48 Übungen, Kennung = `id` in `EXERCISES` = Bild-/Animations-Dateiname. Gelöscht wurden Skater Jumps und Pallof Press — nicht wieder einführen. Keine neuen Übungen ohne ausdrücklichen Wunsch. v4.14 brachte sieben neue (Namen englisch, Bilder aus dem Session-3-Plan ausgeschnitten, A/B übermalt): Butt Kicks, Standing Crunch, Reverse Lunge + Knee Up (Left/Right, Hinweis „Mit rechter/linker Variante kombinieren“), Scissor Kicks, Hold Squat, Reverse Crunches.
- Bilder: violettes Design, **ohne eingebautes A/B** (eine Übung kann je nach Session A oder B sein). Bilder wurden mit ChatGPT erzeugt (Hinweis in README/LIESMICH).
- Bandfarben bleiben wie in `EXERCISES`, auch wenn ein Bild eine andere Farbe zeigt.
- Original-Sessions 1–3 sind fest; eigene Sessions: max. 5, je 1–5 Blöcke.
- Paarungsempfehlung A/B nach Körperregion (`PAIR`); Warnungen sind Hinweise, keine Verbote.
- Training: 10 s Bereit, je Block 8 × (20 s Belastung / 10 s Pause), keine Pause zwischen Blöcken. Ende: „Geschafft!“-Bildschirm, Musik läuft 10 s weiter.
- **Animationen** (`animationen/<id>.gif` → `anim/<id>.mp4`, 25 fps):
  - In Schleife **nur** in der Pause bzw. Bereit-Phase vor dem **allerersten** Durchgang der Übung in der Session (auch wenn sie in späteren Blöcken wiederkommt).
  - Sonst Standbild mit Knopf „▶ Bewegung“, der die Animation **zweimal** abspielt.
  - Pause im Training hält die Animation an.
  - Übungsdatenbank: Animation erst nach Tipp auf ▶ (Neon-Verlauf, kein Leuchtschein), Pause mit ❚❚; Kennzeichen ▶ neben „BAND“; Filter „Mit Animation“.
- Musik: eigene Tracks (IndexedDB), ein Track pro Block, synchron zur App-Uhr über den **Vorlauf** (Sekunde, an der im Track die erste Belastung beginnt). Vorlauf mit Komma eingebbar. Mit Musik keine Pieptöne; im Training umschaltbar.
- Sicherungsdatei: Sessions, Kategorie-Änderungen, Einstellungen und `musikTracks` (Vorlauf/Reihenfolge nach Dateiname), keine Musikdateien.

## Bekannte Fallstricke (nicht wieder einbauen)

- **Safari/iPad:** Musikdatei-Einträge in IndexedDB nie neu schreiben, sonst wird die Datei unbrauchbar und die Musik bleibt stumm. Deshalb liegen Vorlauf/Reihenfolge getrennt im Store `meta`.
- **Safari/iPad:** Musik muss beim Antippen von „Start“ wirklich anlaufen; bei Vorlauf < 10 s läuft sie stumm an statt zu pausieren.
- **Safari/iPad:** `accept="audio/*"` graut MP3s aus → auf iOS ohne Filter, Prüfung in JS.
- **Safari/iPad:** Doppeltipp-Zoom per `touch-action:manipulation` verhindert.
- **Bildschirm wach halten:** zuerst Wake-Lock-API; das stille Video (mit Tonspur, nicht stumm) nur als Ersatz — es störte auf dem iPad die Musik.
- **Animationen:** GIFs mit sehr niedriger Bildrate führten zu fehlerhaftem Wiederholen → Umwandlung auf 25 fps, Wiederholen per JS statt `loop`.
- **Updates:** Service Worker mit Cache-Namen `tabata-v<VERSION>`. Einstellungen → „App-Version und Updates“ mit „Nach Updates suchen“ und „Update erzwingen“ (Daten bleiben erhalten). Auf dem iPad niemals das App-Icon löschen lassen, ohne vorher zu sichern (löscht alle Daten).
- localStorage-Schlüssel `tabata-trainer-v2` beibehalten (sonst gehen Sessions verloren). IndexedDB `tabata-music` Version 2 (Stores `tracks`, `meta`).

## Offen / ungetestet

- Auf dem echten iPad noch nicht bestätigt: Musik ohne Aussetzer während Animationen (v4.9+), Musik nach Vorlauf-Änderung (v4.7), Dateiauswahl für MP3 (v4.3).
- Weitere Animationen folgen; die Nutzerin bzw. der Nutzer lädt GIFs nach `quelle/animationen/`.
