import os
import ctypes

# Suprime ALSA
try:
    asound = ctypes.cdll.LoadLibrary('libasound.so.2')
    ERROR_HANDLER_FUNC = ctypes.CFUNCTYPE(None, ctypes.c_char_p, ctypes.c_int, ctypes.c_char_p, ctypes.c_int,)
    asound.sdn_lib_error_set_handler(ERROR_HANDLER_FUNC(lambda *args: None))
except:
    pass
# Suprime Jack - redireciona stderr para /dev/null
devnull = os.open(os.devnull, os.O_WRONLY)
old_stderr = os.dup(2)
os.dup2(devnull, 2)
os.close(devnull)

#todos os imports de audios
from stt_service import ouvir_microfone
from tts_service import falar

os.dup2(old_stderr, 2) # Restaura stderr
os.close(old_stderr)

import sys
from dotenv import load_dotenv
from google import genai
import time
import re
from tools import abrir_programa, acoes_disponiveis

# Adiciona a pasta onde o main.py está ao caminho do Python
diretorio_atual = os.path.dirname(os.path.abspath(__file__))
sys.path.append(diretorio_atual)

# Agora os imports funcionam sem o prefixo 'arquivo_fonte.'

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

def processar_com_gemini(texto_usuario, tentativa=1):
    try:
        # O Gemini decide qual ferramenta usar e com quais argumentos, baseado na instrução do sistema
        response = client.models.generate_content(
            model="gemini-1.5-flash",
            contents=texto_usuario,
            config={
                'tools': ferramentas,
                'system_instruction': instrucao_sistema
            }
        )

        # 2. Lógica para lidar com Function Calling dinâmico
        for part in response.candidates[0].content.parts:
            if part.function_call:
                fn_name = part.function_call.name
                args = part.function_call.args # Aqui o Gemini passa {'nome_executavel': 'firefox'}
                print(f"Ação detectada: {fn_name} para o app: {args.get('nome_executavel')}")
                # Executa a função passando os argumentos desempacotados
                if fn_name in acoes_disponiveis:
                    return acoes_disponiveis[fn_name](**args)
        
        return response.text

    except Exception as e:
        erro_str = str(e)
        
        if "429" in erro_str or "RESOURCE_EXHAUSTED" in erro_str:
            #Tenta extrair o tempo de espera sugerido pela API
            espera = 35
            match = re.search(r'retryDelay.*?(\d+)', erro_str)
            if match:
                espera = int(match.group(1)) + 2
            print(f"Cota da API esgotada. Aguardando {espera}s...")
            time.sleep(espera)
            return processar_com_gemini(texto_usuario, tentativa + 1)
        
        print(f"Erro ao processar com Gemini: {erro_str}")
        return "Desculpe, ocorreu um erro ao processar sua solicitação."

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
            
            if resposta and len(resposta) > 300:
                print(f"IA (resposta longa, não falada): {resposta}")
                falar("Processado. Verifique o terminal para detalhes.")
            
            else:
                print(f"IA: {resposta}")
                falar(resposta)
        
        time.sleep(0.1)

if __name__ == "__main__":
    try:
        loop_principal()
    except KeyboardInterrupt:
        print("\nSaindo...")