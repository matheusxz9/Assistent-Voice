import asyncio
import edge_tts
import os

TEXTO = "Olá! Eu sou uma voz neural de alta qualidade."
VOICE = "pt-BR-FranciscaNeural"
OUTPUT_FILE = "resposta_edge.mp3"

async def main():
    communicate = edge_tts.Communicate(TEXTO, VOICE)
    await communicate.save(OUTPUT_FILE)
    os.system(f"mpg123 {OUTPUT_FILE}")

if __name__ == "__main__":
    asyncio.run(main())