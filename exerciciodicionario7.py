principal = {}
backup = {}

while True:
    chave = input("Digite uma chave (ou 0 para sair): ")

    if chave == "0":
        break

    valor = input("Digite um valor: ")

    principal[chave] = valor
    backup[chave] = valor

    if len(principal) == 5:
        print("\nDados do dicionário principal:")

        for chave, valor in principal.items():
            print(chave, ":", valor)

        principal.clear()

print("\nDicionário de backup:")
for chave, valor in backup.items():
    print(chave, ":", valor)