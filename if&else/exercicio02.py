""" Durante uma atividade escolar, os alunos precisam identificar se determinados números são pares ou ímpares. 

Desenvolva um programa que leia um número inteiro e informe sua classificação. """

numero = int(input("Digite um número:"))

if numero % 2 == 0:
    print("Número par")
else:
    print("Número ímpar")