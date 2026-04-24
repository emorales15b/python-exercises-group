movies = ["Maxtrix", "Shrek", "Inception", "Interstellar", "The lord of the rings"]



print("Peliculas disponibles:\n")

for pelicula in movies:
    print(f"- {pelicula}")

option = int(input("\nSelecciona una pelicula: "))


peli = movies[option - 1]

print("\nPelicula seleccionada")
print(f"\nHas seleccionado {peli} felicidades")