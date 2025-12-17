import subprocess
import sys
import os

def instalar_pyinstaller():
    """Instala o PyInstaller se não estiver instalado"""
    try:
        import PyInstaller
        print("PyInstaller já está instalado.")
    except ImportError:
        print("Instalando PyInstaller...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller"])

def gerar_executavel():
    """Gera o executável da aplicação"""
    print("Gerando executável...")
    
    # Comando para gerar o executável
    comando = [
        "pyinstaller",
        "--onefile",
        "--windowed",
        "--name=FiltroCartelas",
        "filtro_cartelas.py"
    ]
    
    try:
        subprocess.run(comando, check=True)
        print("\nExecutável gerado com sucesso!")
        print("Localização: dist/FiltroCartelas.exe")
    except subprocess.CalledProcessError as e:
        print(f"Erro ao gerar executável: {e}")

if __name__ == "__main__":
    print("=== Gerador de Executável - Filtro de Cartelas ===\n")
    
    instalar_pyinstaller()
    gerar_executavel()
    
    input("\nPressione Enter para sair...")