import os
import sys
import ctypes

# --- Suprime erros de ALSA via handler nativo ---
try:
    asound = ctypes.cdll.LoadLibrary('libasound.so.2')
    ERROR_HANDLER_FUNC = ctypes.CFUNCTYPE(
        None, ctypes.c_char_p, ctypes.c_int,
        ctypes.c_char_p, ctypes.c_int,
    )
    asound.snd_lib_error_set_handler(ERROR_HANDLER_FUNC(lambda *args: None))
except Exception:
    pass

# --- Suprime stderr completamente ANTES de qualquer import de áudio ---
devnull_fd = os.open(os.devnull, os.O_WRONLY)
old_stderr_fd = os.dup(2)
os.dup2(devnull_fd, 2)
os.close(devnull_fd)

# sys.path ANTES dos imports locais
diretorio_atual = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, diretorio_atual)

from stt_service import ouvir_microfone
from tts_service import falar

# Restaura stderr depois de carregar os módulos de áudio
os.dup2(old_stderr_fd, 2)
os.close(old_stderr_fd)

from dotenv import load_dotenv
from google import genai
from google.genai import types
import time
import re
from tools import abrir_programa, acoes_disponiveis

load_dotenv()

instrucao_sistema = """
Você é um assistente virtual para Linux Mint.
Sua principal tarefa é ajudar o usuário a abrir aplicativos.
Quando o usuário pedir para abrir algo, use a ferramenta 'abrir_programa'.
Nomes de executáveis comuns:
- Navegador: 'firefox' ou 'google-chrome'
- Arquivos/Pastas: 'nemo'
- Editor de Código: 'code'
- Terminal: 'gnome-terminal'
- Spotify: 'spotify'
- Player de Música: 'rhythmbox'
- Calculadora: 'gnome-calculator'
"""

declaracao_abrir_programa = types.Tool(
    function_declarations=[
        types.FunctionDeclaration(
            name="abrir_programa",
            description="Abre um programa/aplicativo no computador Linux do usuário.",
            parameters=types.Schema(
                type=types.Type.OBJECT,
                properties={
                    "nome_executavel": types.Schema(
                        type=types.Type.STRING,
                        description="Nome do executável (ex: 'firefox', 'spotify', 'code')."
                    )
                },
                required=["nome_executavel"]
            )
        )
    ]
)

api_key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
if not api_key:
    print("ERRO: Defina GEMINI_API_KEY no arquivo .env")
    sys.exit(1)

client = genai.Client(api_key=api_key)

MODELO = "gemini-2.0-flash"


def processar_com_gemini(texto_usuario: str, tentativa: int = 1) -> str:
    try:
        response = client.models.generate_content(
            model=MODELO,
            contents=texto_usuario,
            config=types.GenerateContentConfig(
                tools=[declaracao_abrir_programa],
                system_instruction=instrucao_sistema
            )
        )

        for part in response.candidates[0].content.parts:
            if part.function_call:
                fn_name = part.function_call.name
                args = dict(part.function_call.args)
                print(f"Ação detectada: {fn_name} → app: {args.get('nome_executavel')}")
                if fn_name in acoes_disponiveis:
                    return acoes_disponiveis[fn_name](**args)

        return response.text

    except Exception as e:
        erro_str = str(e)

        if "429" in erro_str or "RESOURCE_EXHAUSTED" in erro_str:
            espera = 35
            match = re.search(r'retryDelay.*?(\d+)', erro_str)
            if match:
                espera = int(match.group(1)) + 2
            print(f"Cota da API esgotada. Aguardando {espera}s...")
            time.sleep(espera)
            if tentativa < 3:
                return processar_com_gemini(texto_usuario, tentativa + 1)
            return "Limite de requisições atingido. Tente novamente mais tarde."

        print(f"Erro ao processar com Gemini: {erro_str}")
        return "Desculpe, ocorreu um erro ao processar sua solicitação."


def loop_principal():
    print("=" * 50)
    print("  Assistente de Voz  |  Gemini + Edge-TTS")
    print("=" * 50)
    falar("Sistema pronto. O que deseja abrir hoje?")

    while True:
        # Suprime stderr durante cada captura de áudio (ALSA/Jack poluem o terminal)
        devnull = os.open(os.devnull, os.O_WRONLY)
        bkp = os.dup(2)
        os.dup2(devnull, 2)
        os.close(devnull)

        pergunta = ouvir_microfone()

        os.dup2(bkp, 2)
        os.close(bkp)

        if pergunta:
            print(f"\nVocê disse: {pergunta}")

            if "encerrar" in pergunta.lower() or "desligar" in pergunta.lower():
                falar("Encerrando o assistente. Até logo!")
                break

            resposta = processar_com_gemini(pergunta)

            if resposta and len(resposta) > 300:
                print(f"IA (resposta longa):\n{resposta}")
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