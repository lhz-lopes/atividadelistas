agenda = {}

quantidade = int(input("Quantas pessoas deseja cadastrar? "))

for i in range(quantidade):
    cpf = input("Digite o CPF: ")
    nome = input("Digite o nome: ")
    idade = input("Digite a idade: ")
    telefone = input("Digite o telefone: ")

    agenda[cpf] = [nome, idade, telefone]

print("\nAGENDA COMPLETA")

for cpf in agenda:
    print(cpf, ":", agenda[cpf][0], "-", agenda[cpf][1], "-", agenda[cpf][2])