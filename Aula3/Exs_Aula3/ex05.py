# Exercicio 5

cadastros = {}
qtd_cadastros = int(input("Quantos cadastros você gostaria de fazer?: "))

for i in range(qtd_cadastros):
    id = int(input("Insira o código do produto: "))
    nome = input("Insira o nome do produto: ")
    categoria = input("Insira a categoria do produto: ")
    preco_unitario = float(input("Insira o preço unitario do produto: "))
    qtd = int(input("Insira a quantidade do produto em estoque: "))

    cadastros[id] = {
            "nome": nome,
            "categoria": categoria,
            "preco_unitario": preco_unitario,
            "qtd": qtd
        }

print(cadastros)