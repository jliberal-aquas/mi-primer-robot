# Programa del libro «Mi primer robot». Copiado del capítulo con herramientas/extraer_codigo.py.
def limitar(x, menor, mayor):
    return max(menor, min(mayor, x))

print(limitar(150, 0, 100))
print(limitar(-20, 0, 100))
print(limitar(42, 0, 100))
