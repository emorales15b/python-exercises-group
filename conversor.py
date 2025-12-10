print("===Conversor de Divisas===")

print("1- USD A MXN")
print("2- MXN A USD")
print("3- EUR A MXN")
print("4- MXN A EUR")

option = int(input("Selecciona una opcion (1-4): "))

cantidad = float(input("Ingresa la cantidad que deseas convertir: "))

if option == 1:
    resultado = cantidad * 18.30
    print(f"{cantidad} USD son {resultado} MXN")
elif option == 2:
    resultado = cantidad / 18.30
    print(f"{cantidad} MXN son {resultado} USD")
elif option == 3:
    resultado = cantidad * 20.10
    print(f"{cantidad} EUR son {resultado} MXN")
elif option == 4:
    resultado = cantidad / 20.10
    print(f"{cantidad} MXN son {resultado} EUR")
else:
    print("Opcion no valida. Por favor selecciona una opcion del 1 al 4.")