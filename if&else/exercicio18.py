""" Uma empresa de engenharia está desenvolvendo um software para identificar tipos de triângulos. 

Desenvolva um programa que leia os três lados de um triângulo e informe se ele é equilátero, isósceles ou escaleno.  """

lado1 = int(input("Digite o número do primeiro lado:"))
lado2 = int(input("Digite o número do segundo lado:"))
lado3 = int(input("Digite o número do terceiro lado:"))

if lado1 == lado2 and lado2 == lado3:
    print("Equilátero")
elif lado1 == lado2 and lado2 == lado1 and lado2 != lado3:
    print("Isósceles")
elif lado1 != lado2 and lado2 != lado3 and lado3 != lado1:
    print("Escaleno")