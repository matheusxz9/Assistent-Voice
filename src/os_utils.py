import platform

def identificar_os():
    sistema = platform.system()

    if sistema == "Windows":
        print("Você está usando o Windows.")
    elif sistema == "Linux":
        print("Você está usando o Linux.")
    elif sistema == "Darwin":
        print("Você está usando o macOS.")
    else:
        return f"Sistema operacional desconhecido: {sistema}"

print(identificar_os())