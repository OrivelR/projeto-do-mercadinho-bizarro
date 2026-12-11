from datetime import datetime, date

#se pa agente tem que fazer umas funções a mais pra checar dados invalido e evitar repecões tipo essa de mostrar - bruh games
def mostrar_produto(produto):
    """Imprime uma linha com os dados de um produto."""
    validade = produto['Validade'].strftime('%d/%m/%Y')
    print(f'{produto["Nome"]} | Quantidade: {produto["Quantidade"]} | '
          f'Preço: R$ {produto["Preço"]:.2f} | Validade: {validade}')


def listar_produtos(produtos):
    if len(produtos) == 0:
        print("\nNenhum produto no estoque!")
    else:
        print("\nProdutos no estoque:")
        ordenados = sorted(produtos, key=lambda p: p['Nome'].lower()) #esse lambda dentro do sorted serve pra pegar so a parte do nome na lista(seria a msm coisa de fazer uma funcao pra isso)
        for produto in ordenados:
            mostrar_produto(produto)


def adicionar_produto(produtos): #funcao meio obvia essa ne
    novo_produto = input('\nDigite o nome do produto: ')
    quantidade = input('\nDigite a quantidade: ')
    preço = input('\nDigite o preço: ')
    validade = input('\nDigite a validade (dd/mm/aaaa): ')
    produtos.append({'Nome': novo_produto, 'Quantidade': quantidade, 'Preço': preço, 'Validade': validade,})
    print('\nProduto cadastrado!')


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
            print('4) Validade')
            print('5) Terminar edição')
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
                        produto['Validade'] = input('\nInsira a nova validade (dd/mm/aaaa): ')
                        print('Validade alterada!')
            elif opcao == 5:
                print('\nTerminando edição...')
            else:
                print('\nOpção inválida.')

def produtos_a_vencer_no_mes(produtos):
    hoje = date.today()
    do_mes = []
    for p in produtos:
        if p['Validade'].month == hoje.month and p['Validade'].year == hoje.year:
            do_mes.append(p)

    if len(do_mes) == 0:
        print('\nNenhum produto vence neste mês.')
        return

    print('\nProdutos que vencem neste mês:')
    for produto in sorted(do_mes, key=lambda p: p['Validade']):
        mostrar_produto(produto)
