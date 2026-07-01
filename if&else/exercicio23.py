""" Um jogo de RPG classifica personagens de acordo com sua experiência acumulada. 

Desenvolva um programa que leia a quantidade de experiência de um personagem e informe seu nível.  """

quantidadeExeriencia = int(input("Digite a quantidade de experiência do seu personagem"))

if quantidadeExeriencia <=10:
    print("Nivel iniciante")
elif quantidadeExeriencia >11 and quantidadeExeriencia >= 30:
    print("Nível medio")
elif quantidadeExeriencia > 31 and quantidadeExeriencia <= 50:
    print("Nível alto")
else:
    print("Nível mestre")