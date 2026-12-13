from datetime import date

ARQUIVO_ESTOQUE = 'estoque.txt'


def carregar_produtos():
    produtos = []
    try:
        with open(ARQUIVO_ESTOQUE, 'r', encoding='utf-8') as arquivo_estoque:
            for linha in arquivo_estoque:
                linha = linha.strip()
                if linha == '':
                    continue
                nome, quantidade, preco, validade = linha.split(';')
                produtos.append({
                    'Nome': nome,
                    'Quantidade': int(quantidade),
                    'Preço': float(preco),
                    'Validade': date.fromisoformat(validade),
                })
    except FileNotFoundError:
        pass
    return produtos


def salvar_produtos(produtos):
    with open(ARQUIVO_ESTOQUE, 'w', encoding='utf-8') as arquivo_estoque:
        arquivo_estoque.writelines(
            f'{produto["Nome"]};{produto["Quantidade"]};{produto["Preço"]};'
            f'{produto["Validade"].isoformat()}\n'
            for produto in produtos
        )
