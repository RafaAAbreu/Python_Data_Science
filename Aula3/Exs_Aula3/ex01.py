# Exercicio 1
lista = []

for i in range (1,6):
    lista.append(float(input(f"Insira aqui as sua venda numero {i}: ")))

for i in range (0,5):
    print(lista[i])

print(f"O tamanho da lista é: {len(lista)}")