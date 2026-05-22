#!/bin/bash
# Script para iniciar o GoParts Scraper

DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$DIR"

# Verificar se o ambiente virtual existe
if [ ! -d "venv" ]; then
    echo "❌ Ambiente virtual não encontrado!"
    echo "   Execute ./instalar.sh primeiro"
    exit 1
fi

# Ativar ambiente virtual e executar launcher
source venv/bin/activate
python launcher.py
