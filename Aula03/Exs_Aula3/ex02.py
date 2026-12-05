# Exercicio 2
lista = []
valor_total = 0

for i in range (1,6):
    lista.append(float(input(f"Insira aqui as sua venda numero {i}: ")))

for i in range (0,5):
    valor_total += lista[i]

media = valor_total/(i+1)

print(f"O valor total das vendas é: {valor_total}")
print(f"O valor medio das vendas é: {media}")
print(f"O valor maximo das vendas é: {max(lista)}")
print(f"O valor minimo das vendas é: {min(lista)}")
