# lista de compras 

compras = [
    {"produto": "pão", "quantidade": 1, "preco": 6.50},
    {"produto": "leite", "quantidade": 2, "preco": 4.00},
    {"produto": "café", "quantidade": 1, "preco": 12.00},
    {"produto": "arroz", "quantidade": 7, "preco": 6.00},
    {"produto": "feijão", "quantidade": 3, "preco": 7.00},
    {"produto": "batata", "quantidade": 12, "preco": 0.70},
    {"produto": "bolacha", "quantidade": 5, "preco": 3.00},

]
 
 # imprimindo a lista de compras
for item in compras: 
    print(f"produto: {item['produto']} / quantidade: {item['quantidade']} / preco: {item['preco']:.2f}")

# calculando o total gasto, o item mais caro e o item com maior quantidade
    total = 0
    maiscaro = compras[0]
    maiorquantidade = compras[0]

    for item in compras:
        total += item['quantidade'] * item['preco']
        if item['preco'] > maiscaro['preco']:
            maiscaro = item
        if item['quantidade'] > maiorquantidade['quantidade']:
            maiorquantidade = item

#resumo das compras
print("\nResumo das compras:")
print(f"total de itens diferentes: {len(compras)}")
print(f"Total gasto: R$ {total:}")
print(f"Item mais caro: {maiscaro['produto']} / R$ {maiscaro['preco']:}")
print(f"Item com maior quantidade: {maiorquantidade['produto']} / quantidade: ({maiorquantidade['quantidade']} unidades)")
