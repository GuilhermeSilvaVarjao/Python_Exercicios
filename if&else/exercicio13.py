""" Uma loja online oferece frete grátis para compras acima de R$ 200,00. O sistema precisa verificar automaticamente se o cliente tem direito ao benefício. 

Desenvolva um programa que leia o valor total da compra e informe se o cliente receberá frete grátis. """

valorCompra = int(input("Digite o valor total da compra:"))

if valorCompra > 200:
    print("Receberá frete gratis")
else:
    print("Não receberá frete gratis")