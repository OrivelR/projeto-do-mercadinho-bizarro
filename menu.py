from persistencia import carregar_produtos, salvar_produtos
from produtos import *
from visual import NEGRITO, RESET, PRA_CIMA, piscadela_erro, piscadela


OPCOES = {
    1: '[ 1 ] Listar produtos',
    2: '[ 2 ] Cadastrar produto',
    3: '[ 3 ] Editar produto',
    4: '[ 4 ] Remover produto',
    5: '[ 5 ] Produtos a vencer no mês',
    0: '[ 0 ] Sair',
}

# ordem em que as opções aparecem na tela
# (a função piscadela usa isso pra saber quantas linhas subir)
ORDEM = [1, 2, 3, 4, 5, 0]

produtos = carregar_produtos()
opcao = -1  # -1 só pra entrar no while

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
        piscadela_erro('Digite só o número da opção (ex: 1).')
        print()
        continue

    if opcao in OPCOES:
        piscadela(OPCOES, ORDEM, opcao)

    if opcao == 1:
        listar_produtos(produtos)
    elif opcao == 2:
        adicionar_produto(produtos)
        salvar_produtos(produtos)
    elif opcao == 3:
        editar_produtos(produtos)
        salvar_produtos(produtos)
    elif opcao == 4:
        remover_produto(produtos)
        salvar_produtos(produtos)
    elif opcao == 5:
        produtos_a_vencer_no_mes(produtos)
    elif opcao == 0:
        salvar_produtos(produtos)
        print(PRA_CIMA)
        cabecalho('Saindo do sistema...', NEGRITO)
    else:
        piscadela_erro('Essa opção não existe. Escolha uma do menu.')
    print()
