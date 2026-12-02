# Questão 01 git hub 
# numeros = []

# quantidade = int(input("Quantos números deseja digitar? "))

# for i in range(quantidade):
#     numero = int(input("Digite um número inteiro: "))
#     numeros.append(numero)

# pares = 0
# impares = 0

# for numero in numeros:
#     if numero % 2 == 0:
#         pares += 1
#     else:
#         impares += 1

# print("Lista de números:{}".format(numeros))
# print("Quantidade de pares:{}".format(pares))
# print("Quantidade de ímpares:{}".format(impares))

#Questão 02 git hub 

# lista1 = [1, 2, 3, 4]
# lista2 = [5, 6, 7, 8]

# lista_atualizada = lista1 + lista2

# print("Lista 1:{}".format(lista1))
# print("Lista 2:{}".format(lista2))
# print("Lista atualizada:{}".format(lista_atualizada))

# Questão 03 git hub 

# palavras = []

# quantidade = int(input("Quantas palavras deseja digitar? "))

# for i in range(quantidade):
#     palavra = input("Digite uma palavra: ")
#     palavras.append(palavra)

# maior = palavras[0]

# for palavra in palavras:
#     if len(palavra) > len(maior):
#         maior = palavra

# print("\nLista:", palavras)
# print("Maior palavra:", maior)
# print("Quantidade de caracteres:", len(maior))

#Questão 04 git hub

# L = [2, 4, 8, 16, 32]

# menor = min(L)
# maior = max(L)

# media_geometrica = (menor * maior) ** 0.5

# print(menor)
# print(maior)
# print("A média geométrica é:{}".format(media_geometrica))

#Questão 05 git hub 

# import random

# nomes = []
# nomes.append(input("Digite o nome da primeira pessoa: "))
# nomes.append(input("Digite o nome da segunda pessoa: "))
# nomes.append(input("Digite o nome da terceira pessoa: "))

# sorteado = random.choice(nomes)

# print("O ganhador da rifa foi:{}".format(sorteado))

#Questão 06 git hub

agenda = {}

quantidade = int(input("Quantas pessoas deseja cadastrar? "))

for i in range(quantidade):
    cpf = input("Digite o CPF: ")
    nome = input("Digite o nome: ")
    idade = input("Digite a idade: ")
    telefone = input("Digite o telefone: ")

    agenda[cpf] = [nome, idade, telefone]

print("\nAGENDA COMPLETA:")

for cpf in agenda:
    print(cpf, ":", agenda[cpf][0], "-", agenda[cpf][1], "-", agenda[cpf][2])