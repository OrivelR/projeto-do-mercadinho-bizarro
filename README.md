# Mercadinho Bizarro

Trabalho da disciplina de Algoritmos e Lógica de Programação (tema 12):
um gerenciador de estoque de mercadinho com controle de validade.

## O que ele faz

- Cadastra produtos com nome, quantidade, preço e data de validade
- Lista os produtos em ordem alfabética
- Mostra os produtos que vencem no mês, ordenados pela validade
- Edita e remove produtos
- Salva tudo no `estoque.txt` e carrega de novo quando o programa abre

## Como rodar

Precisa do Python 3 instalado. Na pasta do projeto:

    python3 menu.py

Os produtos ficam salvos no arquivo `estoque.txt`, que é criado sozinho na
primeira vez. Se quiser começar do zero, é só apagar esse arquivo.

## Arquivos

- `menu.py` — o menu principal, que junta tudo
- `produtos.py` — as funções de cadastrar, listar, editar e remover
- `persistencia.py` — lê e grava o estoque no arquivo de texto
- `visual.py` — cores, o desenho do "PRA CIMA" e a animação de piscar

## Integrantes

- Ângelo
- Cuan
- João

![Mercadinho Bizarro](mercadinho_bizarro.jpeg)
