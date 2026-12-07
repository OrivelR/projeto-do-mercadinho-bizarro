from produtos import *

produtos = []
opcao = -1

while opcao != 5:
    print('\n--Estoque do Atacadão(nome provisorio)--')
    print('1) Lista de produtos')
    print('2) Adicionar produto')
    print('3) Editar produto')
    print('5) Sair do sistema')

    try:
        opcao = int(input('Digite sua opção: '))
    except ValueError:
        print('Inválido! Digite apenas números inteiros.')
        continue

    if opcao == 1:
        listar_produtos(produtos)
    elif opcao == 2:
       adicionar_produto(produtos)
    elif opcao == 3:
        editar_produtos(produtos)
    elif opcao == 5:
        print('Saindo do sistema...')
        exit()
    else:
        print('Opção inválida! Tente novamente.')
