#!/bin/bash
# Script de instalação do GoParts Scraper

echo "============================================="
echo "  INSTALADOR GOPARTS SCRAPER"
echo "============================================="
echo ""

# Verificar se Python está instalado
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 não encontrado!"
    echo "   Por favor, instale Python 3.7 ou superior."
    exit 1
fi

echo "✅ Python encontrado: $(python3 --version)"
echo ""

# Verificar Chrome/Chromium
if command -v google-chrome &> /dev/null || command -v chromium-browser &> /dev/null || command -v chromium &> /dev/null; then
    echo "✅ Chrome/Chromium encontrado"
else
    echo "⚠️  Chrome/Chromium não encontrado!"
    echo "   O scraper precisa do Chrome ou Chromium instalado."
    echo ""
    read -p "Deseja instalar o Chromium agora? (s/N): " -n 1 -r
    echo ""
    if [[ $REPLY =~ ^[Ss]$ ]]; then
        echo "📦 Instalando Chromium..."
        sudo apt update && sudo apt install -y chromium-browser
    else
        echo "⚠️  Continue a instalação, mas lembre-se de instalar o Chrome depois."
    fi
fi

echo ""
echo "📦 Criando ambiente virtual..."
python3 -m venv venv

echo "📥 Instalando dependências..."
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

echo ""
echo "============================================="
echo "✅ INSTALAÇÃO CONCLUÍDA!"
echo "============================================="
echo ""
echo "Para usar o scraper:"
echo "  1. Execute: ./iniciar.sh"
echo "  ou"
echo "  2. Execute: source venv/bin/activate && python launcher.py"
echo ""
