""" Uma empresa deseja calcular automaticamente a soma dos números de 1 até 100. 

Desenvolva um programa utilizando while.  """

for contadora in range(1, 101):
    resultado = contadora + contadora
    contadora += 1
    
print("A soma de 1 até 100 é:", resultado)
     
      