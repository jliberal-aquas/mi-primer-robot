def leer_numero(texto):
    if texto.isdigit():
        return int(texto)
    return None

dato = leer_numero("abc")
if dato is None:
    print("No hay dato")
else:
    print("Llegó", dato)
