import asyncio
import edge_tts
import os

# Configurações para o TTS
VOICE = "pt-BR-FranciscaNeural"
OUTPUT_FILE = "resposta_assistente.mp3"

async def gerar_audio(texto):
    # Funcão interna assíncrona para gerar o áudio usando Edge-TTS
    communicate = edge_tts.Communicate(texto, VOICE)
    await communicate.save(OUTPUT_FILE)
    # Reproduz o áudio sem mostrar mensagens no terminal
    os.system(f"mpg123 -q {OUTPUT_FILE} 2>/dev/null")  

def falar(texto):

    if not texto:
        print(f"Falando: {texto}")
        return
    
    try:
        # Executa a função assíncrona para gerar o áudio
        asyncio.run(gerar_audio(texto))
    except Exception as e:
        print(f"Erro ao gerar áudio: {e}")

if __name__ == "__main__":
    # Teste rápido
    falar("Olá, este é um teste do sistema de texto para fala usando Edge-TTS.")