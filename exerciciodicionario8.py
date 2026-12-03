pessoas = {}
menores = {}

quantidade = int(input("Quantas pessoas deseja cadastrar? "))

for i in range(quantidade):
    nome = input("Digite o nome: ")
    idade = int(input("Digite a idade: "))
    cpf = input("Digite o CPF: ")

    pessoas[cpf] = [nome, idade]

for cpf in pessoas:
    if pessoas[cpf][1] < 18:
        menores[cpf] = pessoas[cpf]

for cpf in menores:
    del pessoas[cpf]

print("\nPESSOAS MAIORES DE IDADE")
for cpf in pessoas:
    print(cpf, ":", pessoas[cpf][0], "-", pessoas[cpf][1])

print("\nPESSOAS MENORES DE IDADE")
for cpf in menores:
    print(cpf, ":", menores[cpf][0], "-", menores[cpf][1])