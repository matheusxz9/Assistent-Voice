import os 
import subprocess
import platform

def executar_comando(texto):
    sistema = platform.system().lower() # Identifica o sistema operacional
    texto = texto.lower()

    # Abrir navegador
    if "abrir navegador" in texto or "google" in texto:
        print("Abrindo navegador...")
        if sistema == "linux":
            subprocess.run(["xdg-open", "https://www.google.com"])
        elif sistema == "windows":
            os.startfile("https://www.google.com")
        elif sistema == "darwin": # macOS
            subprocess.run(["open", "https://www.google.com"])
        return "Navegador aberto com sucesso!"
    
    # Abrir calculadora
    elif "abrir calculadora" in texto:
        print("Abrindo calculadora...")
        if sistema == "linux":
            subprocess.Popen(["gnome-calculator"]) 
        elif sistema == "windows":
            subprocess.Popen(["calc.exe"])
        elif sistema == "darwin": # macOS
            subprocess.run(["open", "-a", "Calculator"])
        return "Calculadora aberta."
    
    # Abrir Vs Code
    elif "abrir código" in texto or "visual studio" in texto:
        print("Abrindo VS Code...")
        subprocess.Popen(["code"])
        return "Abrindo o Visual Studio Code."
    
    # Comando não reconhecido
    else:
        return None
    
if __name__ == "__main__":
    comando_teste = "abrir navegador"

    print(f"Testando comando: '{comando_teste}'")
    resultado = executar_comando(comando_teste)

    if resultado:
        print(f"Comando executado: {resultado}")
    else:        
        print("Comando não reconhecido.")
