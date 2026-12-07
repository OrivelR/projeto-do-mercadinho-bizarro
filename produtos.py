def listarProdutos(produtos):
    if len(produtos) == 0:
        print("Nenhum produto no estoque!")
    else:
        print("Produtos no estoque:")
        ordenados = sorted(produtos, key=lambda p: p['Nome'].lower()) #esse lambda dentro do sorted serve pra pegar so a parte do nome na lista(seria a msm coisa de fazer uma funcao pra isso)
        for produto in range(len(ordenados)):
            item = ordenados[produto]
            print(f'Nome: {item['Nome']} | Quantidade: {item['Quantidade']} | Preço: {item['Preço']}')


def adicionarProduto(produtos): #funcao meio obvia essa ne
    novoProduto = input('Digite o nome do produto: ')
    quantidade = input('Digite a quantidade: ')
    preço = input('Digite o preço: ')
    produtos.append({'Nome': novoProduto, 'Quantidade': quantidade, 'Preço': preço})
    print(f'Produto cadastrado!')

    '''
    ainda n faço ideia de como colocar a parte da validade kkkkkkkkkkkkkkkkkkkkk
    -cua
    '''
