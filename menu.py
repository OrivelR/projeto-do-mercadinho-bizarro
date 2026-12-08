from produtos import *
from persistencia import *

produtos = carregar_produtos()
opcao = -1

while opcao != 0:
    print('\n--Estoque do Atacadão(nome provisorio)--')
    print('1) Lista de produtos')
    print('2) Adicionar produto')
    print('3) Editar produto')
    #print('4) Remover produto') faltando
    print('5) Produtos a vencer no mês')
    print('0) Sair do sistema')

    try:
        opcao = int(input('Digite sua opção: '))
    except ValueError:
        print('Inválido! Digite apenas números inteiros.')
        continue

    if opcao == 1:
        listar_produtos(produtos)
    elif opcao == 2:
       adicionar_produto(produtos)
       salvar_produtos(produtos)
    elif opcao == 3:
        editar_produtos(produtos)
        salvar_produtos(produtos)
    '''elif opcao == 4:
        remover_produtos(produtos)
        salvar_produtos(produtos)'''
    elif opcao == 5:
        produtos_a_vencer(produtos)
    elif opcao == 0:
        salvar_produtos(produtos)
        print('Saindo do sistema...')
        exit()
    else:
        print('Opção inválida! Tente novamente.')
