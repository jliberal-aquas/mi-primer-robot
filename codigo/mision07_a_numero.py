# Programa del libro «Mi primer robot». Copiado del capítulo con herramientas/extraer_codigo.py.
def a_numero(texto):
    try:
        return int(texto)
    except ValueError:
        return None
