""" Uma agenda eletrônica deseja mostrar automaticamente o dia da semana correspondente a um número informado pelo usuário. 

Desenvolva um programa que leia um número entre 1 e 7 e informe o dia da semana correspondente.  """

numero = int(input("Digite um número para descobrir o dia da semana:"))

match numero:
    case 1:
        print("Domingo")
    case 2:
        print("Segunda")
    case 3:
        print("Terça")
    case 4:
        print("Quarta")
    case 5:
        print("Quinta")
    case 6:
        print("Sexta")
    case 7:
        print("Sábado")
    case _:
        print("Nenhum dia da semana correspondente")