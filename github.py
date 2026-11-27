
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

# lista1 = [1, 2, 3, 4]
# lista2 = [5, 6, 7, 8]

# lista_atualizada = lista1 + lista2

# print("Lista 1:{}".format(lista1))
# print("Lista 2:{}".format(lista2))
# print("Lista atualizada:{}".format(lista_atualizada))



palavras = []

quantidade = int(input("Quantas palavras deseja digitar? "))

for i in range(quantidade):
    palavra = input("Digite uma palavra: ")
    palavras.append(palavra)

maior = palavras[0]

for palavra in palavras:
    if len(palavra) > len(maior):
        maior = palavra

print("\nLista:", palavras)
print("Maior palavra:", maior)
print("Quantidade de caracteres:", len(maior))
