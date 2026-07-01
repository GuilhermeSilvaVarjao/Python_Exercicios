""" Um cinema utiliza classificação indicativa para controlar o acesso dos espectadores. 

Desenvolva um programa que leia a idade de uma pessoa e informe quais categorias de filmes ela pode assistir.  """

idade = int(input("Digite sua idade:"))


if idade >= 4 and idade <=9:
    print("Categoria indicada: Livre")
elif idade <=11:
    print("Categoria indicada:  10 anos")
elif idade ==12 and idade ==13:
    print("Categoria indicada: 12 Anos")
elif idade >=14 and idade <=15:
    print("Categoria indicada: 14 anos")
elif idade ==16 and idade <=17:
    print("Categoria indicada: 16 anos")
else:
    print("Categoria indicada: 18 anos +")