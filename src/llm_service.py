import os
from google import genai
from dotenv import load_dotenv

load_dotenv()


def consultar_gemini(texto_usuario: str) -> str:
    api_key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
    if not api_key:
        return "Erro: nenhuma chave de API encontrada. Defina GEMINI_API_KEY no arquivo .env"

    client = genai.Client(api_key=api_key)

    try:
        print("Gemini pensando...")
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=texto_usuario
        )
        return response.text
    except Exception as e:
        return f"Erro no Gemini: {e}"


if __name__ == "__main__":
    prompt = "Diga olá e confirme que você é o Gemini."
    print(f"\n🤖 Resposta:\n{consultar_gemini(prompt)}")