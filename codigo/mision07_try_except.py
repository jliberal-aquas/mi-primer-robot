# Programa del libro «Mi primer robot». Copiado del capítulo con herramientas/extraer_codigo.py.
texto = "cerca"
try:
    distancia = int(texto)
    print("Distancia:", distancia)
except ValueError:
    print("Eso no es un número")
print("Sigo funcionando")
