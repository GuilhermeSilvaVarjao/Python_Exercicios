""" Uma estação meteorológica registra temperaturas ao longo do dia e precisa classificá-las para facilitar a análise dos dados. 

Desenvolva um programa que leia uma temperatura e informe se ela é considerada fria, agradável ou quente.  """

temperatura = int(input("Digite a temperatura:"))

if temperatura < 15:
    print("Temperatura Fria")
elif temperatura > 16 and temperatura <= 20:
    print("Temperatura Agradavel")
else:
    print("Temperatura quente")