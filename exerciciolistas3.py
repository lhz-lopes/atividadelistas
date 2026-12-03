palavras = []
qntd = int(input('Quantas palavras deseja digitar?: '))
for l in range(qntd):
    palavra = input('Digite uma palavra: ')
    palavras.append(palavra)
maior = palavras [0]
for palavra in palavras:
    if len(palavra) > len(maior):
        maior = palavra

print(palavras)
print(maior)
print('Quantidade de caracteres', len(maior))            