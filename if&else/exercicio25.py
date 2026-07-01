""" Uma festa privada possui restrições de idade e exige apresentação de convite. 

Desenvolva um programa que leia a idade da pessoa e se ela possui convite, informando se a entrada será permitida.  """

idade = int(input("Digite sua idade"))
convite = (input("Você tem convite? S-Sim ou N-Não"))

if idade >18 and convite =="S":
    print("Entrada permitida")
elif idade >18 and convite == "N":
    print("Entrada não permitida")
