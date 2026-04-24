import sys
import os
from dotenv import load_dotenv
from google import genai
import time
# Adiciona a pasta onde o main.py está ao caminho do Python
diretorio_atual = os.path.dirname(os.path.abspath(__file__))
sys.path.append(diretorio_atual)

# Agora os imports funcionam sem o prefixo 'arquivo_fonte.'
from stt_service import ouvir_microfone
from tts_service import falar
from tools import abrir_programa, acoes_disponiveis

load_dotenv()

# 1. Configurações de Instrução do Sistema (Para o Gemini não errar os nomes dos apps no Linux)
instrucao_sistema = """
Você é um assistente virtual para Linux Mint. 
Sua principal tarefa é ajudar o usuário a abrir aplicativos.
Quando o usuário pedir para abrir algo, use a ferramenta 'abrir_programa'.
Nomes de executáveis comuns que você deve usar:
- Navegador: 'firefox' ou 'google-chrome'
- Arquivos/Pastas: 'nemo'
- Editor de Código: 'code'
- Terminal: 'gnome-terminal'
- Player de Música: 'rhythmbox'
"""

# Configura o cliente do Gemini usando a chave de API do .env
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
ferramentas = [abrir_programa]

def processar_com_gemini(texto_usuario):
    try:
        # O Gemini decide qual ferramenta usar e com quais argumentos, baseado na instrução do sistema
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=texto_usuario,
            config={
                'tools': ferramentas,
                'system_instruction': instrucao_sistema
            }
        )

        # 2. Lógica para lidar com Function Calling dinâmico
        for part in response.candidates[0].content.parts:
            if part.call:
                fn_name = part.call.name
                args = part.call.args # Aqui o Gemini passa {'nome_executavel': 'firefox'}
                
                print(f"🛠️ Ação detectada: {fn_name} para o app: {args.get('nome_executavel')}")
                
                # Executa a função passando os argumentos desempacotados
                if fn_name in acoes_disponiveis:
                    resultado_funcao = acoes_disponiveis[fn_name](**args)
                    return resultado_funcao
        
        return response.text

    except Exception as e:
        return f"Erro no processamento: {e}"

def loop_principal():
    print("Assistente Inteligente Online (Gemini + Edge-TTS)")
    falar("Sistema pronto. O que deseja abrir hoje?")
    
    while True:
        pergunta = ouvir_microfone()
        
        if pergunta:
            print(f"Você disse: {pergunta}")
            
            if "encerrar" in pergunta.lower() or "desligar" in pergunta.lower():
                falar("Encerrando o assistente. Até logo, Matheus.")
                break
            
            resposta = processar_com_gemini(pergunta)
            print(f"IA: {resposta}")
            falar(resposta)
        
        time.sleep(0.1)

if __name__ == "__main__":
    try:
        loop_principal()
    except KeyboardInterrupt:
        print("\nSaindo...")