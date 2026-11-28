# Exercicio 7

vendas = []
faturamento = 0 
qtd_total = 0 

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

for venda in vendas:
    
    total = venda["qtd_produto"] * venda["preco"]
    faturamento += total
    qtd_total += venda["qtd_produto"]

    print(venda["nome_produto"], total)

print(f"Quantidade total de produtos: {qtd_total}")
print(f"Faturamento: R$ {faturamento}")