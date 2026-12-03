# Questão 01 git hub 
numeros = []

quantidade = int(input("Quantos números deseja digitar? "))

for i in range(quantidade):
    numero = int(input("Digite um número inteiro: "))
    numeros.append(numero)

pares = 0
impares = 0

for numero in numeros:
    if numero % 2 == 0:
        pares += 1
    else:
        impares += 1

print("Lista de números:{}".format(numeros))
print("Quantidade de pares:{}".format(pares))
print("Quantidade de ímpares:{}".format(impares))