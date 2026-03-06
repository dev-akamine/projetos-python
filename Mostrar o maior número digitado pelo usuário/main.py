numeros = []
quantidade_numeros = int(input("Digite a quantidade de números: "))
for x in range(quantidade_numeros):
    numero = int(input(f"Digite o {x+1} número : "))
    numeros.append(numero)
print(max(numeros))