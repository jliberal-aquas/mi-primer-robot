texto = "cerca"
try:
    distancia = int(texto)
    print("Distancia:", distancia)
except ValueError:
    print("Eso no es un número")
print("Sigo funcionando")
