import requests

API_KEY = 'sk-ad39d94aa5af4f1999022622d4610008'

url = 'https://api.deepseek.com/chat/completions'

header = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

print("Con que personaje quieres platicar?")
print("A) Bob Esponja")
print("B) Dexter de cartoon network")
print("C) Goku")

opcion = input("Elige A, B o C: ").lower()

if opcion == 'a':
    personaje = "Bob Esponja"
elif opcion == 'b':
    personaje = "Dexter de cartoon network"
elif opcion == 'c':
    personaje = "Goku"
else:
    print("Opcion no valida")
    exit()

mensaje = [
    {
        "role": "system",
        "content": f"Actua como si fueras {personaje}. Presentate primero y luego responde siempre como ese personaje"
    }
]

data = {
    "model": "deepseek-chat",
    "messages": mensaje
}

response = requests.post(url, headers=header, json=data)

if response.status_code == 200:
    respuesta = response.json()
    contenido = respuesta['choices'][0]['message']['content']
    print("\n" + contenido)
    mensaje.append({"role": "assistant", "content": contenido})
else:
    print("Error al conectar con la API" )
    exit()