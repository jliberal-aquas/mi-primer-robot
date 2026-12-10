def a_centimetros(microsegundos):
    return microsegundos * 0.0343 / 2

d = a_centimetros(1000)
print(d)
print(a_centimetros(2000))
