import sounddevice as sd
import numpy as np
from scipy.io.wavfile import write

def gravar_audio(segundos, nome_arquivo):
    fs = 44100 # Frequência de amostragem

    print(f"Gravando {segundos} segundos...")

    # Captura o áudio do microfone
    gravacao = sd.rec(int(segundos * fs), samplerate=fs, channels=2)

    sd.wait() # Espera a gravação terminar

    print("Gravação finalizada.")

    # Salva o áudio em um arquivo WAV
    write(nome_arquivo, fs, gravacao)
    print(f"Áudio salvo como {nome_arquivo}")

if __name__ == "__main__":
    duracao = 5 # Duração da gravação em segundos
    nome_arquivo = "saida_audio.wav"
    gravar_audio(duracao, nome_arquivo)