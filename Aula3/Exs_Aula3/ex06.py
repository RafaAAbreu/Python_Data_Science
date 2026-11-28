# Exercicio 6

vendas = []

for i in range(0,3):
    nome = input("Escreva o nome do produto: ")
    qtd_produto = int(input("Escreva a quantidade do produto em estoque: "))
    preco = float(input("Escreva o preço do produto: "))

    venda = {
        "nome_produto": nome,
        "qtd_produto": qtd_produto,
        "preco": preco
    }

    vendas.append(venda)

print(vendas)