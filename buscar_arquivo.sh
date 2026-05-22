#!/bin/bash
# Script para buscar múltiplos produtos de um arquivo

# Diretório do script
DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

# Verificar se foi passado um arquivo
if [ -z "$1" ]; then
    echo "❌ Uso: $0 <arquivo_com_codigos.txt>"
    echo "Exemplo: $0 codigos_exemplo.txt"
    exit 1
fi

if [ ! -f "$1" ]; then
    echo "❌ Arquivo não encontrado: $1"
    exit 1
fi

# Ler códigos do arquivo e passar como argumentos
cd "$DIR"
source venv/bin/activate

# Ler todos os códigos e passar como argumentos
CODIGOS=$(cat "$1" | tr '\n' ' ')
python scraper.py $CODIGOS
