def limitar(x, menor, mayor):
    return max(menor, min(mayor, x))

print(limitar(150, 0, 100))
print(limitar(-20, 0, 100))
print(limitar(42, 0, 100))
