from produtos import *
from persistencia import *

produtos = carregar_produtos()
opcao = -1

while opcao != 6:
    print('\n--Estoque do Atacadão(nome provisorio)--')
    print('1) Lista de produtos')
    print('2) Adicionar produto')
    print('3) Editar produto')
    print('4) Remover produto')
    print('5) Produtos que vencem este mês')
    print('6) Sair do sistema')

    opcao = ler_inteiro('\nEscolha uma opção: ')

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
    elif opcao == 6:
        print('Saindo do sistema...')
        exit()
    else:
        print('Opção inválida! Tente novamente.')
