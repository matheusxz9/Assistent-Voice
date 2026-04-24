import subprocess
import platform


def abrir_programa(nome_executavel: str) -> str:
    """
    Abre um programa no computador.
    Args:
        nome_executavel: O nome do executável do programa (ex: 'firefox', 'nemo', 'code').
    """
    sistema = platform.system().lower()
    try:
        if sistema == "linux":
            subprocess.Popen(
                [nome_executavel],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                stdin=subprocess.DEVNULL
            )
            return f"Ok, abrindo o {nome_executavel}."
        elif sistema == "darwin":
            subprocess.Popen(
                ["open", "-a", nome_executavel],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            return f"Ok, abrindo o {nome_executavel}."
        elif sistema == "windows":
            subprocess.Popen(
                [nome_executavel],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            return f"Ok, abrindo o {nome_executavel}."
        else:
            return "Sistema operacional não suportado para esta ação."
    except FileNotFoundError:
        return f"Não consegui encontrar o programa '{nome_executavel}'. Verifique se está instalado."
    except Exception as e:
        return f"Não consegui abrir o programa. Erro: {e}"


acoes_disponiveis = {
    "abrir_programa": abrir_programa
}