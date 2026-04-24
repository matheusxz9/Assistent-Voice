import os
from google import genai
from dotenv import load_dotenv

load_dotenv()
client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

print("🔍 Modelos disponíveis para você:")
#Busca por modelos de geração de conteúdo disponíveis na API do Google GenAI
for m in client.models.list():
    if 'generateContent' in m.supported_actions:
        print(f"-> {m.name}")