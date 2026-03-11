inventario = []


opcion = 1
print("Bienvenido al modulo de inventario")
while opcion < 3:
    print("1. Ingresar venta.")
    print("2. Visualizar ventas.")
    print("3. Salir.")
    opcion = int(input("Ingrese la opcion que va a elegir \n"))

    match opcion:
        case 1:
            nombre = input("Ingrese el nombre del producto \n  ")

            while True:
                try:
                    precio = float(input("Ingrese el precio del producto: \n "))
                    break
                except ValueError:
                    print(
                        "Error: Por favor, ingrese un valor numérico válido para precio."
                    )

            while True:
                try:
                    cantidad = int(input("Ingrese la cantidad del producto: \n  "))
                    break
                except ValueError:
                    print(
                        "Error: Por favor, ingrese un valor numérico válido para cantidad."
                    )

            subtotal = precio * cantidad
            print(" El subtotal es:", subtotal)

            # crear el diccionario producto_nuevo
            producto_nuevo = {
                "nombre": nombre,
                "precio": precio,
                "cantidad": cantidad,
            }
            inventario.append(producto_nuevo)
        case 2:
            print(inventario)
        case 3:
            print("Saliendo del sistema")
