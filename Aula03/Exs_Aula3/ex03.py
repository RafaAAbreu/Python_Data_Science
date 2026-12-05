# Exercicio 3
lista = []
lista_atingiu_meta = []
lista_nao_atingiu_meta = []
valor_total = 0

for i in range (1,6):
    lista.append(float(input(f"Insira aqui as sua venda numero {i}: ")))
# lista = [1,2,3,4,5]

for i in range (0,len(lista)):
    if lista[i] > 500:
        lista_atingiu_meta.append(lista[i])
    else:
        lista_nao_atingiu_meta.append(lista[i])

print(f"As vendas que atingiram a meta são: {lista_atingiu_meta}")
print(f"As vendas que não atingiram a meta são: {lista_nao_atingiu_meta}")
print(f"Quantidade de vendas que atingiram a meta é: {len(lista_atingiu_meta)}")
print(f"Quantidade de vendas que não atingiram a meta é: {len(lista_nao_atingiu_meta)}")

