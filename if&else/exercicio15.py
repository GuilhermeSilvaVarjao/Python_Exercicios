""" Uma escola utiliza conceitos para classificar o desempenho dos alunos. Dependendo da nota final, o estudante recebe uma letra correspondente ao seu rendimento. 

Desenvolva um programa que leia uma nota e informe o conceito obtido (A, B, C, D ou F).  """

nota = int(input("Digite sua nota final:"))

if nota >= 8:
    print(" NOTA A")
elif nota >= 6:
    print("NOTA B")
elif nota == 5:
    print("NOTA C")
elif nota >= 3:
    print("NOTA D")
else:
    print("NOTA F")