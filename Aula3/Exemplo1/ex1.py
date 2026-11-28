soma = 0

for i in range (5):
    temperatura = float(input(f"Insira aqui as sua venda numero {i+1}: "))
    soma += temperatura

media = soma/(i+1)

print(f"temperatura media é: {media }")