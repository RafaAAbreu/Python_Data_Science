qtd = int(input(f"Insira aqui a quantidade: "))
soma = 0
alertas = 0

for i in range(qtd):
    temp = float(input(f"Temperatura da maquina {i+1}"))

    soma += temp
        
    if temp > 80:
        alertas += 1
        print("Alerta temperatura elevada")
    else:
        print("Temperatura normal")

if qtd > 0:
    media = soma / qtd

    print(f"Temperatura media {media:.2f}")
    print(f"Quantidade alerta {alertas}")
else:
    print("Nenuma maquina analisada")