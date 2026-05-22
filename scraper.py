#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script para buscar produtos no GoParts e gerar mensagem para WhatsApp
"""

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import sys
import time
import os

# Flag de debug - pode ser ativada por variável de ambiente
DEBUG = os.getenv('DEBUG', 'false').lower() == 'true'


def limpar_preco(texto):
    """Remove formatação e retorna apenas números e vírgula"""
    if not texto:
        return ""
    # Remove R$, &nbsp;, espaços e mantém apenas números e vírgula
    return texto.replace('R$', '').replace('&nbsp;', '').replace('\xa0', '').strip()


def buscar_produto(codigo):
    """
    Busca produto no site GoParts pelo código usando Selenium
    
    Args:
        codigo (str): Código do produto
        
    Returns:
        dict: Dados do produto ou None se não encontrado
    """
    url = f"https://goparts.com.br/{codigo}?utm_source=comunidade_san&utm_medium=whatsapp"
    
    print(f"🔍 Buscando produto: {codigo}")
    print(f"📡 URL: {url}\n")
    
    driver = None
    
    try:
        # Configurar opções do Chrome
        chrome_options = Options()
        chrome_options.add_argument('--headless')  # Executar sem abrir janela
        chrome_options.add_argument('--no-sandbox')
        chrome_options.add_argument('--disable-dev-shm-usage')
        chrome_options.add_argument('--disable-blink-features=AutomationControlled')
        chrome_options.add_argument('--user-agent=Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36')
        
        # Inicializar driver
        print("🌐 Iniciando navegador...")
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=chrome_options)
        
        # Acessar página
        driver.get(url)
        
        # Aguardar carregamento
        print("⏳ Aguardando carregamento da página...")
        time.sleep(3)
        
        # Tentar aguardar um elemento específico carregar
        try:
            WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CLASS_NAME, "mainPrice"))
            )
        except:
            print("⚠️ Timeout aguardando preço - continuando mesmo assim...")
        
        # Verificar se a página carregou corretamente
        if "404" in driver.title or "não encontrado" in driver.page_source.lower():
            print("❌ Produto não encontrado (404)")
            return None
        
        # Parse HTML
        soup = BeautifulSoup(driver.page_source, 'lxml')
        
        # Debug: salvar HTML se flag ativada
        if DEBUG:
            with open(f'debug_{codigo}.html', 'w', encoding='utf-8') as f:
                f.write(driver.page_source)
            print(f"🐛 HTML salvo em debug_{codigo}.html")
        
        # Extrair dados
        dados = {
            'codigo': codigo,
            'url': url
        }
        
        # Buscar especificamente na seção do selectedSeller (produto principal)
        selected_seller = soup.find('div', id='selectedSeller')
        
        if not selected_seller:
            print("⚠️ Seção selectedSeller não encontrada")
            selected_seller = soup
        
        # Verificar se produto está indisponível
        if selected_seller:
            indisponivel = selected_seller.find(string=lambda x: x and 'Indisponível' in x)
            if indisponivel:
                print("⚠️ Produto INDISPONÍVEL no site")
                return None
        
        # Nome do produto (buscar fora do selectedSeller, no topo da página)
        titulo = soup.find('h1')
        if not titulo:
            # Tentar outras formas de encontrar o título
            titulo = soup.find('h2', class_='productName')
        if titulo:
            dados['nome'] = titulo.text.strip()
        else:
            print("⚠️ Título não encontrado")
        
        # Preço original - tentar múltiplas estratégias APENAS no selectedSeller
        preco_original = selected_seller.find('span', class_='originalPrice')
        if not preco_original:
            # Tentar encontrar por texto riscado ou outras classes
            for span in selected_seller.find_all('span'):
                if 'text-decoration' in span.get('style', '') and 'line-through' in span.get('style', ''):
                    preco_original = span
                    break
        
        if preco_original:
            dados['preco_original'] = limpar_preco(preco_original.text)
        else:
            # Tentar buscar no JavaScript/JSON da página
            scripts = soup.find_all('script')
            for script in scripts:
                if script.string and 'originalPrice' in script.string:
                    import re
                    match = re.search(r'originalPrice["\']?\s*:\s*["\']?([\d.,]+)', script.string)
                    if match:
                        dados['preco_original'] = match.group(1)
                        break
        
        # Preço principal (com desconto) APENAS no selectedSeller
        preco_principal = selected_seller.find('h2', class_='mainPrice')
        if not preco_principal:
            preco_principal = selected_seller.find('h1', class_='mainPrice')
        if not preco_principal:
            # Tentar outras variações
            preco_principal = selected_seller.find('span', class_='mainPrice')
        
        if preco_principal:
            dados['preco_desconto'] = limpar_preco(preco_principal.text)
        else:
            print("❌ Preço principal não encontrado - produto pode estar indisponível")
            return None
        
        # Verificar se conseguiu extrair o preço
        if not dados.get('preco_desconto') or dados['preco_desconto'] == 'N/A':
            print("❌ Não foi possível extrair o preço do produto")
            return None
        
        # Desconto percentual APENAS no selectedSeller
        desconto = selected_seller.find('button', class_='discountHighlight')
        if not desconto:
            desconto = selected_seller.find('span', class_='discountHighlight')
        if desconto:
            texto_desconto = desconto.text.strip()
            dados['desconto'] = texto_desconto
        
        # Informação de PIX
        for span in soup.find_all('span', class_='grayedText'):
            if 'PIX' in span.text.upper():
                dados['info_pix'] = span.text.strip()
                break
        
        # Parcelamento
        for span in soup.find_all('span', class_='grayedText'):
            if 'ou em até' in span.text or 'x de' in span.text:
                dados['parcelamento'] = span.text.strip()
                break
        
        # Estoque
        estoque = soup.find('span', class_='sellerHighlight')
        if estoque:
            dados['estoque'] = estoque.text.strip()
        
        # Vendedor
        for span in soup.find_all('span'):
            texto = span.text.strip()
            if 'Concessionária' in texto or ('Porto Alegre' in texto and len(texto) > 10):
                dados['vendedor'] = texto
                break
        
        # Marca
        img_marca = soup.find('img', class_='sellerBrand')
        if not img_marca:
            img_marca = soup.find('img', alt=True)
        if img_marca and img_marca.get('alt'):
            dados['marca'] = img_marca['alt']
        
        print("✅ Dados extraídos com sucesso!")
        return dados
        
    except Exception as e:
        print(f"❌ Erro ao processar: {e}")
        import traceback
        traceback.print_exc()
        return None
    finally:
        # Fechar navegador
        if driver:
            driver.quit()
            print("🔒 Navegador fechado")


def gerar_mensagem_whatsapp(dados):
    """
    Gera mensagem formatada para WhatsApp
    
    Args:
        dados (dict): Dados do produto
        
    Returns:
        str: Mensagem formatada
    """
    if not dados:
        return "❌ Não foi possível gerar a mensagem."
    
    # Template da mensagem personalizado
    preco_original = dados.get('preco_original', '')
    preco_desconto = dados.get('preco_desconto', 'N/A')
    desconto = dados.get('desconto', '')
    
    # Montar a linha de preço
    if preco_original:
        linha_preco = f"👉 De *R$ {preco_original}* por apenas _*R$ {preco_desconto}*_ no PIX"
    else:
        linha_preco = f"👉 Apenas _*R$ {preco_desconto}*_ no PIX"
    
    mensagem = f"""*{dados.get('nome', 'Produto')}*
{linha_preco}
{f'Desconto exclusivo: *{desconto}* 💥' if desconto else '💥 *OFERTA ESPECIAL*'}

⚡ Pagamento no PIX você ganha aquele 
descontão

🚗 Consulte o site para verificar compatibilidade 

Clique no link abaixo para comprar 👇
{dados.get('url', '')}"""

    return mensagem


def main():
    """Função principal"""
    print("=" * 60)
    print("🛒 SCRAPER GOPARTS - GERADOR DE MENSAGENS WHATSAPP")
    print("=" * 60)
    print()
    
    # Obter códigos dos produtos
    codigos = []
    
    if len(sys.argv) > 1:
        # Se passados argumentos, usar todos eles
        codigos = sys.argv[1:]
    else:
        # Modo interativo
        print("💡 Dica: Digite um código por linha. Deixe em branco e pressione Enter para terminar.")
        print("💡 Ou cole múltiplos códigos separados por espaços/linhas.\n")
        
        entrada = input("Digite o(s) código(s) do(s) produto(s): ").strip()
        
        if not entrada:
            print("❌ Nenhum código fornecido!")
            sys.exit(1)
        
        # Separar por espaços, vírgulas ou quebras de linha
        import re
        codigos = re.split(r'[,\s]+', entrada)
        codigos = [c.strip() for c in codigos if c.strip()]
    
    if not codigos:
        print("❌ Nenhum código válido fornecido!")
        sys.exit(1)
    
    print(f"\n🔢 Total de códigos para buscar: {len(codigos)}\n")
    
    # Buscar todos os produtos
    todas_mensagens = []
    sucessos = 0
    falhas = 0
    
    for i, codigo in enumerate(codigos, 1):
        print(f"\n{'=' * 60}")
        print(f"📦 Produto {i}/{len(codigos)}")
        print(f"{'=' * 60}\n")
        
        dados = buscar_produto(codigo)
        
        if dados:
            mensagem = gerar_mensagem_whatsapp(dados)
            todas_mensagens.append(mensagem)
            sucessos += 1
        else:
            print(f"❌ Produto {codigo} não pôde ser processado (indisponível ou sem preço)\n")
            falhas += 1
        
        # Pequena pausa entre requisições para não sobrecarregar o servidor
        if i < len(codigos):
            print("\n⏳ Aguardando 2 segundos antes da próxima busca...")
            time.sleep(2)
    
    # Exibir todas as mensagens
    if todas_mensagens:
        print("\n" + "=" * 60)
        print("📱 MENSAGENS PRONTAS PARA WHATSAPP")
        print("=" * 60)
        print()
        
        for i, mensagem in enumerate(todas_mensagens, 1):
            print(f"\n{'─' * 60}")
            print(f"PRODUTO {i}/{len(todas_mensagens)}")
            print(f"{'─' * 60}\n")
            print(mensagem)
        
        print("\n" + "=" * 60)
        print(f"✅ {sucessos} mensagem(ns) gerada(s) com sucesso!")
        if falhas > 0:
            print(f"⚠️ {falhas} produto(s) não encontrado(s)")
        print("💡 Copie e cole no WhatsApp da comunidade")
        print("=" * 60)
    else:
        print("\n❌ Nenhum produto encontrado.")
        sys.exit(1)


if __name__ == "__main__":
    main()
