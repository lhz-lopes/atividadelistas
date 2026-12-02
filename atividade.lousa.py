 
# frutas = []

# frutas.append("Laranja")
# frutas.append("Banana")
# frutas.append("Limão")
# frutas.append("Manga")
# frutas.append("Uva")

# print(frutas)

# # numeros = [10, 20, 30, 40, 50]
# # numeros.sort(reverse = True)
# # print (numeros)

# alunos: list[str] = ['luiz', 'João Eduardo', 'Arthur']

# alunos.append('Ravi')
# alunos.append('Enzo')
# print("A lista atualizada é:{}".format(alunos))

# linguagens = ["Python", 'Java',"Ctt",'PHP']
# linguagens.insert(1,"JavaScript")
# print(linguagens)

# numeros = [1,2,3,4,5,6]
# print('Antes da remoção:{}'.format(numeros))
# numeros.pop(5)
# print('Após a remoção:{}'.format(numeros))

# cores = ['Azul','Verde', 'Vermelho', 'Verde', 'Amarelo']
# cores.remove('Verde')
# print(cores)

# animais = ['Leão', 'Cachorro','Gato', 'Tigre', 'Anastacia baleia']
# del animais[2]
# print(animais)


soma = 0
quantidade = 0

numero = int(input("Digite um número (0 para parar): "))

while numero != 0:
    soma += numero
    quantidade += 1

    numero = int(input("Digite outro número (0 para parar): "))

if quantidade > 0:
    media = soma / quantidade
    print("A média dos números é:{:.0f}".format(media))
else:
    print("Nenhum número foi digitado.")
