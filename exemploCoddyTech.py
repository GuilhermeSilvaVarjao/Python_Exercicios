age = int(input("Digite sua idade"))
has_license = input() == "true"
has_insurance = input() == "true"

resultado = age >= 18 and has_license and has_insurance

print(resultado)