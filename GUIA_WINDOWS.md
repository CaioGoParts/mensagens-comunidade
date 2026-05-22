# 🪟 GUIA DE INSTALAÇÃO E USO - WINDOWS

## 📋 Pré-requisitos (instalar ANTES de começar)

### 1️⃣ Python 3.7 ou superior

**Como instalar:**
1. Acesse: https://www.python.org/downloads/
2. Clique em "Download Python" (versão mais recente)
3. **⚠️ IMPORTANTE:** Durante a instalação, marque a opção:
   - ✅ **"Add Python to PATH"** (na primeira tela)
4. Clique em "Install Now"
5. Aguarde a instalação
6. **Reinicie o computador** após instalar

**Como verificar se instalou:**
1. Abra o "Prompt de Comando" (pesquise "cmd" no menu iniciar)
2. Digite: `python --version`
3. Deve aparecer algo como: "Python 3.12.0"

### 2️⃣ Google Chrome

**Como instalar:**
1. Acesse: https://www.google.com/chrome/
2. Clique em "Fazer o download do Chrome"
3. Execute o instalador
4. Aguarde a instalação

---

## 🚀 INSTALAÇÃO DO SCRAPER

### Passo 1: Extrair o arquivo ZIP

1. Localize o arquivo: `goparts-scraper-comunidade-san.zip`
2. Clique com botão direito no arquivo
3. Escolha: **"Extrair tudo..."**
4. Clique em **"Extrair"**
5. Uma pasta será criada com os arquivos

### Passo 2: Instalar o scraper (primeira vez apenas)

1. Entre na pasta extraída: `goparts-scraper-comunidade-san`
2. Procure o arquivo: **`instalar.bat`**
3. **Clique duas vezes** no arquivo `instalar.bat`
4. Uma janela preta (Prompt de Comando) abrirá
5. Aguarde a instalação (pode demorar 2-3 minutos)
6. Quando aparecer "INSTALACAO CONCLUIDA!", pressione qualquer tecla
7. A janela fechará

**O que o instalador faz:**
- ✅ Verifica se Python está instalado
- ✅ Verifica se Chrome está instalado
- ✅ Cria ambiente virtual Python
- ✅ Instala todas as dependências necessárias

---

## ▶️ EXECUTAR O SCRAPER

### Toda vez que quiser usar:

1. Entre na pasta: `goparts-scraper-comunidade-san`
2. Procure o arquivo: **`iniciar.bat`**
3. **Clique duas vezes** no arquivo `iniciar.bat`
4. Uma janela abrirá com o menu

---

## 💻 COMO USAR

Após executar o `iniciar.bat`, você verá este menu:

```
=============================================
      🛒 SCRAPER GOPARTS - COMUNIDADE SAN
=============================================

Escolha uma opção:

  1 - Buscar um produto (código único)
  2 - Buscar de arquivo (múltiplos códigos)
  3 - Criar/editar arquivo de códigos
  0 - Sair

Opção: _
```

### Opção 1: Buscar um produto

1. Digite: **1** e pressione ENTER
2. Digite o código do produto (ex: 34117705216)
3. Aguarde a busca
4. A mensagem formatada aparecerá na tela
5. Copie e cole no WhatsApp

### Opção 2: Buscar múltiplos produtos de arquivo

1. Primeiro, crie um arquivo de texto com os códigos:
   - Abra o Bloco de Notas
   - Digite um código por linha:
     ```
     34117705216
     77228391970
     36318534804
     ```
   - Salve como: `meus_codigos.txt` (dentro da pasta do scraper)

2. No menu do scraper, digite: **2** e pressione ENTER
3. Digite o nome do arquivo: `meus_codigos.txt`
4. Aguarde processar todos os códigos
5. Todas as mensagens aparecerão juntas no final

### Opção 3: Criar arquivo de códigos pelo scraper

1. Digite: **3** e pressione ENTER
2. Digite um nome para o arquivo (ex: `codigos.txt`)
3. Digite os códigos, um por um
4. Digite **FIM** para terminar
5. O arquivo será salvo automaticamente

---

## 📸 EXEMPLO VISUAL

### 1. Localizar arquivos:
```
📁 goparts-scraper-comunidade-san/
   📄 instalar.bat      ← Clique aqui na PRIMEIRA vez
   📄 iniciar.bat       ← Clique aqui SEMPRE que usar
   📄 outros arquivos...
```

### 2. Primeira execução:
- Clique duplo em `instalar.bat`
- Aguarde mensagem "INSTALACAO CONCLUIDA!"

### 3. Uso normal:
- Clique duplo em `iniciar.bat`
- Use o menu para buscar produtos

---

## ❌ PROBLEMAS COMUNS

### "Python não encontrado"
**Solução:**
1. Instale Python de: https://www.python.org/downloads/
2. ⚠️ **MARQUE** a opção "Add Python to PATH"
3. **Reinicie o computador**
4. Execute `instalar.bat` novamente

### "Chrome não encontrado"
**Solução:**
1. Instale Google Chrome: https://www.google.com/chrome/
2. Execute `instalar.bat` novamente

### "Erro ao instalar dependências"
**Solução:**
1. Abra o Prompt de Comando (pesquise "cmd")
2. Digite: `python -m pip install --upgrade pip`
3. Pressione ENTER
4. Execute `instalar.bat` novamente

### "A janela fecha muito rápido"
**Solução:**
- Clique com botão direito no arquivo `.bat`
- Escolha: "Editar" ou "Abrir com → Bloco de Notas"
- Adicione `pause` no final do arquivo
- Salve e tente novamente

### "Produto indisponível"
**Isso é normal:**
- O produto realmente está sem estoque no site
- O scraper detecta isso automaticamente
- Não é erro do programa

---

## 📝 DICAS

### ✅ Criar atalho na área de trabalho:
1. Clique com botão direito em `iniciar.bat`
2. Escolha: "Criar atalho"
3. Arraste o atalho para a área de trabalho
4. Pronto! Agora pode executar direto da área de trabalho

### ✅ Organizar códigos:
- Mantenha um arquivo .txt com códigos que usa frequentemente
- Exemplo: `codigos_favoritos.txt`
- Use a Opção 2 do menu para buscar tudo de uma vez

### ✅ Copiar mensagens:
- Quando as mensagens aparecerem, selecione tudo
- Pressione: `Ctrl + C` (para copiar)
- No WhatsApp: `Ctrl + V` (para colar)

---

## 🎯 RESUMO RÁPIDO

**Primeira vez:**
1. ✅ Instalar Python (marcar "Add to PATH")
2. ✅ Instalar Chrome
3. ✅ Extrair o ZIP
4. ✅ Executar `instalar.bat`

**Toda vez que usar:**
1. ✅ Executar `iniciar.bat`
2. ✅ Escolher opção do menu
3. ✅ Copiar e enviar no WhatsApp

---

**Precisa de ajuda?** 
Revise este guia ou entre em contato com quem forneceu o scraper.

**Versão:** 1.0  
**Compatível com:** Windows 10, Windows 11  
**Última atualização:** Março 2026
