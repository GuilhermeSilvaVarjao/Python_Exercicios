""" Um sistema matemático precisa identificar rapidamente números divisíveis por cinco. 

Desenvolva um programa que leia um número inteiro e informe se ele é múltiplo de 5.  """

numero = int(input("Digite um número:"))

if numero %5 == 0:
    print("É multiplo de 5")
else:
    print("Não é multiplo de 5")