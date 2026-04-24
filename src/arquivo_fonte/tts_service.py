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

import asyncio
import edge_tts
import os
import subprocess

# Configurações para o TTS
VOICE = "pt-BR-FranciscaNeural"
OUTPUT_FILE = "resposta_assistente.mp3"

async def gerar_audio(texto):
    # Funcão interna assíncrona para gerar o áudio usando Edge-TTS
    communicate = edge_tts.Communicate(texto, VOICE)
    await communicate.save(OUTPUT_FILE)
    old = _suprimir_stderr()
    # subprocess com DEVNULL elimina todo output do mpg123 no terminal
    subprocess.run(
        ["mpg123", "-q", OUTPUT_FILE],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )
    _restaurar_stderr(old)

def falar(texto):

    if not texto:
        return
    
    print(f"Falando: {texto}")
    try:
        # Executa a função assíncrona para gerar o áudio
        asyncio.run(gerar_audio(texto))
    except Exception as e:
        print(f"Erro ao gerar áudio: {e}")