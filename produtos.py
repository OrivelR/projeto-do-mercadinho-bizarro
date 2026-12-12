from datetime import datetime, date

def dias_para_vencer(produto):
    return (produto['Validade'] - date.today()).days


def ler_nome(mensagem):
    return input(mensagem).strip()


def ler_inteiro(mensagem):
    while True:
        try:
            valor_digitado = int(input(mensagem))
            if valor_digitado >= 0:
                return valor_digitado
        except ValueError:
            pass
        print('\nInválido! Digite um número inteiro não negativo.')


def ler_preco(mensagem):
    while True:
        try:
            preco_digitado = float(input(mensagem).replace(',', '.'))
            if preco_digitado >= 0:
                return preco_digitado
        except ValueError:
            pass
        print('\nInválido! Digite um preço válido (ex: 4,50).')


def ler_data(mensagem):
    while True:
        try:
            return datetime.strptime(input(mensagem), '%d/%m/%Y').date()
        except ValueError:
            print('\nInválido! Use o formato dd/mm/aaaa.')


def mostrar_produto(produto):
    validade_formatada = produto['Validade'].strftime('%d/%m/%Y')
    print(f'{produto["Nome"]} | Quantidade: {produto["Quantidade"]} | '
          f'Preço: R$ {produto["Preço"]:.2f} | Validade: {validade_formatada}')


def buscar_produto(produtos, nome_buscado):
    nome_buscado = nome_buscado.strip().lower()
    return next((produto for produto in produtos
                 if produto['Nome'].lower() == nome_buscado), None)


def vence_neste_mes(produto):
    hoje = date.today()
    validade = produto['Validade']
    return validade.month == hoje.month and validade.year == hoje.year


def produtos_a_vencer(produtos):
    hoje = date.today()
    do_mes = []
    for p in produtos:
        if p['Validade'].month == hoje.month and p['Validade'].year == hoje.year:
            do_mes.append(p)

    if not do_mes:
        print('\nNenhum produto vence neste mês.')
        return

    print('\nProdutos que vencem neste mês:')
    for produto in sorted(do_mes, key=dias_para_vencer):
        mostrar_produto(produto)


def chave_nome(produto):
    return produto['Nome'].lower()


def listar_produtos(produtos):
    if not produtos:
        print('\nNenhum produto no estoque!')
        return
    print('\nProdutos no estoque:')
    for produto in sorted(produtos, key=chave_nome):
        mostrar_produto(produto)


def adicionar_produto(produtos):
    produtos.append({
        'Nome': ler_nome('\nDigite o nome do produto: '),
        'Quantidade': ler_inteiro('\nDigite a quantidade: '),
        'Preço': ler_preco('\nDigite o preço: '),
        'Validade': ler_data('\nDigite a validade (dd/mm/aaaa): '),
    })
    print('\nProduto cadastrado!')


def editar_produtos(produtos):
    if not produtos:
        print('\nNenhum produto para editar!')
        return

    print('\nEscolha um produto para editar')
    listar_produtos(produtos)
    nome_buscado = input('\nDigite o nome do produto que deseja editar: ')
    produto_encontrado = buscar_produto(produtos, nome_buscado)
    if produto_encontrado is None:
        print(f'\nProduto "{nome_buscado.strip()}" não encontrado.')
        return

    campos_editaveis = {
        1: ('Nome', ler_nome, '\nInsira o novo nome: '),
        2: ('Quantidade', ler_inteiro, '\nInsira a nova quantidade: '),
        3: ('Preço', ler_preco, '\nInsira o novo preço: '),
        4: ('Validade', ler_data, '\nInsira a nova validade (dd/mm/aaaa): '),
    }

    opcao_escolhida = -1
    while opcao_escolhida != 5:
        print('\nO que você deseja editar?')
        print('1) Nome\n2) Quantidade\n3) Preço\n4) Validade\n5) Terminar edição')
        opcao_escolhida = ler_inteiro('\nDigite sua opção: ')
        if opcao_escolhida in campos_editaveis:
            nome_do_campo, funcao_de_leitura, mensagem = campos_editaveis[opcao_escolhida]
            novo_valor = funcao_de_leitura(mensagem)
            if novo_valor != '':
                produto_encontrado[nome_do_campo] = novo_valor
                print(f'{nome_do_campo} alterado!')
        elif opcao_escolhida != 5:
            print('\nOpção inválida.')
    print('\nTerminando edição...')


def remover_produto(produtos):
    nome_buscado = input('\nDigite o nome do produto a remover: ')
    produto_encontrado = buscar_produto(produtos, nome_buscado)
    if produto_encontrado is None:
        print('\nProduto não encontrado.')
        return
    produtos.remove(produto_encontrado)
    print('\nProduto removido!')
