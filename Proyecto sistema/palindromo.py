# Nombre y apellidos: Daniel Álvarez López

import sys


# Comprobar que la cadena solo tiene 0 y 1
def validar_cadena(cadena):
    if cadena == "":
        return False

    for caracter in cadena:
        if caracter != "0" and caracter != "1":
            return False

    return True


# Comprobar si es un palíndromo
def es_palindromo(cadena):
    izquierda = 0
    derecha = len(cadena) - 1

    while izquierda < derecha:
        if cadena[izquierda] != cadena[derecha]:
            return False

        izquierda += 1
        derecha -= 1

    return True


def main():
    # Comprobar que hay un argumento
    if len(sys.argv) != 2:
        print("Error: mensaje de uso", file=sys.stderr)
        sys.exit(1)

    cadena = sys.argv[1]

    # Validar la cadena
    if not validar_cadena(cadena):
        print("Error: cadena no válida", file=sys.stderr)
        sys.exit(1)

    # Mostrar el resultado
    if es_palindromo(cadena):
        print("Palíndromo")
    else:
        print("No palíndromo")


if __name__ == "__main__":
    main()