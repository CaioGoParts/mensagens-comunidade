#!/bin/bash
# Script auxiliar para buscar produtos facilmente

# Diretório do script
DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

# Ativar ambiente virtual e executar scraper
cd "$DIR"
source venv/bin/activate
python scraper.py "$@"
