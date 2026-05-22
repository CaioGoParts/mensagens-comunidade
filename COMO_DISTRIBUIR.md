# 📤 INSTRUÇÕES DE DISTRIBUIÇÃO

## ✅ Pacote Criado

**Arquivo:** `goparts-scraper-comunidade-san.zip` (13KB)

## 📋 O que está incluído:

- ✅ Script principal (scraper.py)
- ✅ Interface amigável (launcher.py)
- ✅ Instaladores para Linux e Windows
- ✅ Scripts de linha de comando
- ✅ Documentação completa
- ✅ Arquivo de exemplo com códigos

## 🚀 Como o destinatário deve usar:

### No Linux:

1. **Extrair o ZIP:**
   ```bash
   unzip goparts-scraper-comunidade-san.zip
   cd goparts-scraper-comunidade-san
   ```

2. **Instalar (primeira vez apenas):**
   ```bash
   ./instalar.sh
   ```

3. **Executar:**
   ```bash
   ./iniciar.sh
   ```

### No Windows:

1. **Extrair o ZIP** (clicar com botão direito > Extrair tudo)

2. **Instalar (primeira vez apenas):**
   - Clicar duas vezes em `instalar.bat`
   - Aguardar a instalação

3. **Executar:**
   - Clicar duas vezes em `iniciar.bat`

## 📝 Pré-requisitos que o usuário precisa ter:

### Linux:
- Python 3.7+ (geralmente já vem instalado)
- Chrome ou Chromium (o instalador oferece instalar)

### Windows:
- Python 3.7+ → https://www.python.org/downloads/
  - ⚠️ **IMPORTANTE:** Marcar "Add Python to PATH" durante instalação
- Google Chrome → https://www.google.com/chrome/

## 💡 Dicas para o usuário:

1. **Interface amigável:** O launcher.py oferece um menu interativo
2. **Arquivo de códigos:** Pode criar um arquivo .txt com códigos, um por linha
3. **Múltiplos códigos:** Pode buscar vários produtos de uma vez
4. **Produtos indisponíveis:** São detectados automaticamente

## 📱 Exemplo de uso:

Após executar o `iniciar.sh` ou `iniciar.bat`:

```
============================================
       🛒 SCRAPER GOPARTS - COMUNIDADE SAN
============================================

Escolha uma opção:

  1 - Buscar um produto (código único)
  2 - Buscar de arquivo (múltiplos códigos)
  3 - Criar/editar arquivo de códigos
  0 - Sair

Opção: _
```

## 🔧 Solução de problemas comuns:

### "Python não encontrado"
- **Linux:** `sudo apt install python3`
- **Windows:** Instalar de python.org e reiniciar o computador

### "Chrome não encontrado"
- **Linux:** `sudo apt install chromium-browser`
- **Windows:** Instalar Google Chrome

### "Módulo não encontrado"
- Executar novamente o instalador (instalar.sh ou instalar.bat)

## 📦 Estrutura do pacote:

```
goparts-scraper-comunidade-san/
│
├── 🐧 LINUX:
│   ├── instalar.sh       → Instalador
│   ├── iniciar.sh        → Executar scraper
│   ├── buscar.sh         → Busca rápida via terminal
│   └── buscar_arquivo.sh → Buscar de arquivo via terminal
│
├── 🪟 WINDOWS:
│   ├── instalar.bat      → Instalador
│   └── iniciar.bat       → Executar scraper
│
├── 🐍 SCRIPTS PYTHON:
│   ├── launcher.py       → Interface interativa (RECOMENDADO)
│   ├── scraper.py        → Motor de busca
│   └── requirements.txt  → Dependências
│
└── 📚 DOCUMENTAÇÃO:
    ├── README.md         → Manual completo
    └── codigos_exemplo.txt → Exemplo de arquivo
```

## 🎯 Próximos passos:

1. ✅ Envie o arquivo `goparts-scraper-comunidade-san.zip`
2. 📧 Compartilhe este documento ou o README.md com o destinatário
3. 💬 Instrua sobre a instalação conforme o sistema operacional
4. 🎉 Pronto para usar!

---

**Criado para:** Comunidade SAN  
**Versão:** 1.0  
**Data:** Março 2026
