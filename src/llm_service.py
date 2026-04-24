import os
from google import genai
from dotenv import load_dotenv

# Carrega as variáveis do .env
load_dotenv()

def consultar_gemini(texto_usuario):
    # O Client() sem argumentos busca automaticamente por GEMINI_API_KEY no ambiente
    client = genai.Client()

    try:
        print("Gemini pensando...")
        response = client.models.generate_content(
            model="gemini-3-flash-preview", 
            contents=texto_usuario
        )
        return response.text
    except Exception as e:
        return f"Erro no Gemini: {e}"

if __name__ == "__main__":
    prompt = "Diga olá para o Matheus e confirme que você é o Gemini 3."
    print(f"\n🤖 Resposta:\n{consultar_gemini(prompt)}")