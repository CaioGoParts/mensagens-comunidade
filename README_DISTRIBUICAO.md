# 🛒 GoParts Scraper - Comunidade SAN

## 📦 O que é?

Script automatizado para buscar produtos no site GoParts.com.br e gerar mensagens formatadas prontas para compartilhar no WhatsApp da comunidade.

## 🚀 Instalação Rápida

### 1️⃣ Baixar o pacote

Extraia todos os arquivos em uma pasta.

### 2️⃣ Instalar (apenas na primeira vez)

**Linux:**
```bash
chmod +x instalar.sh
./instalar.sh
```

**Windows:**
- Certifique-se de ter Python 3.7+ e Chrome instalados
- Execute: `python -m pip install -r requirements.txt`

### 3️⃣ Executar

**Linux:**
```bash
./iniciar.sh
```

**Windows:**
```bash
python launcher.py
```

## 💻 Como Usar

### Opção 1: Interface Interativa (Recomendado)

Execute o launcher e escolha no menu:
- **1** - Buscar um produto (digite o código)
- **2** - Buscar múltiplos produtos de um arquivo
- **3** - Criar arquivo com códigos para buscar depois

### Opção 2: Linha de Comando

**Um código:**
```bash
./buscar.sh 34117705216
```

**Múltiplos códigos:**
```bash
./buscar.sh 34117705216 77228391970 36318534804
```

**De um arquivo:**
```bash
./buscar_arquivo.sh codigos_exemplo.txt
```

## 📋 Formato de Arquivo de Códigos

Crie um arquivo `.txt` com um código por linha:

```
34117705216
77228391970
36318534804
51717333528
```

## 📤 Exemplo de Mensagem Gerada

```
*Pastilhas de freio originais BMW F 800 GS Original*
👉 De *R$ 994,82* por apenas _*R$ 275,85*_ no PIX
Desconto exclusivo: *72% off* 💥

⚡ Pagamento no PIX você ganha aquele 
descontão

🚗 Consulte o site para verificar compatibilidade 

Clique no link abaixo para comprar 👇
https://goparts.com.br/34117705216
```

## 🔧 Requisitos

### Sistema
- **Linux:** Ubuntu, Debian, Fedora, etc.
- **Windows:** Windows 10/11
- **macOS:** 10.14+

### Software Necessário
- Python 3.7 ou superior
- Google Chrome ou Chromium
- Conexão com internet

### Dependências Python (instaladas automaticamente)
- selenium
- beautifulsoup4
- lxml
- webdriver-manager

## 📁 Estrutura de Arquivos

```
comunidade san/
├── launcher.py              # Interface interativa (RECOMENDADO)
├── scraper.py              # Script principal
├── buscar.sh               # Script rápido para terminal
├── buscar_arquivo.sh       # Buscar de arquivo
├── instalar.sh             # Instalador (Linux)
├── iniciar.sh              # Inicializador (Linux)
├── requirements.txt        # Dependências
├── codigos_exemplo.txt     # Exemplo de arquivo de códigos
└── README_DISTRIBUICAO.md  # Este arquivo
```

## 🐛 Solução de Problemas

### "Chrome/Chromium não encontrado"
**Linux:**
```bash
sudo apt update
sudo apt install chromium-browser
```

**Windows:**
- Baixe e instale o Google Chrome de: https://www.google.com/chrome/

### "Produto indisponível"
O produto realmente está sem estoque no site. O scraper detecta isso automaticamente.

### "Preço não encontrado"
Alguns produtos não têm preço cadastrado no sistema. Isso é normal.

### Erro 403 Forbidden
Muito raro, mas pode acontecer. Aguarde alguns minutos e tente novamente.

## 💡 Dicas de Uso

1. **Para lotes grandes:** Use arquivo de códigos em vez de digitar um por um
2. **Intervalo entre buscas:** O script aguarda 2 segundos automaticamente
3. **Copiar mensagens:** Todas as mensagens aparecem juntas no final para facilitar
4. **Produtos indisponíveis:** São automaticamente pulados e não geram mensagem

## 📞 Suporte

Criado para a Comunidade SAN
Script desenvolvido para facilitar o compartilhamento de produtos GoParts

---

**Versão:** 1.0  
**Última atualização:** Março 2026
