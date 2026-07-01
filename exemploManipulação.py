'''f = open ("arquivo1.txt", "x")'''

with open ("arquivo1.txt" , "w") as function:
    function.write("Somente a dor coletiva gera união\n")
    function.write("Não se mata mosca na cebaça de uma onça\n")
    function.write("O habito de fumar cachimbo costuma deixar a boa torta\n")
with open("arquivo1.txt") as function:
    print(function.read())