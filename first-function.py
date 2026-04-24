def saludar(nombre):
    print(f"Hola {nombre}, bienvenido al curso de python")



saludar("Gio")

#-------------------------

def sumar(numero1, numero2):
    resultado = numero1 + numero2
    return resultado


total = sumar(9, 15)
print(total)

#-------------------------


def mostrar_juguetes(nueva_caja):
    print("Los juguetes que hay en la caja son:")
    for juguete in nueva_caja:
        print(juguete)

juguetes = ["max steel", "barbie", "pelota", "carrito"]
mostrar_juguetes(juguetes)