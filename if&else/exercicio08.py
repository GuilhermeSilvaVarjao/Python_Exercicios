""" Um sistema de login possui uma senha previamente cadastrada. 

Desenvolva um programa que leia uma senha digitada pelo usuário e informe se o acesso foi autorizado.  """

senha = int(input("Digite a senha:"))

if senha == 1234:
    print("Acesso foi autorizado")
else:
    print("Acesso negado, tente novamente...")