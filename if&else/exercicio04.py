""" Um professor precisa verificar se um aluno foi aprovado em uma disciplina. 

Desenvolva um programa que leia duas notas, calcule a média e informe se o aluno foi aprovado ou reprovado.  """

nota1 = int(input("Digite a sua primeira nota:"))
nota2 = int(input("Digite a sua segunda nota:"))

media = (nota1 + nota2) /2

if media >= 6:
    print("APROVADO!")
else:
    print("REPROVADO!")