""" Um caixa eletrônico disponibiliza diferentes operações bancárias para seus clientes. 

Desenvolva um programa que leia uma opção de menu e informe qual operação será realizada.  """

opcaoDeMenu = int(input("Digite a sua opção 1-saque, 2-Deposito, 3-Pagamentos, 4-Consulta de saldo"))

if opcaoDeMenu == 1:
    print("Você escolheu a opção de saque")
elif opcaoDeMenu == 2:
    print("Você escolheu a opção desposito")
elif opcaoDeMenu == 3:
    print("Você escolheu a opção pagamentos")
elif opcaoDeMenu == 4:
    print("Você escolheu a opção consulta de saldo")
else:
    print("Oção selecionada invalida")