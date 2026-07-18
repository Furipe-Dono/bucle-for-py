# 1. Básico: números enteros del 0 al 100
print("1. Básico")
for numero in range(0, 101):
    print(numero)

# 2. Múltiplos de 2 entre 2 y 500
print("\n2. Múltiplos de 2")
for numero in range(2, 501, 2):
    print(numero)

# 3. Contando Vanilla Ice
print("\n3. Contando Vanilla Ice")
for numero in range(1, 101):
    if numero % 10 == 0:
        print("baby")
    elif numero % 5 == 0:
        print("ice ice")
    else:
        print(numero)

# 4. Wow. Número gigante a la vista
print("\n4. Wow. Número gigante a la vista")
suma = 0

for numero in range(0, 500001, 2):
    suma += numero

print("La suma total es:", suma)

# 5. Regrésame al 3
print("\n5. Regrésame al 3")
for numero in range(2024, 0, -3):
    print(numero)

# 6. Contador dinámico
print("\n6. Contador dinámico")
numInicial = 3
numFinal = 10
multiplo = 2

for numero in range(numInicial + 1, numFinal + 1):
    if numero % multiplo == 0:
        print(numero)