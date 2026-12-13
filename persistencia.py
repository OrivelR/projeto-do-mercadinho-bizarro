from datetime import date

# o estoque fica salvo nesse arquivo de texto, um produto por linha
ARQUIVO_ESTOQUE = 'estoque.txt'


def carregar_produtos():
    produtos = []
    try:
        with open(ARQUIVO_ESTOQUE, 'r', encoding='utf-8') as arquivo_estoque:
            for linha in arquivo_estoque:
                linha = linha.strip()
                # pula linha vazia (a última linha do arquivo costuma vir em branco)
                if linha == '':
                    continue
                # cada linha vem no formato: nome;quantidade;preco;validade
                nome, quantidade, preco, validade = linha.split(';')
                produtos.append({
                    'Nome': nome,
                    'Quantidade': int(quantidade),
                    'Preço': float(preco),
                    'Validade': date.fromisoformat(validade),
                })
    except FileNotFoundError:
        # na primeira vez que roda o arquivo ainda não existe,
        # então o estoque começa vazio mesmo
        pass
    return produtos


def salvar_produtos(produtos):
    with open(ARQUIVO_ESTOQUE, 'w', encoding='utf-8') as arquivo_estoque:
        for produto in produtos:
            # a validade vai como AAAA-MM-DD (isoformat) pra dar pra ler
            # de volta com date.fromisoformat sem confundir com o dd/mm/aaaa da tela
            arquivo_estoque.write(
                f'{produto["Nome"]};{produto["Quantidade"]};{produto["Preço"]};{produto["Validade"].isoformat()}\n'
            )
