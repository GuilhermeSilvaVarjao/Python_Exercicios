print("Dias da semana")
day = int(input("Digite um número do dia da semana 1,2,3,4,5,6 Ou 7:"))
match day:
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
        print("Não ha dia correspondente")