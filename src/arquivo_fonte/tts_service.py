import os
import asyncio
import subprocess
import edge_tts


def _suprimir_stderr():
    devnull = os.open(os.devnull, os.O_WRONLY)
    old = os.dup(2)
    os.dup2(devnull, 2)
    os.close(devnull)
    return old


def _restaurar_stderr(old):
    os.dup2(old, 2)
    os.close(old)


VOICE = "pt-BR-FranciscaNeural"
OUTPUT_FILE = "/tmp/resposta_assistente.mp3"  # /tmp evita conflito de permissões


async def _gerar_audio(texto: str):
    communicate = edge_tts.Communicate(texto, VOICE)
    await communicate.save(OUTPUT_FILE)
    subprocess.run(
        ["mpg123", "-q", OUTPUT_FILE],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )


def falar(texto: str):
    if not texto or not texto.strip():
        return

    print(f"Falando: {texto}")
    old = _suprimir_stderr()
    try:
        asyncio.run(_gerar_audio(texto))
    except Exception as e:
        print(f"Erro ao gerar áudio: {e}")
    finally:
        _restaurar_stderr(old)