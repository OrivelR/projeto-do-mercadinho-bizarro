from datetime import date, datetime

from visual import NEGRITO, RESET, VERDE, VERMELHO, piscadela, piscadela_erro


# essas funções de leitura ficam repetindo até digitar algo válido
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
        print(f'\nInválido! Digite um número {NEGRITO}inteiro não negativo{RESET}.')


def ler_preco(mensagem):
    while True:
        try:
            # troca vírgula por ponto pra aceitar
            preco_digitado = float(input(mensagem).replace(',', '.'))
            if preco_digitado >= 0:
                return preco_digitado
        except ValueError:
            pass
        print(f'\nInválido! Digite um {NEGRITO}preço válido{RESET} (ex: {NEGRITO}4,50{RESET}).')


def ler_data(mensagem):
    while True:
        try:
            return datetime.strptime(input(mensagem), '%d/%m/%Y').date()
        except ValueError:
            print(f'\nInválido! Use o formato {NEGRITO}dd/mm/aaaa{RESET}.')


def cabecalho(texto, cor=''):
    # 33 é a largura do menu pra tudo ficar alinhadinho
    print()
    print(f'{NEGRITO}{cor}{texto.center(33)}{RESET}')
    print('-' * 33)


def mostrar_produto(produto, cor=''):
    validade_formatada = produto['Validade'].strftime('%d/%m/%Y')
    print(f'{cor}{produto["Nome"]} | Quantidade: {produto["Quantidade"]} | Preço: R$ {produto["Preço"]:.2f} | Validade: {validade_formatada}{RESET}')


def buscar_produto(produtos, nome_buscado):
    nome_buscado = nome_buscado.strip().lower()
    for produto in produtos:
        if produto['Nome'].lower() == nome_buscado:
            return produto
    return None


def vence_neste_mes(produto):
    hoje = date.today()
    validade = produto['Validade']
    return validade.month == hoje.month and validade.year == hoje.year


def produtos_a_vencer_no_mes(produtos):
    do_mes = [produto for produto in produtos if vence_neste_mes(produto)]

    if not do_mes:
        cabecalho('Nenhum produto vence neste mês.')
        return

    # a data como chave pra ordenar por validade
    cabecalho('Produtos que vencem neste mês:')
    for produto in sorted(do_mes, key=lambda p: p['Validade']):
        mostrar_produto(produto)


def listar_produtos(produtos):
    if not produtos:
        cabecalho('Nenhum produto no estoque!')
        return
    cabecalho('Produtos no estoque:')
    # ordena pelo nome
    for produto in sorted(produtos, key=lambda p: p['Nome'].lower()):
        mostrar_produto(produto)


def escolher_produto(produtos, acao):
    # mostra a lista e fica perguntando o nome até achar ou 0 pra voltar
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
    nome = ler_nome('\nDigite o nome do produto: ')
    while nome == '' or ';' in nome:
        print(f'\n{NEGRITO}Nome inválido!{RESET} Não pode ficar vazio e nem ter "{NEGRITO};{RESET}".')
        nome = ler_nome('\nDigite o nome do produto: ')

    novo_produto = {
        'Nome': nome,
        'Quantidade': ler_inteiro('\nDigite a quantidade: '),
        'Preço': ler_preco('\nDigite o preço: '),
        'Validade': ler_data('\nDigite a validade (dd/mm/aaaa): '),
    }
    # cada produto é um dicionário e o estoque é a lista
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

    opcao_escolhida = -1
    while opcao_escolhida != 0:
        titulo = f'--Editando {produto_encontrado["Nome"]}--'
        print(f'\n{NEGRITO}{titulo.center(33)}{RESET}')
        print('=' * 33)
        for numero in ORDEM_EDICAO:
            print(OPCOES_EDICAO[numero])
        print('=' * 33)

        try:
            opcao_escolhida = int(input('Digite sua opção: '))
        except ValueError:
            print()
            piscadela_erro('Precisa ser um número inteiro.')
            continue

        if opcao_escolhida in OPCOES_EDICAO:
            piscadela(OPCOES_EDICAO, ORDEM_EDICAO, opcao_escolhida)

        # cada opção pede o valor de um campo e atualiza o produto
        if opcao_escolhida == 1:
            novo_nome = ler_nome('\nInsira o novo nome: ')
            while ';' in novo_nome:
                piscadela_erro('\nO nome não pode conter ";".')
                novo_nome = ler_nome('\nInsira o novo nome: ')
            # se só apertar enter, mantém o nome que já tava
            if novo_nome != '':
                produto_encontrado['Nome'] = novo_nome
                print('\nNome alterado!')
                mostrar_produto(produto_encontrado, VERDE)
        elif opcao_escolhida == 2:
            produto_encontrado['Quantidade'] = ler_inteiro('\nInsira a nova quantidade: ')
            print('\nQuantidade alterada!')
            mostrar_produto(produto_encontrado, VERDE)
        elif opcao_escolhida == 3:
            produto_encontrado['Preço'] = ler_preco('\nInsira o novo preço: ')
            print('\nPreço alterado!')
            mostrar_produto(produto_encontrado, VERDE)
        elif opcao_escolhida == 4:
            produto_encontrado['Validade'] = ler_data('\nInsira a nova validade (dd/mm/aaaa): ')
            print('\nValidade alterada!')
            mostrar_produto(produto_encontrado, VERDE)
        elif opcao_escolhida != 0:
            print()
            piscadela_erro('Essa opção não existe.')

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
