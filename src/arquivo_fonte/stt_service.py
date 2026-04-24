import speech_recognition as sr

def ouvir_microfone():
    # Cria um reconhecedor de fala
    reconhecedor = sr.Recognizer()

    with sr.Microphone() as source:
        # Ajusta o ruído ambiente
        print("Ajustando o ruído ambiente...")
        reconhecedor.adjust_for_ambient_noise(source, duration=1)

        print("Diga algo...")

        # Ouve o que o usuário diz
        audio = reconhecedor.listen(source)

    try:
        # Envia o audio para o Google Speech Recognition
        print("Processando fala...")
        texto = reconhecedor.recognize_google(audio, language='pt-BR')

        print(f"Você disse: {texto}")
        return texto
    
    except sr.UnknownValueError:
        print("Não entendi o que você disse.")
    except sr.RequestError as e:
        print(f"Erro de conexão com o serviço: {e}")

if __name__ == "__main__":
    ouvir_microfone()
