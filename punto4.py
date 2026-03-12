def procesar_retiro():
    try:
        saldo = int(input("digite su saldo actual: "))
    except ValueError:
        print("el saldo debe ser entero")
        return
    entrada_retiro = input("digite el monto que va a sacar: ")
    if not entrada_retiro.replace("-", "", 1).isdigit():
        print("Error: Debe ingresar un número válido.")
    else:
        monto = int(entrada_retiro)
        if monto < 0:
            print("Error: El monto no puede ser negativo.")
        elif monto > saldo:
            print("saldo insuficientes")
            
        else:
            saldo -= monto
            print(f"retiro exitoso, su saldo actual es: ${saldo}")
procesar_retiro()