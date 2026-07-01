""" Durante uma atividade escolar, os alunos precisam visualizar apenas os números ímpares até 100. 

Desenvolva um programa utilizando while.  """

for contadora in range(1, 101):
    if contadora % 2 == 1:
        print(contadora)
    contadora += 1