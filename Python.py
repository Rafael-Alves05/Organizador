from pathlib import Path
import shutil

pasta_alvo = Path("teste_downloads")

if not pasta_alvo.exists():
    print("Crie a pasta 'teste_downloads' com alguns arquivos antes de rodar.")
else:
    categorias = {
        "Imagens": [".png", ".jpg", ".jpeg", ".webp"],
        "PDFs": [".pdf"],
        "Compactados": [".zip", ".rar", ".7z"],
        "Documentos": [".docx", ".txt", ".xlsx"],
    }

    for item in pasta_alvo.iterdir():
        if item.is_file():
            extensao = item.suffix.lower()
            destino_nome = "Outros"

            for categoria, extensoes in categorias.items():
                if extensao in extensoes:
                    destino_nome = categoria
                    break

            pasta_destino = pasta_alvo / destino_nome
            pasta_destino.mkdir(exist_ok=True)
            shutil.move(str(item), str(pasta_destino / item.name))

    print("Organização concluída!")
