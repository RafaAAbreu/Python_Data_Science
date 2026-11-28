# Exercicio 4

produto1 = int(input("Escreva o preço do produto 1: "))
produto2 = int(input("Escreva o preço do produto 2: "))
produto3 = int(input("Escreva o preço do produto 3: "))

array = [produto1, produto2, produto3]

print(f"O produto de valor {min(array)} é o mais barato")