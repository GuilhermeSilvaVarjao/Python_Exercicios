""" Um aplicativo de turismo deseja informar aos usuários em qual estação do ano determinado mês está localizado. 

Desenvolva um programa que leia um número correspondente ao mês e informe a estação do ano.  """

numero = int(input("Digite um mês:"))

if numero >= 1 and numero <=3:
    print("Verão")
elif numero > 3 and numero <=6:
    print("Outono")
elif numero > 6 and numero <= 9:
    print("Inverno")
elif numero > 9 and numero <= 12:
    print("Primavera")
else:
    print("Nenhuma estação correspondente")