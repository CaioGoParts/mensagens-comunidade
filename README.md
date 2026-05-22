# 🛒 Scraper GoParts - Gerador de Mensagens WhatsApp

Script Python para buscar produtos no site GoParts.com.br e gerar mensagens formatadas para compartilhar na comunidade do WhatsApp.

## 📋 Funcionalidades

- ✅ Busca produtos por código no site GoParts
- ✅ Extrai informações de preço (original, com desconto, PIX)
- ✅ Captura dados de estoque e vendedor
- ✅ Gera mensagem formatada pronta para WhatsApp
- ✅ Interface de linha de comando simples
- ✅ Usa Selenium para contornar proteções anti-bot

## 🚀 Instalação

### 1. Instalar Chrome/Chromium

O script requer Google Chrome ou Chromium instalado.

**Ubuntu/Debian:**
```bash
sudo apt update
sudo apt install chromium-browser
```

### 2. Criar ambiente virtual e instalar dependências

```bash
cd "/home/caiogoparts/Área de trabalho/comunidade san"
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## 💻 Como Usar

### Método 1: Um código único

```bash
./buscar.sh 34117705216
```

### Método 2: Múltiplos códigos de uma vez

```bash
./buscar.sh 34117705216 77228391970 36318534804
```

### Método 3: Modo interativo

```bash
./buscar.sh
```

Digite os códigos separados por espaços ou cole uma lista e pressione Enter.

### Método 4: De um arquivo de texto

Crie um arquivo com um código por linha:

```bash
./buscar_arquivo.sh codigos_exemplo.txt
```

## 📤 Exemplo de Saída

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

- Python 3.7+
- Google Chrome ou Chromium
- selenium
- beautifulsoup4
- lxml
- webdriver-manager

## ⚙️ Como Funciona

1. **Selenium WebDriver**: Abre um navegador Chrome em modo headless (sem interface gráfica)
2. **Acessa a URL**: Navega até `https://goparts.com.br/{codigo}`
3. **Aguarda carregamento**: Espera 3 segundos para o JavaScript carregar os dados
4. **Extrai informações**: Usa BeautifulSoup para parsear o HTML e extrair:
   - Nome do produto
   - Preços (original e com desconto)
   - Desconto percentual
   - Informações de pagamento (PIX e parcelamento)
   - Estoque disponível
   - Vendedor/Concessionária
5. **Formata mensagem**: Gera texto formatado para WhatsApp com markdown
6. **Exibe resultado**: Mostra a mensagem pronta para copiar

## 📝 Notas

- O script usa Selenium porque o site usa proteção anti-bot
- Executa em modo headless (sem abrir janela do navegador)
- WebDriver Manager baixa automaticamente o ChromeDriver correto
- Timeout de 15 segundos para carregamento da página
- Tratamento de erros para produtos não encontrados

## 🐛 Solução de Problemas

### Erro "chromedriver not found"
Certifique-se de ter o Chrome/Chromium instalado

### Erro "403 Forbidden"
Use o script atualizado com Selenium, não a versão antiga com requests

### Página não carrega
Verifique sua conexão com a internet e se o site está acessível
