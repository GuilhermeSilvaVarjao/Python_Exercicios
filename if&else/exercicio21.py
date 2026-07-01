""" Um relógio digital precisa informar automaticamente o período do dia para facilitar a visualização dos usuários. 

Desenvolva um programa que leia uma hora e informe se ela pertence ao período da manhã, tarde ou noite.  """

hora = int(input("Digite um número em hora:"))

if hora >= 0 and hora <= 11:
    print("Manhã")
elif hora >= 12 and hora <=17:
    print("Tarde")
elif hora >=18 and hora <=23:
    print("Noite")
else:
    print("Nenhuma hora correpondente")