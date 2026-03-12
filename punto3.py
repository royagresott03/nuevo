def analizar_numeros(*args, **kwargs):
    mostrar_pares = kwargs.get('mostrar_pares', False)
    mostrar_impares = kwargs.get('mostrar_impares', False)

    pares = [n for n in args if n % 2 == 0]
    impares = [n for n in args if n % 2 != 0]
    
    if mostrar_pares:
        txt_pares = ", ".join(map(str, pares)) if pares else "ninguno"
        print(f"numeros pares: {txt_pares} (total: {len(pares)})")
        
    if mostrar_impares:
        txt_impares = ", ".join(map(str, impares)) if impares else "ninguno"
        print(f"numeros inpares: {txt_impares} (total: {len(impares)})")
entrada = input("digita numeros enteros pero deben estar separados por un espacio: ")
try:
    lista_numeros = [int(n) for n in entrada.split()]
    analizar_numeros(*lista_numeros, mostrar_pares=True, mostrar_impares=True)

except ValueError:
    print("no ingresaste los numeros enteros con espacios")