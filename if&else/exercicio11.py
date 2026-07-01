""" Uma competição registrou a pontuação de três participantes. 

Desenvolva um programa que leia três números e informe qual deles é o maior.  """

participante1 = int(input("Digite a sua pontuação:"))
participante2 = int(input("Digite a sua pontuação:"))
participante3 = int(input("Digite a sua pontuação:"))

if participante1 > participante2 and participante1 > participante3:
    print("Participante 1 é o maior")
elif participante2 > participante1 and participante2 > participante3:
    print("Participante 2 é maior")
else:
    print("Participante 3 é maior")
    
