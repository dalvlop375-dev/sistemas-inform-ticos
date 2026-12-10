
# Nombre y apellidos: Daniel Álvarez López
# Programa que cifra una frase con Rail Fence.

import sys

RAILES = 3

ABECEDARIO = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M',
              'N', 'Ñ', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']

if len(sys.argv) != 2:
    print('Uso: python railfence.py "<frase>"')
    sys.exit(1)

frase = sys.argv[1]

hay_letra = False

for letra in frase.upper():
    if letra != " ":
        hay_letra = True

    if letra != " " and letra not in ABECEDARIO:
        print("Error: la frase solo puede contener letras del abecedario y espacios.")
        sys.exit(1)

if not hay_letra:
    print("Error: la frase solo puede contener letras del abecedario y espacios.")
    sys.exit(1)

texto = ""

for letra in frase.upper():
    if letra != " ":
        texto += letra

railes = [[], [], []]

# Primer raíl
for posicion in range(0, len(texto), 4):
    railes[0].append(texto[posicion])

# Segundo raíl
for posicion in range(1, len(texto), 2):
    railes[1].append(texto[posicion])

# Tercer raíl
for posicion in range(2, len(texto), 4):
    railes[2].append(texto[posicion])

# Juntamos las letras de los tres raíles
cifrado = ""

for rail in railes:
    for letra in rail:
        cifrado += letra

print("Texto sin espacios: " + texto)
print("Texto cifrado:      " + cifrado)
