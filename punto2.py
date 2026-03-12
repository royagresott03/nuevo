def calcular_impuesto(valor, impuesto=19):
    valor_final = valor + (valor * impuesto / 100)
    return valor_final
totales_con_impuesto = []

for i in range(1, 4):
    try:
        precio = float(input(f"digite el precio del producto{i}: "))
        resultado = calcular_impuesto(precio)
        totales_con_impuesto.append(resultado)
    except ValueError:
        print("no coloco el precio")
for idx, total in enumerate(totales_con_impuesto, 1):
    print(f"producto {idx}: ${total:,.2f}")

print(f"\nsuma de todos los productos: ${sum(totales_con_impuesto):,.2f}")