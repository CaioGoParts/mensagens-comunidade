#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
GoParts Scraper - Launcher
Interface amigável para buscar produtos
"""

import os
import sys

# Adicionar o diretório atual ao path se necessário
if getattr(sys, 'frozen', False):
    # Executando como executável
    application_path = os.path.dirname(sys.executable)
else:
    # Executando como script
    application_path = os.path.dirname(os.path.abspath(__file__))

os.chdir(application_path)

# Importar o scraper
from scraper import buscar_produto, gerar_mensagem_whatsapp

def limpar_tela():
    """Limpa a tela do console"""
    os.system('clear' if os.name != 'nt' else 'cls')

def exibir_menu():
    """Exibe o menu principal"""
    limpar_tela()
    print("=" * 70)
    print(" " * 15 + "🛒 SCRAPER GOPARTS - COMUNIDADE SAN")
    print("=" * 70)
    print()
    print("   Gerador de Mensagens para WhatsApp")
    print()
    print("=" * 70)
    print()

def buscar_um_codigo():
    """Busca um código único"""
    exibir_menu()
    print("📦 BUSCAR UM PRODUTO")
    print("-" * 70)
    print()
    
    codigo = input("Digite o código do produto: ").strip()
    
    if not codigo:
        print("\n❌ Código inválido!")
        input("\nPressione ENTER para continuar...")
        return
    
    print(f"\n🔍 Buscando produto: {codigo}")
    print()
    
    dados = buscar_produto(codigo)
    
    if dados:
        mensagem = gerar_mensagem_whatsapp(dados)
        print("\n" + "=" * 70)
        print("📱 MENSAGEM PRONTA PARA WHATSAPP")
        print("=" * 70)
        print()
        print(mensagem)
        print()
        print("=" * 70)
        print("✅ Mensagem gerada com sucesso!")
        print("💡 Copie e cole no WhatsApp da comunidade")
        print("=" * 70)
    else:
        print("\n❌ Não foi possível buscar o produto.")
        print("   (Produto pode estar indisponível ou sem preço)")
    
    print()
    input("\nPressione ENTER para continuar...")

def buscar_de_arquivo():
    """Busca códigos de um arquivo"""
    exibir_menu()
    print("📋 BUSCAR DE ARQUIVO")
    print("-" * 70)
    print()
    
    # Verificar se existe codigos_exemplo.txt
    if os.path.exists('codigos_exemplo.txt'):
        usar_exemplo = input("Usar 'codigos_exemplo.txt'? (S/n): ").strip().lower()
        if usar_exemplo in ['s', 'sim', '']:
            arquivo = 'codigos_exemplo.txt'
        else:
            arquivo = input("Digite o nome do arquivo: ").strip()
    else:
        arquivo = input("Digite o nome do arquivo: ").strip()
    
    if not os.path.exists(arquivo):
        print(f"\n❌ Arquivo '{arquivo}' não encontrado!")
        input("\nPressione ENTER para continuar...")
        return
    
    # Ler códigos do arquivo
    with open(arquivo, 'r') as f:
        codigos = [linha.strip() for linha in f if linha.strip()]
    
    if not codigos:
        print("\n❌ Arquivo vazio ou sem códigos válidos!")
        input("\nPressione ENTER para continuar...")
        return
    
    print(f"\n🔢 Total de códigos encontrados: {len(codigos)}\n")
    
    confirmar = input("Deseja continuar? (S/n): ").strip().lower()
    if confirmar not in ['s', 'sim', '']:
        return
    
    # Buscar todos os produtos
    todas_mensagens = []
    sucessos = 0
    falhas = 0
    
    import time
    
    for i, codigo in enumerate(codigos, 1):
        print(f"\n{'=' * 70}")
        print(f"📦 Produto {i}/{len(codigos)}")
        print(f"{'=' * 70}\n")
        
        dados = buscar_produto(codigo)
        
        if dados:
            mensagem = gerar_mensagem_whatsapp(dados)
            todas_mensagens.append(mensagem)
            sucessos += 1
        else:
            print(f"❌ Produto {codigo} não pôde ser processado\n")
            falhas += 1
        
        if i < len(codigos):
            print("\n⏳ Aguardando 2 segundos...")
            time.sleep(2)
    
    # Exibir resultados
    if todas_mensagens:
        limpar_tela()
        print("\n" + "=" * 70)
        print("📱 MENSAGENS PRONTAS PARA WHATSAPP")
        print("=" * 70)
        print()
        
        for i, mensagem in enumerate(todas_mensagens, 1):
            print(f"\n{'─' * 70}")
            print(f"PRODUTO {i}/{len(todas_mensagens)}")
            print(f"{'─' * 70}\n")
            print(mensagem)
        
        print("\n" + "=" * 70)
        print(f"✅ {sucessos} mensagem(ns) gerada(s) com sucesso!")
        if falhas > 0:
            print(f"⚠️ {falhas} produto(s) não encontrado(s)")
        print("💡 Copie e cole no WhatsApp da comunidade")
        print("=" * 70)
    else:
        print("\n❌ Nenhum produto encontrado.")
    
    print()
    input("\nPressione ENTER para continuar...")

def criar_arquivo_codigos():
    """Cria/edita arquivo de códigos"""
    exibir_menu()
    print("📝 CRIAR/EDITAR ARQUIVO DE CÓDIGOS")
    print("-" * 70)
    print()
    
    nome_arquivo = input("Nome do arquivo (ex: codigos.txt): ").strip()
    
    if not nome_arquivo:
        nome_arquivo = "codigos_exemplo.txt"
    
    print(f"\nDigite os códigos (um por linha).")
    print("Digite 'FIM' em uma linha vazia para terminar.\n")
    
    codigos = []
    while True:
        codigo = input(f"Código {len(codigos) + 1}: ").strip()
        if codigo.upper() == 'FIM' or codigo == '':
            break
        codigos.append(codigo)
    
    if codigos:
        with open(nome_arquivo, 'w') as f:
            f.write('\n'.join(codigos))
        print(f"\n✅ Arquivo '{nome_arquivo}' criado com {len(codigos)} código(s)!")
    else:
        print("\n❌ Nenhum código foi adicionado.")
    
    print()
    input("\nPressione ENTER para continuar...")

def main():
    """Função principal"""
    while True:
        exibir_menu()
        
        print("Escolha uma opção:")
        print()
        print("  1 - Buscar um produto (código único)")
        print("  2 - Buscar de arquivo (múltiplos códigos)")
        print("  3 - Criar/editar arquivo de códigos")
        print("  0 - Sair")
        print()
        print("-" * 70)
        
        opcao = input("\nOpção: ").strip()
        
        if opcao == '1':
            buscar_um_codigo()
        elif opcao == '2':
            buscar_de_arquivo()
        elif opcao == '3':
            criar_arquivo_codigos()
        elif opcao == '0':
            limpar_tela()
            print("\n👋 Até logo!\n")
            break
        else:
            print("\n❌ Opção inválida!")
            input("\nPressione ENTER para continuar...")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Até logo!\n")
        sys.exit(0)
    except Exception as e:
        print(f"\n\n❌ Erro inesperado: {e}")
        import traceback
        traceback.print_exc()
        input("\nPressione ENTER para sair...")
        sys.exit(1)
