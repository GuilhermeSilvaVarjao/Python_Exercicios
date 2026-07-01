""" Um formulário eletrônico exige que o usuário informe corretamente seu sexo utilizando as letras M ou F. 

Desenvolva um programa que leia uma letra e valide a entrada.  """

masculino = "M"
feminino = "F"

sexo = (input("Digite seu sexo (M ou F):"))

if sexo == "M":
    print("Masculino")
elif sexo == "F":
    print("Feminino")
else:
    print("Nenhum sexo encontrado")