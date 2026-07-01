def fahrenheit_for_celsius (fahrenheit):
    return  (fahrenheit - 32) * 5 / 9

print("A temperatura em graus celsius é:" , fahrenheit_for_celsius(int(input("Digite um número em fahrenheit:",))))
print("A temperatura em graus celsius é:",fahrenheit_for_celsius(50))