def listar_produtos(produtos):
    if len(produtos) == 0:
        print("\nNenhum produto no estoque!")
    else:
        print("\nProdutos no estoque:")
        ordenados = sorted(produtos, key=lambda p: p['Nome'].lower()) #esse lambda dentro do sorted serve pra pegar so a parte do nome na lista(seria a msm coisa de fazer uma funcao pra isso)
        for produto in range(len(ordenados)):
            item = ordenados[produto]
            print(f'{item['Nome']} | Q.: {item['Quantidade']} | Preço: {item['Preço']}')


def adicionar_produto(produtos): #funcao meio obvia essa ne
    novoProduto = input('\nDigite o nome do produto: ')
    quantidade = input('\nDigite a quantidade: ')
    preço = input('\nDigite o preço: ')
    produtos.append({'Nome': novoProduto, 'Quantidade': quantidade, 'Preço': preço})
    print(f'\nProduto cadastrado!')


def editar_produtos(produtos):
    if len(produtos) == 0:
        print("\nNenhum produto para editar!")
    else:
        print("\nEscolha um produto para editar")
        print(listar_produtos(produtos))
        busca = input('\nDigite o nome do produto que deseja editar: ').strip()
        produto_encontrado = None
        for produto in produtos:
            if produto['Nome'].lower() == busca.lower():
                produto_encontrado = produto
                break
        if produto_encontrado is None:
            print(f'\nProduto {busca} não encontrado.')
            return
        opcao = -1
        while opcao != 4:
            print('\nO que você deseja editar?')
            print('1) Nome')
            print('2) Quantidade')
            print('3) Preço')
            print('4) Terminar edição')
            try:
                opcao = int(input('\nDigite sua opção: '))
            except ValueError:
                print('\nInválido! Digite apenas números inteiros.')
                continue
            if opcao == 1:
                novo_nome = input('\nInsira o novo nome: ').strip()
                if novo_nome != '':
                    produto_encontrado['Nome'] = novo_nome
            elif opcao == 2:
                nova_quantidade = input('\nInsira a nova quantidade: ').strip()
                if nova_quantidade != '':
                    produto_encontrado['Quantidade'] = nova_quantidade
            elif opcao == 3:
                novo_preço = input('\nInsira o novo preço: ').strip()
                if novo_preço != '':
                    produto_encontrado['Preço'] = novo_preço
            elif opcao == 4:
                print('\nTerminando edição...')
                break
            else:
                print('\nNumero invalido.')
