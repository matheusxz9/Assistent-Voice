# Assistant Voice

Assistente de voz em Python que usa um modelo de linguagem (LLM) para interpretar comandos falados e executar ações no sistema operacional, como abrir aplicativos, com respostas por voz.

A Python voice assistant that uses an LLM to interpret spoken commands and execute actions on the operating system (e.g. opening apps), responding with speech.

## Stack

- Python 3
- Google Gemini (LLM) — interpretação de comandos e conversa
- SpeechRecognition + sounddevice — captura e transcrição de áudio
- edge-tts — síntese de voz (respostas faladas)
- mpg123 — reprodução de áudio

## Funcionalidades / Features

- Comandos de voz para abrir aplicativos do sistema operacional
- Conversa natural com LLM (Gemini)
- Respostas em áudio via TTS (edge-tts)
- Captura de áudio por microfone com cancelamento de ruído (scipy)
- Arquitetura modular: captura de áudio, TTS, LLM e ações de sistema separados

## Como rodar / Running

```bash
pip install -r requeriments.txt
# configure sua chave da API Gemini em uma variável de ambiente (GEMINI_API_KEY)
python src/arquivo_fonte/main.py
```

## Estrutura / Structure

```text
src/
  audio_capture.py          # captura de áudio do microfone
  llm_service.py            # integração com o LLM (Gemini)
  edge-tts_service.py       # síntese de voz
  action_service.py         # interpretação de intenções
  os_utils.py               # ações no sistema operacional
  models_ai.py              # modelos/configurações de IA
```