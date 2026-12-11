# Data Whisperer – Build Your Own AI

**Nutze KI nicht nur. Entwickle deine eigene.**

[English README](README.md) · [Architektur](docs/ARCHITECTURE.md) · [Lernpfad](docs/LEARNING_PATH.md)

Ein bewusst kleiner Einstieg in die Entwicklung einer lokalen KI mit Python und Ollama. Anders als bei umfangreichen Assistenten geht es zunächst darum, jede Komponente verstehen, testen und selbst verändern zu können. Wir integrieren ein vorhandenes KI-Modell; wir trainieren kein eigenes Grundmodell. Wir behaupten nicht, besser als andere JARVIS-Projekte zu sein – Vergleichstests stehen aus.

## 1. Starten und einrichten

1. Das vollständige Projekt in einen separaten Ordner entpacken und `START_WINDOWS.bat` doppelt anklicken.
2. Falls Python 3.12 oder neuer beziehungsweise Ollama fehlt, den Hinweisen im Fenster folgen. Offizielle Downloads: [Python](https://www.python.org/downloads/), [Ollama](https://ollama.com/download/windows). Ollama über das Windows-Startmenü starten. Der Starter installiert diese Fremdprogramme nicht ungefragt.
3. Ein bereits vorhandenes passendes KI-Modell wird wiederverwendet. Sind beide Qwen-Modelle vorhanden, erscheint eine Auswahl. Fehlen beide, wird der Download von Qwen 2.5 1.5B angeboten (ca. 1 GB). Erst nach Bestätigung startet der Download. Bereits vorhandene Modelle bleiben erhalten.
4. Der Starter prüft automatisch eine echte lokale KI-Antwort und öffnet anschließend den Chat.

Für den lokalen Betrieb Ollama über das Symbol im Infobereich vollständig beenden. In Windows nach „Umgebungsvariablen für dieses Konto bearbeiten“ suchen. Unter Benutzervariablen `OLLAMA_NO_CLOUD` mit Wert `1` und `OLLAMA_HOST` mit Wert `127.0.0.1:11434` setzen. Ollama neu starten. Diese Einstellung gilt auch für andere Ollama-Programme in diesem Konto; bei einer bestehenden Installation vorher die bisherigen Werte notieren. [Offizielle Anleitung](https://docs.ollama.com/faq). Der Starter ändert diese Einstellungen nicht selbst. Für einen strikten Offline-Test WLAN und Ethernet trennen.

## 2. Alternative für Entwickler

Im Projektordner die Explorer-Adressleiste anklicken, `cmd` eingeben, Enter drücken.

```cmd
py -3.12 -m local_ai --setup --language de
py -3.12 -m local_ai --check --language de
py -3.12 -m local_ai --model qwen2.5:7b --language de
```

Nur `--setup` bietet einen Modelldownload an. Ohne diese Option wird nichts heruntergeladen. `--check` allein prüft eine kurze Antwort und beendet sich wieder. Der Test misst die Erreichbarkeit, nicht die Qualität der KI. Das größere 7B-Modell benötigt etwa 4,7 GB Downloadspeicher, zusätzliche Modelllaufzeit und Speicher hängen von der Hardware ab ([Modellbibliothek](https://ollama.com/library/qwen2.5)). Auch Python und Ollama benötigen freien Speicher. Englische Bedienung: `START_WINDOWS.bat --language en`. Bei anderer installierter Python-Version ab 3.12 kann der passende Python-Befehl verwendet werden.

### Linux

Python ab 3.12 und [Ollama](https://docs.ollama.com/linux) installieren, Ollama starten und im entpackten Projektordner ein Terminal öffnen:

```bash
python3 -m local_ai --setup --language de
python3 -m local_ai --check --language de
```

Linux Mint 22.3 wurde praktisch getestet. macOS ist noch nicht getestet.

## 3. Lernen durch Ausprobieren

Frage beispielsweise: „Erkläre mir in drei Sätzen, wie eine lokale KI funktioniert.“ Stelle anschließend eine Rückfrage. `/reset` leert den temporären Verlauf, `/exit` beendet den Chat. In `local_ai/session.py` kannst du die Persönlichkeit im Systemtext ändern und den Chat neu starten. Modelle können falsche Antworten geben; sie führen keine Aktionen auf dem Rechner aus.

## 4. Testen

```cmd
py -3.12 -m unittest discover -s tests -v
```

Die 35 automatisierten Tests verwenden simulierte lokale HTTP-Server und Testobjekte. Sie prüfen auch Modellauswahl, Downloadfreigabe, Fortschritt, Fehler und Wiederverwendung vorhandener Modelle; kein echtes Modell wird heruntergeladen. Der Befehl `--check` prüft zusätzlich eine echte lokale Textantwort und misst die Dauer. Nach der Einrichtung WLAN und Ethernet trennen und den Befehl erneut ausführen, um den Offline-Betrieb praktisch zu überprüfen.

## 5. Datenschutz und Grenzen

Der Python-Client kommuniziert ausschließlich mit der lokalen Schnittstelle auf `127.0.0.1`. Es gibt keine Weiterleitungen, keine automatische Webrecherche, keine Dateizugriffe als KI-Werkzeug und keine Speicherung des Chatverlaufs durch diese Anwendung. Das ist keine Garantie für das Verhalten von Ollama oder Windows. Für einen strikten Offline-Test die Netzwerkverbindung physisch trennen. Die Software benötigt keinen kostenpflichtigen KI-Zugang; Strom und Hardware kosten weiterhin Geld.

## 6. Entwicklungsstand

KI-gestütztes Softwareentwicklungsprojekt von Data Whisperer. Die Git-Historie beginnt mit diesem separaten Starter, nicht mit früheren privaten Prototypen. Die öffentliche Variante enthält bewusst keine private Projektarchitektur. Version 0.1.1 ist ein früher Lern- und Entwicklungsstand.

### Testergebnisse vom 11.12.2026

- Windows: Start und Chat auf einem Rechner mit vorhandener Ollama-Installation bestätigt.
- Linux Mint 22.3, Python 3.12.3, 8 GB RAM, CPU-Betrieb: lokaler Chat mit Qwen 2.5 1.5B und 35 automatisierte Tests erfolgreich.
- Linux-Funktionstest bei laut Projektinhaber ausgeschaltetem WLAN: lokale Antwort nach 1,7 Sekunden, Exit-Code 0. Einzelmessung, kein Leistungsvergleich und kein vollständiger Netzwerksicherheitsnachweis.
- Drei initiale GitHub-Workflow-Durchläufe erfolgreich.
- Unabhängiger Einsteigertest und weitergehende Neuinstallationstests sind noch offen.

## 7. Lizenz

Quellcode und Dokumentation des Starters stehen im Umfang der bestehenden Rechte unter der [MIT-Lizenz](LICENSE). Ollama und Qwen behalten ihre eigenen Lizenzen. KI-Modelle sind nicht Bestandteil dieses Repositorys.
