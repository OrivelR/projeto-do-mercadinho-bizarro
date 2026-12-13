from datetime import datetime, date

from visual import NEGRITO, RESET, VERDE, VERMELHO, piscadela_erro, piscadela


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


def cabecalho(texto, cor=''):
    print()
    print(f'{NEGRITO}{cor}{texto.center(33)}{RESET}')
    print('-' * 33)


def mostrar_produto(produto, cor=''):
    validade_formatada = produto['Validade'].strftime('%d/%m/%Y')
    print(f'{cor}{produto["Nome"]} | Quantidade: {produto["Quantidade"]} | '
          f'Preço: R$ {produto["Preço"]:.2f} | Validade: {validade_formatada}{RESET}')


def buscar_produto(produtos, nome_buscado):
    nome_buscado = nome_buscado.strip().lower()
    return next((produto for produto in produtos
                 if produto['Nome'].lower() == nome_buscado), None)


def vence_neste_mes(produto):
    hoje = date.today()
    validade = produto['Validade']
    return validade.month == hoje.month and validade.year == hoje.year


def produtos_a_vencer_no_mes(produtos):
    do_mes = [produto for produto in produtos if vence_neste_mes(produto)]

    if not do_mes:
        cabecalho('Nenhum produto vence neste mês.')
        return

    cabecalho('Produtos que vencem neste mês:')
    for produto in sorted(do_mes, key=dias_para_vencer):
        mostrar_produto(produto)


def chave_nome(produto):
    return produto['Nome'].lower()


def listar_produtos(produtos):
    if not produtos:
        cabecalho('Nenhum produto no estoque!')
        return
    cabecalho('Produtos no estoque:')
    for produto in sorted(produtos, key=chave_nome):
        mostrar_produto(produto)


def escolher_produto(produtos, acao):
    while True:
        listar_produtos(produtos)
        nome_buscado = input(f'\nDigite o {NEGRITO}nome do produto{RESET} que deseja {acao} ou [ 0 ] para voltar: ')
        if nome_buscado.strip() == '0':
            return None
        produto_encontrado = buscar_produto(produtos, nome_buscado)
        if produto_encontrado is not None:
            return produto_encontrado
        print()
        piscadela_erro(f'Produto "{nome_buscado.strip()}" não encontrado.')


def adicionar_produto(produtos):
    novo_produto = {
        'Nome': ler_nome('\nDigite o nome do produto: '),
        'Quantidade': ler_inteiro('\nDigite a quantidade: '),
        'Preço': ler_preco('\nDigite o preço: '),
        'Validade': ler_data('\nDigite a validade (dd/mm/aaaa): '),
    }
    produtos.append(novo_produto)
    cabecalho('Produto cadastrado!')
    mostrar_produto(novo_produto, VERDE)


OPCOES_EDICAO = {
    1: '[ 1 ] Nome',
    2: '[ 2 ] Quantidade',
    3: '[ 3 ] Preço',
    4: '[ 4 ] Validade',
    0: '[ 0 ] Terminar edição',
}

ORDEM_EDICAO = [1, 2, 3, 4, 0]


def editar_produtos(produtos):
    if not produtos:
        cabecalho('Nenhum produto para editar!')
        return

    produto_encontrado = escolher_produto(produtos, 'editar')
    if produto_encontrado is None:
        return

    campos_editaveis = {
        1: ('Nome', ler_nome, '\nInsira o novo nome: '),
        2: ('Quantidade', ler_inteiro, '\nInsira a nova quantidade: '),
        3: ('Preço', ler_preco, '\nInsira o novo preço: '),
        4: ('Validade', ler_data, '\nInsira a nova validade (dd/mm/aaaa): '),
    }

    opcao_escolhida = -1
    while opcao_escolhida != 0:
        print(f'\n{NEGRITO}{f"--Editando {produto_encontrado["Nome"]}--".center(33)}{RESET}')
        print('=' * 33)
        for numero in ORDEM_EDICAO:
            print(OPCOES_EDICAO[numero])
        print('=' * 33)

        try:
            opcao_escolhida = int(input('Digite sua opção: '))
        except ValueError:
            print()
            piscadela_erro('Opção inválida! Digite apenas os números inteiros listados.')
            continue

        if opcao_escolhida in OPCOES_EDICAO:
            piscadela(OPCOES_EDICAO, ORDEM_EDICAO, opcao_escolhida)

        if opcao_escolhida in campos_editaveis:
            nome_do_campo, funcao_de_leitura, mensagem = campos_editaveis[opcao_escolhida]
            novo_valor = funcao_de_leitura(mensagem)
            if novo_valor != '':
                produto_encontrado[nome_do_campo] = novo_valor
                print(f'\n{nome_do_campo} alterado!')
                mostrar_produto(produto_encontrado, VERDE)
        elif opcao_escolhida != 0:
            print()
            piscadela_erro('Opção inválida! Digite apenas os números inteiros listados.')

    print('\nTerminando edição...')


def remover_produto(produtos):
    if not produtos:
        cabecalho('Nenhum produto para remover!')
        return

    produto_encontrado = escolher_produto(produtos, 'remover')
    if produto_encontrado is None:
        return
    produtos.remove(produto_encontrado)
    cabecalho('Produto removido!')
    mostrar_produto(produto_encontrado, VERMELHO)
