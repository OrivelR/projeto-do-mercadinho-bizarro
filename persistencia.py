from datetime import datetime

arquivo = 'estoque.txt'

def carregar_produtos():
    produtos = []
    try:
        with open(arquivo, 'r', encoding='utf-8') as arquivo_aberto:
            for linha in arquivo_aberto:
                linha = linha.strip()
                if linha == '':
                    continue
                nome, quantidade, preco, validade = linha.split(';')
                produtos.append({
                    'Nome': nome,
                    'Quantidade': int(quantidade),
                    'Preço': float(preco),
                    'Validade': datetime.strptime(validade, '%Y-%m-%d').date(),
                })
    except FileNotFoundError:
        pass
    return produtos


def salvar_produtos(produtos):
    with open(arquivo, 'w', encoding='utf-8') as arquivo_aberto:
        arquivo_aberto.writelines(
        f'{p["Nome"]};{p["Quantidade"]};{p["Preço"]};{p["Validade"].isoformat()}\n'
            for p in produtos
        )
