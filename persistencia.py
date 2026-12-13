from datetime import date

ARQUIVO_ESTOQUE = 'estoque.txt'


def carregar_produtos():
    produtos = []
    try:
        with open(ARQUIVO_ESTOQUE, 'r', encoding='utf-8') as arquivo_estoque:
            for linha in arquivo_estoque:
                linha = linha.strip()
                # pula linha vazia
                if linha == '':
                    continue
                try:
                    # cada linha vem no formato: nome;quantidade;preco;validade
                    nome, quantidade, preco, validade = linha.split(';')
                    produtos.append({
                        'Nome': nome,
                        'Quantidade': int(quantidade),
                        'Preço': float(preco),
                        'Validade': date.fromisoformat(validade),
                    })
                except ValueError:
                    # linha corrompida é ignorada e continua
                    continue
    except FileNotFoundError:
        # na primeira vez que roda o arquivo ainda nao existe, so é criado dps que adiciona um produto e é salvo
        pass
    return produtos


def salvar_produtos(produtos):
    with open(ARQUIVO_ESTOQUE, 'w', encoding='utf-8') as arquivo_estoque:
        for produto in produtos: #noqa
            # a validade vai como aaaa-mm-dd para dar para ler e volta com date.fromisoformat
            arquivo_estoque.write(
                f'{produto["Nome"]};{produto["Quantidade"]};{produto["Preço"]};{produto["Validade"].isoformat()}\n'
            )
