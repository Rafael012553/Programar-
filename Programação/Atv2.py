numeros = []

print("\nDigite 8 números:")

for i in range(8):
    num = int(input(f"Número {i+1}: "))
    numeros.append(num)

contagem = {}

for num in numeros:
    if num in contagem:
        contagem[num] += 1
    else:
        contagem[num] = 1

print("\nNúmeros repetidos:")

repetidos = False
for num, qtd in contagem.items():
    if qtd > 1:
        print(f"O número {num} apareceu {qtd} vezes")
        repetidos = True

if not repetidos:
    print("Nenhum número foi repetido.")