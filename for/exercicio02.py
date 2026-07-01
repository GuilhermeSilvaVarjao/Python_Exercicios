""" Um estudante deseja consultar rapidamente a tabuada de qualquer número. 

Desenvolva um programa que leia um número e exiba sua tabuada utilizando for.  """

tabuada = int(input("Digite o número que deseja saber a tabuada"))

contadora = 0

for contadora in range(0 , 11):
    resultado = contadora * tabuada
    print(tabuada, "X", contadora, "=" , resultado)
    contadora += 1
    
    
