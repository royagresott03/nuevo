limite = int(input("digita un numero positivo:"))

if limite <= 0:
    print("debe ser mayor que cero")
else:
    tabla_mas_larga = 0
    max_elementos = 0

    for i in range(1, limite + 1):
        print(f"\n tabla {i}")
        elementos_esta_tabla = 0
        
        for j in range(1, 11):
            resultado = i * j
            print(f"{i} x {j} = {resultado}")
            elementos_esta_tabla += 1
        
        if elementos_esta_tabla >= max_elementos:
            max_elementos = elementos_esta_tabla
            tabla_mas_larga = i
print(f"la tabla mas larga es: {tabla_mas_larga}")   