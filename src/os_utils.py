import platform

def identificar_os():
    sistema = platform.system()

    if sistema == "Windows":
        return "Você está usando o Windows."
    elif sistema == "Linux":
        return "Você está usando o Linux."
    elif sistema == "Darwin":
        return "Você está usando o macOS."
    else:
        return f"Sistema operacional desconhecido: {sistema}"

print(identificar_os())