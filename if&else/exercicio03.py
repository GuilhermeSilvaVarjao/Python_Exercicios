""" Uma instituição financeira deseja verificar automaticamente se um cidadão possui idade suficiente para votar. 

Desenvolva um programa que leia a idade de uma pessoa e informe se ela pode votar.  """

idade = int(input("Digite sua idade:"))

if idade < 16:
    print("Não pode votar")
elif idade >= 18:
    print("Pode votar")
else:
    print("Voto opcional")