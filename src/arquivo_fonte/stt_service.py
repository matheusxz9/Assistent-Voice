import os


def _suprimir_stderr():
    devnull = os.open(os.devnull, os.O_WRONLY)
    old = os.dup(2)
    os.dup2(devnull, 2)
    os.close(devnull)
    return old


def _restaurar_stderr(old):
    os.dup2(old, 2)
    os.close(old)


import speech_recognition as sr


def ouvir_microfone():
    reconhecedor = sr.Recognizer()
    reconhecedor.pause_threshold = 2.0
    reconhecedor.phrase_threshold = 0.3
    reconhecedor.non_speaking_duration = 1.0
    reconhecedor.dynamic_energy_threshold = True

    
    old = _suprimir_stderr()
    try:
        mic = sr.Microphone()
    finally:
        _restaurar_stderr(old)

    with mic as source:
        reconhecedor.adjust_for_ambient_noise(source, duration=0.5)
        print("Ouvindo...")

        try:
            audio = reconhecedor.listen(source, timeout=6, phrase_time_limit=10)
        except sr.WaitTimeoutError:
            print("Nenhuma fala detectada.")
            return None

    try:
        print("Processando fala...")
        texto = reconhecedor.recognize_google(audio, language='pt-BR')
        print(f"Você disse: {texto}")
        return texto
    except sr.UnknownValueError:
        print("Não entendi.")
        return None
    except sr.RequestError as e:
        print(f"Erro de conexão: {e}")
        return None