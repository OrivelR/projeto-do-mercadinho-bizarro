import os
import time

if os.name == 'nt':
    os.system('')  #vi uma fakenews q precisa disso pra ativar as cores no terminal do windows

NEGRITO = '\033[1m'
INVERTIDO = '\033[7m'
VERMELHO = '\033[31m'
VERDE = '\033[32m'
RESET = '\033[0m'
PRA_CIMA = r'''
                            .-=++*#+.
                       .-++**#**++==*#*
                     :*#%@%#=-----::=#*
                   :*%#+=#%*=--=-:::-+:
                .=##*+==MERCADINHO==+*.
             .=*%#*+---==BIZARRO==++*:
           =#%%%#--=+++=+===+++=-:.:
         -*###%*==+++***+++++=-:
         -::.=*********###*=.
      .-=-:...==++*####*:
    .=+=:...-=-.+###*-.
  :+*+-====+-. =-:
.-**=-**+-:
--:.:=-.

        P R A   C I M A
---------------------------------
'''


def piscadela(opcoes, ordem, opcao):
    # faz a opção escolhida piscar 3 vezes antes de ficar verde.
    # esses \033[... são códigos do terminal: sobem o cursor (A), limpam a
    # linha (2K) e descem de novo (B). Foi o jeito que achei de reescrever a
    # mesma linha sem ter que imprimir o menu inteiro outra vez.
    linhas_acima = len(ordem) + 2 - ordem.index(opcao)  # o +2 são as linhas de ====
    texto = opcoes[opcao]

    def localizar_opcao(linha):
        print(f'\033[{linhas_acima}A\r\033[2K{linha}\033[{linhas_acima}B\r', end='', flush=True)

    for _ in range(3):
        localizar_opcao(f'{INVERTIDO}{texto}{RESET}')
        time.sleep(0.15)
        localizar_opcao(texto)
        time.sleep(0.15)
    localizar_opcao(f'{VERDE}{texto}{RESET}')


def piscadela_erro(texto):
    # mesma ideia, mas pra mensagem de erro: pisca e fica vermelha no fim
    for _ in range(3):
        print(f'\r{INVERTIDO}{texto}{RESET}', end='', flush=True)
        time.sleep(0.15)
        print(f'\r{texto}', end='', flush=True)
        time.sleep(0.15)
    print(f'\r{VERMELHO}{texto}{RESET}')
