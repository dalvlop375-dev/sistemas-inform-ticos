
def main():
    numero1: str = input("Ingrese el primer operando: ")
    signo: str = input("+ o -: ")
    numero2: str = input("Ingrese el segundo operando: ")

    """
    Este bloque solicita al usuario los dos números binarios
    y el signo de la operación (+ o -) que desea realizar.
    Si no se introduce un signo, se realizan ambas operaciones.
    """

    # Validación de los operandos

    if numero1 == "" or numero2 == "":
        print("Error: introduzca operandos")
        exit()

    if len(numero1) > 8 or len(numero2) > 8:
        print("Error: los operandos no pueden tener más de 8 bits")
        exit()

    for bit in numero1:
        if bit != "0" and bit != "1":
            print("Error: solo se aceptan 0 y 1")
            exit()

    for bit in numero2:
        if bit != "0" and bit != "1":
            print("Error: solo se aceptan 0 y 1")
            exit()

    numero1 = numero1.zfill(8)
    numero2 = numero2.zfill(8)

    """
    Este bloque comprueba que los operandos sean binarios,
    tengan entre 1 y 8 bits y completa con ceros a la izquierda
    hasta alcanzar los 8 bits.
    """

    # Validación del signo

    if signo != "+" and signo != "-" and signo != "":
        print("Error: operación no válida. Use + o -")
        exit()

    lista1 = []
    lista2 = []

    for bit1 in numero1:
        lista1.append(str(bit1))

    for bit2 in numero2:
        lista2.append(str(bit2))

    """
    Este bloque guarda los bits de cada operando en una lista
    para poder realizar las operaciones bit a bit.
    """

    # Procesamiento de la operación +

    if signo == "+" or signo == "":

        resultado = ""
        acarreo = 0

        for i in range(len(lista1) - 1, -1, -1):
            bit1 = int(lista1[i])
            bit2 = int(lista2[i])
            suma = bit1 + bit2 + acarreo

            if suma == 0:
                resultado = "0" + resultado
                acarreo = 0

            elif suma == 1:
                resultado = "1" + resultado
                acarreo = 0

            elif suma == 2:
                resultado = "0" + resultado
                acarreo = 1

            elif suma == 3:
                resultado = "1" + resultado
                acarreo = 1

        if acarreo == 1:
            resultado = "1" + resultado

        print("Resultado de la suma:", resultado)

    # Procesamiento de la operación -

    if signo == "-" or signo == "":

        if int(numero2, 2) > int(numero1, 2):
            print("Error: la resta da un número negativo")

        else:
            resultado_negativo = ""
            acarreo_negativo = 0

            for i in range(len(lista1) - 1, -1, -1):
                bit1_negativo = int(lista1[i])
                bit2_negativo = int(lista2[i])
                resta = bit1_negativo - bit2_negativo - acarreo_negativo

                if resta == 0:
                    resultado_negativo = "0" + resultado_negativo
                    acarreo_negativo = 0

                elif resta == 1:
                    resultado_negativo = "1" + resultado_negativo
                    acarreo_negativo = 0

                elif resta == -1:
                    resultado_negativo = "1" + resultado_negativo
                    acarreo_negativo = 1

                elif resta == -2:
                    resultado_negativo = "0" + resultado_negativo
                    acarreo_negativo = 1

            print("Resultado de la resta:", resultado_negativo.zfill(8))


if __name__ == "__main__":
    main()

else:
    print("Modulo importado")
