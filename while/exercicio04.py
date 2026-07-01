""" Um professor de matemática deseja mostrar apenas os números pares até 100. 

Desenvolva um programa utilizando while.  """

for contadora in range(1 , 101):
    if contadora % 2 == 0:
        print(contadora)
    contadora +=1