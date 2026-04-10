import os
import shutil
from pathlib import Path

PASTA_ALVO = Path.home() / "C:/Users/felip/Downloads"

CATEGORIAS = {
    "Imagens":    [".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"],
    "Documentos": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".csv"],
    "Videos":     [".mp4", ".mov", ".avi", ".mkv"],
    "Audio":      [".mp3", ".wav", ".flac", ".ogg"],
    "Codigo":     [".py", ".js", ".html", ".css", ".json"],
    "Compactados":[".zip", ".rar", ".tar", ".gz"],
}

def extensao_para_categoria(ext):
    for categoria, extensoes in CATEGORIAS.items():
        if ext.lower() in extensoes:
            return categoria
    return "Outros"

def organizar():
    arquivos = [f for f in PASTA_ALVO.iterdir() if f.is_file()]
    
    movidos = 0
    for arquivo in arquivos:
        ext = arquivo.suffix
        destino_nome = extensao_para_categoria(ext)
        destino = PASTA_ALVO / destino_nome
        
        destino.mkdir(exist_ok=True)
        shutil.move(str(arquivo), str(destino / arquivo.name))
        print(f"Movido: {arquivo.name} → {destino_nome}/")
        movidos += 1
    
    print(f"\nPronto! {movidos} arquivo(s) organizados.")

if __name__ == "__main__":
    organizar()