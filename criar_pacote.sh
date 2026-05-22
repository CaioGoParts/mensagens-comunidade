#!/bin/bash
# Script para criar pacote de distribuição

echo "📦 Criando pacote de distribuição..."
echo ""

DIST_DIR="goparts-scraper-comunidade-san"
ZIP_FILE="goparts-scraper-comunidade-san.zip"

# Criar diretório temporário
rm -rf "$DIST_DIR"
mkdir -p "$DIST_DIR"

# Copiar arquivos necessários
echo "📋 Copiando arquivos..."
cp launcher.py "$DIST_DIR/"
cp scraper.py "$DIST_DIR/"
cp requirements.txt "$DIST_DIR/"
cp buscar.sh "$DIST_DIR/"
cp buscar_arquivo.sh "$DIST_DIR/"
cp instalar.sh "$DIST_DIR/"
cp iniciar.sh "$DIST_DIR/"
cp instalar.bat "$DIST_DIR/"
cp iniciar.bat "$DIST_DIR/"
cp README_DISTRIBUICAO.md "$DIST_DIR/README.md"
cp GUIA_WINDOWS.md "$DIST_DIR/"
cp codigos_exemplo.txt "$DIST_DIR/" 2>/dev/null || touch "$DIST_DIR/codigos_exemplo.txt"

# Tornar scripts executáveis
chmod +x "$DIST_DIR"/*.sh
chmod +x "$DIST_DIR"/*.py

# Criar ZIP
echo "🗜️  Compactando..."
rm -f "$ZIP_FILE"
zip -r "$ZIP_FILE" "$DIST_DIR"

# Limpar
rm -rf "$DIST_DIR"

echo ""
echo "✅ Pacote criado: $ZIP_FILE"
echo ""
echo "📤 Para distribuir:"
echo "   1. Envie o arquivo $ZIP_FILE"
echo "   2. Instrua o usuário a:"
echo "      - Extrair o ZIP"
echo "      - Executar ./instalar.sh (Linux) ou instalar dependências manualmente"
echo "      - Executar ./iniciar.sh para usar"
echo ""
