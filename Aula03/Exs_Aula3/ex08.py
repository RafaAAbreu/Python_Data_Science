# Exercicio 8

faturamento_total = 0
qtd_total = 0
ticket_medio = 0

def calcular_faturamento(qtd_produto, preco):
    global faturamento_total
    faturamento_total = qtd_produto * preco
    return faturamento_total

def calcular_quantidade(qtd_produto, preco):
    global qtd_total
    qtd_total += qtd_produto
    return qtd_total

def calcular_ticket_medio(qtd_produto, preco):
    global ticket_medio
    ticket_medio = preco / qtd_produto
    return ticket_medio

for i in range(0,3):
    nome = input("Escreva o nome do produto: ")
    qtd_produto = int(input("Escreva a quantidade do produto em estoque: "))
    preco = float(input("Escreva o preço do produto: "))

    faturamento_total += calcular_faturamento(qtd_produto, preco)
    qtd_total += calcular_quantidade(qtd_produto, preco)
    ticket_medio = calcular_ticket_medio(qtd_produto, preco)

    print(f"Faturamento do produto {nome}: R$ {faturamento_total:.2f}")
    print(f"Quantidade total de produtos: {qtd_total}")
    print(f"Ticket médio{nome}: R$ {ticket_medio:.2f}")