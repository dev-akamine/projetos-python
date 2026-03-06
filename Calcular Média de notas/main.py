notas = []

for x in range(3):
    nota = float(input("Digite a nota: "))
    notas.append(nota)

media = sum(notas) / len(notas)

if media >= 7:
    print("Aprovado!")
elif media >= 5:
    print("Recuperação!")
else:
    print("Reprovado!")    
