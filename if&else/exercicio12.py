""" Durante uma análise estatística, é necessário identificar o menor valor de uma amostra. 

Desenvolva um programa que leia três números e informe qual deles é o menor.  """


amostra1 = int(input("Digite a sua pontuação:"))
amostra2 = int(input("Digite a sua pontuação:"))
amostra3 = int(input("Digite a sua pontuação:"))

if amostra1 < amostra2 and amostra1 < amostra3:
    print("Amostra 1 é a menor")
elif amostra2 < amostra1 and amostra2 < amostra3:
    print("Amostra 2 é a menor")
else:
    print("Amostra 3 é a menor")
    
