dia = int(input("Digite a um dia da semana: "))

match dia:
    case 1 | 2 | 3 | 4 |5:
        print("Eu amo prograr durante a semana")
    case 6 | 7:
        print("Eu amo programar nos finais de semana")
    case _:
        print("Não grita!")