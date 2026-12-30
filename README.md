# Organizador Automático de Arquivos

Script simples em Python para organizar automaticamente os arquivos de uma pasta em subpastas separadas por tipo de extensão.

## O que ele faz

Lê os arquivos dentro da pasta `teste_downloads` e move cada um para a subpasta correspondente (criando a pasta automaticamente se ela ainda não existir):

- **Imagens:** `.png`, `.jpg`, `.jpeg`, `.webp`
- **PDFs:** `.pdf`
- **Compactados:** `.zip`, `.rar`, `.7z`
- **Documentos:** `.docx`, `.txt`, `.xlsx`
- **Outros:** qualquer outra extensão

## Tecnologias utilizadas

- Python 3 (apenas bibliotecas nativas: `pathlib` e `shutil`, sem necessidade de `pip install`)

## Como usar

1. Coloque o arquivo `main.py` na pasta `organizador`.
2. Crie uma subpasta chamada `teste_downloads` dentro de `organizador` e adicione alguns arquivos de teste.
3. Abra o terminal na pasta `organizador` e rode:

```bash
python main.py
```

## Próximas melhorias

- Ignorar ou renomear arquivos duplicados para não sobrescrever nada
- Adicionar opção para incluir a data no nome do arquivo ao mover
