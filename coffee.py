print("===Bienvenido a la Cafeteria Python!===")
print("Estas son nuestras opciones del menu: \n")

print("1. Cafe americano - $40")
print("2. Capuchino - $50")
print("3. Latte - $60")
print("4. Pan dulce - $20")
print("5. Salir")

total = 0


while True:

    option = int(input("\nPor favor, selecciona una opcion (1-4): "))


    if option == 1:
        total = total + 40
        print("Agregaste Cafe americano a tu orden - $40")
    elif option == 2:
        total = total + 50
        print("Agregaste Capuchino a tu orden - $50")
    elif option == 3:
        total = total + 60
        print("Agregaste Late a tu orden - $60")
    elif option == 4:
        total = total + 20
        print("Agregaste Pan dulce a tu orden - $20")
    elif option == 5:
        break
    else:
        print("Opcion no valida. Por favor selecciona una opcion del 1 al 5.")



print("\n === Resumen de tu orden ===")
print(f"Total a pagar: ${total}")
print("Gracias por visitar la Cafeteria Python. ¡Que tengas un buen dia!")