pessoas = []
total_idades = 0
quantidade_maiores = 0

quantidade = int(input("Quantas pessoas serão cadastradas? "))

if quantidade <= 0:
    print("Quantidade inválida!")
    exit()


for i in range(quantidade):
    nome = input("Digite o nome: ")
    idade = int(input("Digite a idade: "))

    pessoas.append({"nome": nome, "idade": idade})
    total_idades += idade

    if idade >= 18:
        quantidade_maiores += 1


media_idade = total_idades / quantidade
pessoa_mais_velha = max(pessoas, key=lambda pessoa: pessoa["idade"])


print(f"Maiores de idade: {quantidade_maiores}")
print(f"Média das idades: {media_idade:.2f}")
print(f"Pessoa mais velha: {pessoa_mais_velha['nome']}")
