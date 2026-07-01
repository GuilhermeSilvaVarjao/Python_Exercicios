""" Um sistema de cadastro precisa separar os usuários por faixa etária para gerar relatórios. 

Desenvolva um programa que leia a idade de uma pessoa e informe se ela é criança, adolescente, adulta ou idosa.  """

idade = int(input("Digite sua idade:"))

if idade <= 12:
    print("Criança")
elif idade >=13 and idade <=17:
    print("Adolescente")
elif idade >=18 and idade <= 60:
    print("Adulta")
else:
    print("Idosa")