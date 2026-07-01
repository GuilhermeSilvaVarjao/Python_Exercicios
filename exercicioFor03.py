mes = 4
dia = 5

match dia:
    case 1 | 2 | 3 | 4 | 5 if mes == 4:
        print("Dia do mês é abril")
    case 1 | 2 | 3 | 4 | 5 if mes == 5:
        print("Dia do mês é maio")
    case _:
        print("Não ha dia do mês correspondente")