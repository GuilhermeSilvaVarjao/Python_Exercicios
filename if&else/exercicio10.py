""" Uma avenida possui limite máximo de velocidade de 60 km/h. 

Desenvolva um programa que leia a velocidade de um veículo e informe se o motorista foi multado.  """

velocidadeVeiculo = int(input("Digite a velocidade do veiculo:"))

if velocidadeVeiculo >60:
    print("Você foi mutado")
else:
    print("Você não foi mutado")