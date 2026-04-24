def caja_registradora():
    productos = []

    for i in range(5):
        elproducto = input("Ingrese el nombre del producto: ")
        productos.append(elproducto)
    
    productos[4] = "este es el producto cambiado XD"
    productos.pop(2)
    productos.remove("coca")

    for product in productos:
        print(f"El producto registrado es: {product}")


    



caja_registradora()