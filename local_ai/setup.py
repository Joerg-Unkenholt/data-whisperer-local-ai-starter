"""Interactive first-run setup. No downloads without explicit consent."""
from .client import LocalAIError, MODELS


def choose_model(client, requested=None, *, guided=False, language='en',
                 ask=input, say=print):
    def tr(de, en):
        return de if language == 'de' else en

    try:
        available = client.models()
    except LocalAIError:
        if not guided:
            raise
        say(tr('Ollama ist nicht erreichbar. Starte Ollama im Windows-Startmenue.\n'
               'Falls nicht installiert: https://ollama.com/download/windows',
               'Ollama is unreachable. Start Ollama from the Windows Start menu.\n'
               'If not installed: https://ollama.com/download/windows'))
        if ask(tr('Nach dem Start Enter druecken, X = Abbruch: ',
                  'After starting Ollama press Enter, X = cancel: ')).strip().lower() == 'x':
            return None
        available = client.models()

    installed = [model for model in MODELS if model in available]
    if requested is None and installed:
        if guided and len(installed) > 1:
            say(tr('Zwei passende lokale Modelle gefunden:', 'Two supported local models found:'))
            say('1 = qwen2.5:1.5b (small / klein)')
            say('2 = qwen2.5:7b (larger / groesser)')
            while True:
                choice = ask(tr('Auswahl [1/2, Enter = 1, X = Abbruch]: ',
                                'Choose [1/2, Enter = 1, X = cancel]: ')).strip().lower()
                if choice in ('', '1', '2'):
                    return MODELS[1 if choice == '2' else 0]
                if choice == 'x':
                    return None
        return installed[0]

    model = requested or MODELS[0]
    if model in installed:
        return model
    if not guided:
        raise LocalAIError(tr(f'Modell fehlt. Starte START_WINDOWS.bat oder: ollama pull {model}',
                              f'Model missing. Run guided setup or: ollama pull {model}'))
    size = '1 GB' if model == MODELS[0] else '4.7 GB'
    say(tr(f'Modell fehlt: {model} (ca. {size}). Internet erforderlich.',
           f'Model missing: {model} (approx. {size}). Internet required.'))
    if ask(tr('Jetzt herunterladen? [j/N]: ', 'Download now? [y/N]: ')).strip().lower() not in ('j', 'ja', 'y', 'yes'):
        say(tr('Abgebrochen. Es wurde kein Download gestartet.', 'Cancelled. No download started.'))
        return None
    client.pull(model, progress=say)
    if model not in client.models():
        raise LocalAIError(tr('Download beendet, Modell aber nicht gefunden. Bitte erneut starten.',
                              'Download ended but model not found. Please restart.'))
    return model
