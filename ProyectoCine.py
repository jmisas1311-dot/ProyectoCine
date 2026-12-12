# Constantes
PRECIO_BOLETA = 12000
PRECIO_COMBO = 15500
PRECIO_NACHOS = 8000
PRECIO_PERRO = 10000
PRECIO_BEBIDA = 5000
IVA = 0.19

# Listas (dinámicas en Python ✅)
compras_boletas = []
compras_comida = []

print("Bienvenido a CinePython")
nombre_cliente = input("Ingrese su nombre: ")

while True:
    print("\n===== MENU =====")
    print("1) Comprar boletas")
    print("2) Comprar comida")
    print("3) Ver recibo y pagar")
    print("4) Salir")
    
    opcion = int(input("Seleccione una opcion: "))

    if opcion == 1:
        cant_boletas = int(input("Ingrese la cantidad de boletas: "))
        edad_cliente = int(input("Edad del cliente: "))

        if 0 <= edad_cliente <= 12:
            descuento = PRECIO_BOLETA * 0.3
        elif edad_cliente >= 60:
            descuento = PRECIO_BOLETA * 0.25
        else:
            descuento = PRECIO_BOLETA

        total_boletas = descuento * cant_boletas
        compras_boletas.append(total_boletas)

        print(f"Agregado: {cant_boletas}x Boletas (${total_boletas})")

    elif opcion == 2:
        while True:
            print("\n===== COMIDA =====")
            print("1. Combo crispetas + gaseosa ($15500)")
            print("2. Nachos ($8000)")
            print("3. Perro caliente ($10000)")
            print("4. Bebida sola ($5000)")
            print("0. Volver al menú")

            opc_comida = int(input("Seleccione una opcion: "))

            if opc_comida == 0:
                break

            cant_comida = int(input("Cantidad: "))

            if opc_comida == 1:
                total = PRECIO_COMBO * cant_comida
                print(f"Agregado: {cant_comida}x Combo crispetas + gaseosa (${total})")

            elif opc_comida == 2:
                total = PRECIO_NACHOS * cant_comida
                print(f"Agregado: {cant_comida}x Nachos (${total})")

            elif opc_comida == 3:
                total = PRECIO_PERRO * cant_comida
                print(f"Agregado: {cant_comida}x Perro caliente (${total})")

            elif opc_comida == 4:
                total = PRECIO_BEBIDA * cant_comida
                print(f"Agregado: {cant_comida}x Bebida sola (${total})")

            else:
                print("Opción inválida")
                continue

            compras_comida.append(total)

    elif opcion == 3:
        total_boletas = sum(compras_boletas)
        total_comida = sum(compras_comida)
        subtotal = total_boletas + total_comida
        impuesto = subtotal * IVA
        total_pagar = subtotal + impuesto

        print("\n===== RECIBO =====")
        print(f"Cliente: {nombre_cliente}")
        print(f"Boletas: ${total_boletas}")
        print(f"Comida: ${total_comida}")
        print(f"IVA (19%): ${impuesto:.0f}")
        print(f"TOTAL: ${total_pagar:.0f}")

    elif opcion == 4:
        print("Saliendo del sistema...")
        break

    else:
        print("Opción inválida")



        