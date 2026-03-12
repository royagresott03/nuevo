def total_productos(lista):
    return len(lista)

def precio_promedio(lista):
    if not lista:
        return 0
    suma = sum(p["precio"] for p in lista)
    return suma / len(lista)

def producto_mas_caro(lista):
    if not lista:
        return None
    return max(lista, key=lambda x: x["precio"])

def producto_mas_barato(lista):
    if not lista:
        return None
    return min(lista, key=lambda x: x["precio"])
productos = []
print("(instruccion:: colocar fin cuando desee terminar)\n")

while True:
    nombre = input("nombre del producto: ")
    if nombre.lower() == "fin":
        break
    
    try:
        precio = float(input(f"precio {nombre}: "))
        productos.append({"nombre": nombre, "precio": precio})
    except ValueError:
        print("hubo un error en el precio")
if productos:
    caro = producto_mas_caro(productos)
    barato = producto_mas_barato(productos)
    print(f"total de productos:   {total_productos(productos)}")
    print(f"precio promedio:      ${precio_promedio(productos):.2f}")
    print(f"producto mas caro:    {caro['nombre']} (${caro['precio']})")
    print(f"producto mas barato:  {barato['nombre']} (${barato['precio']})")
else:
    print("no se ingresaron productos para generar el reporte")