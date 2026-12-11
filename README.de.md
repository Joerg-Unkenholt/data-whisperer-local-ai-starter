# Data Whisperer – Build Your Own AI

**Nutze KI nicht nur. Entwickle deine eigene.**

[English README](README.md) · [Architektur](docs/ARCHITECTURE.md) · [Lernpfad](docs/LEARNING_PATH.md)

Ein bewusst kleiner Einstieg in die Entwicklung einer lokalen KI mit Python und Ollama. Anders als bei umfangreichen Assistenten geht es zunächst darum, jede Komponente verstehen, testen und selbst verändern zu können. Wir integrieren ein vorhandenes KI-Modell; wir trainieren kein eigenes Grundmodell. Wir behaupten nicht, besser als andere JARVIS-Projekte zu sein – Vergleichstests stehen aus.

## 1. Einrichten

- [Python 3.12](https://www.python.org/downloads/) installieren. Unter Windows muss `py -3.12 --version` funktionieren.
- [Ollama](https://ollama.com/download/windows) installieren und öffnen.
- Für den lokalen Betrieb Ollama über das Symbol im Infobereich vollständig beenden. In Windows nach „Umgebungsvariablen für dieses Konto bearbeiten“ suchen. Unter Benutzervariablen `OLLAMA_NO_CLOUD` mit Wert `1` und `OLLAMA_HOST` mit Wert `127.0.0.1:11434` setzen. Ollama neu starten. Diese Einstellung gilt auch für andere Ollama-Programme in diesem Konto; bei einer bestehenden Installation vorher die bisherigen Werte notieren. [Offizielle Anleitung](https://docs.ollama.com/faq).
- Projektordner vollständig entpacken; getrennt von einer bestehenden KI-Installation ablegen. Explorer-Adressleiste anklicken, `cmd` eingeben, Enter drücken.

```cmd
ollama pull qwen2.5:1.5b
py -3.12 -m local_ai --check
```

Der Download des kleinen Modells umfasst ungefähr 1 GB; das größere 7B-Modell etwa 4,7 GB (siehe [Modellbibliothek](https://ollama.com/library/qwen2.5)). Arbeitsspeicherbedarf und Geschwindigkeit hängen von der Hardware ab. Für Python und Ollama ist zusätzlicher Speicher erforderlich. Das kleinere Modell ist ein Einstieg, kein Qualitätsmaßstab.

## 2. Chat starten

`START_WINDOWS.bat` doppelt anklicken oder im gleichen Ordner ausführen:

```cmd
py -3.12 -m local_ai
```

Falls das 7B-Modell bereits vorhanden ist, lässt es sich direkt verwenden:

```cmd
py -3.12 -m local_ai --model qwen2.5:7b
```

Das Programm lädt selbst keine Modelle herunter. Wenn ein Modell fehlt, zeigt es den passenden Downloadbefehl an. Bei nicht erkanntem `ollama` das Terminal nach der Installation neu öffnen. Bei einem Verbindungsfehler prüfen, ob Ollama läuft; die erste Berechnung kann länger dauern.

## 3. Lernen durch Ausprobieren

Frage beispielsweise: „Erkläre mir in drei Sätzen, wie eine lokale KI funktioniert.“ Stelle anschließend eine Rückfrage. `/reset` leert den temporären Verlauf, `/exit` beendet den Chat. In `local_ai/session.py` kannst du die Persönlichkeit im Systemtext ändern und den Chat neu starten. Modelle können falsche Antworten geben; sie führen keine Aktionen auf dem Rechner aus.

## 4. Testen

```cmd
py -3.12 -m unittest discover -s tests -v
```

Diese Tests verwenden einen lokalen simulierten Server und benötigen kein Modell. Der Befehl `--check` prüft zusätzlich eine echte lokale Textantwort und misst die Dauer. Nach der Einrichtung WLAN und Ethernet trennen und den Befehl erneut ausführen, um den Offline-Betrieb praktisch zu überprüfen.

## 5. Datenschutz und Grenzen

Der Python-Client kommuniziert ausschließlich mit der lokalen Schnittstelle auf `127.0.0.1`. Es gibt keine Weiterleitungen, keine automatische Webrecherche, keine Dateizugriffe als KI-Werkzeug und keine Speicherung des Chatverlaufs durch diese Anwendung. Das ist keine Garantie für das Verhalten von Ollama oder Windows. Für einen strikten Offline-Test die Netzwerkverbindung physisch trennen. Die Software benötigt keinen kostenpflichtigen KI-Zugang; Strom und Hardware kosten weiterhin Geld.

## 6. Entwicklungsstand

KI-gestütztes Softwareentwicklungsprojekt von Data Whisperer. Die Git-Historie beginnt mit diesem separaten Starter, nicht mit früheren privaten Prototypen. Die öffentliche Variante enthält bewusst keine private Projektarchitektur. Version 0.1.0 ist ein Prüfstand vor Veröffentlichung; Lizenzentscheidung, Windows-Praxistest und Offline-Test sind noch offen.
