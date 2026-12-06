from functions import *

produtos = []
opcao = -1

while opcao != 5:
    print('\n--Estoque do Atacadão(nome provisorio)--')
    print('1) Lista de produtos')
    print('2) Adicionar produto')
    print('5) Sair do sistema')

    try:
        opcao = int(input('Digite sua opção: '))
    except ValueError:
        print('Inválido! Digite apenas números inteiros.')
        continue

    if opcao == 1:
        listarProdutos(produtos)
    elif opcao == 2:
        adicionarProduto(produtos)
    elif opcao == 5:
        print('Saindo do sistema...')
        exit()
    else:
        print('Opção inválida! Tente novamente.')
