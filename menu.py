import os
import time

from persistencia import carregar_produtos, salvar_produtos
from produtos import *

os.system('') #ativa cores no terminal do windows peba

NEGRITO = '\033[1m'
INVERTIDO = '\033[7m'
VERMELHO = '\033[31m'
VERDE = '\033[32m'
RESET = '\033[0m'
PRA_CIMA = r'''
                                .-=++*#+.
                           .-++**#**++==*#*
                         :*#%@%#=-----::=#*
                       :*%#+=#%*=--=-:::-+:
                    .=##*+==MERCADINHO==+*.
                 .=*%#*+---==BIZARRO==++*:
               =#%%%#--=+++=+===+++=-:.:
             -*###%*==+++***+++++=-:
             -::.=*********###*=.
          .-=-:...==++*####*:
        .=+=:...-=-.+###*-.
      :+*+-====+-. =-:
    .-**=-**+-:
    --:.:=-.

            P R A   C I M A
'''

OPCOES = {
    1: '[ 1 ] Lista de produtos',
    2: '[ 2 ] Adicionar produto(s)',
    3: '[ 3 ] Editar produto(s)',
    4: '[ 4 ] Remover produto(s)',
    5: '[ 5 ] Produto(s) a vencer no mês',
    0: '[ 0 ] Sair do sistema',
}

ORDEM = [1, 2, 3, 4, 5, 0]


def piscadela(opcao):
    linhas_acima = len(ORDEM) + 2 - ORDEM.index(opcao) #o 2 é das linhas de ====
    texto = OPCOES[opcao]

    def localizar_opcao(linha):
        print(f'\033[{linhas_acima}A\r\033[2K{linha}\033[{linhas_acima}B\r', end='', flush=True)

    for _ in range(3):
        localizar_opcao(f'{INVERTIDO}{texto}{RESET}')
        time.sleep(0.15)
        localizar_opcao(texto)
        time.sleep(0.15)
    localizar_opcao(f'{VERDE}{texto}{RESET}')

def piscadela_erro(texto):
    for _ in range(3):
        print(f'\r{INVERTIDO}{texto}{RESET}', end='', flush=True)
        time.sleep(0.15)
        print(f'\r{texto}', end='', flush=True)
        time.sleep(0.15)
    print(f'\r{VERMELHO}{texto}{RESET}')

produtos = carregar_produtos()
opcao = -1

while opcao != 0:
    print(f'--Estoque do {NEGRITO}Mercadinho Bizarro{RESET}--')
    print('=' * 33)
    for numero in ORDEM:
        print(OPCOES[numero])
    print('=' * 33)

    try:
        opcao = int(input('Digite sua opção: '))
    except ValueError:
        print()
        piscadela_erro('Opção inválida! Digite apenas os números inteiros listados.')
        print()
        continue

    if opcao in OPCOES:
        piscadela(opcao)

    if opcao == 1:
        listar_produtos(produtos)
    elif opcao == 2:
        adicionar_produto(produtos)
        salvar_produtos(produtos)
    elif opcao == 3:
        editar_produtos(produtos)
        salvar_produtos(produtos)
    #elif opcao == 4:
        #remover_produto(produtos)
        #salvar_produtos(produtos)
    elif opcao == 5:
        produtos_a_vencer(produtos)
    elif opcao == 0:
        salvar_produtos(produtos)
        print(PRA_CIMA)
        print('Saindo do sistema...')
    else:
        piscadela_erro('Opção inválida! Digite apenas os números inteiros listados.')
    print()
