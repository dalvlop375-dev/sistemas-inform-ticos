# Ejercicio: Comprobar palíndromos binarios

**Nombre y apellidos:** Daniel Álvarez López

## 1. Descripción

Este programa comprueba si una cadena de números binarios es un
palíndromo.

Un palíndromo es una cadena que se lee igual de izquierda a derecha que
de derecha a izquierda.

Ejemplos: - `10101` → Palíndromo. - `1001` → Palíndromo. - `10110` → No
palíndromo.

## 2. Requisitos

Para ejecutar el programa se necesita:

-   Tener instalado **Python 3**.
-   Disponer de una terminal o consola desde la que ejecutar comandos.
-   Guardar el archivo `palindromo.py` en una carpeta del ordenador.

El código utiliza funciones disponibles en Python 3, por lo que es
compatible con las versiones de Python 3. No necesita instalar módulos
externos: `sys` forma parte de la biblioteca estándar de Python.

## 3. Ejecución del programa

El programa se ejecuta desde una terminal, pasando la cadena binaria
como argumento. No hay que escribir la cadena cuando el programa ya está
funcionando ni utilizar `input()`.

### En Windows

Se puede utilizar **Símbolo del sistema (CMD)**, **PowerShell** o la
terminal integrada de Visual Studio Code.

1.  Abre la terminal.
2.  Accede a la carpeta donde está guardado `palindromo.py`. Por
    ejemplo:

``` bash
cd Escritorio
```

Si el archivo está dentro de otra carpeta, escribe la ruta de esa
carpeta. 3. Ejecuta el programa escribiendo:

``` bash
python palindromo.py 10101
```

En algunos equipos, el comando para iniciar Python puede ser:

``` bash
py palindromo.py 10101
```

### En Linux o macOS

Abre la aplicación Terminal, accede a la carpeta donde está el archivo y
ejecuta:

``` bash
python3 palindromo.py 10101
```

### Ejemplos de ejecución

Si introducimos una cadena que es un palíndromo:

``` bash
python palindromo.py 10101
```

El resultado será:

``` text
Palíndromo
```

Si introducimos una cadena que no es un palíndromo:

``` bash
python palindromo.py 10110
```

El resultado será:

``` text
No palíndromo
```

También podemos probar una cadena no válida:

``` bash
python palindromo.py 10a01
```

El programa mostrará:

``` text
Error: cadena no válida
```

Si no escribimos ningún argumento o escribimos más de uno:

``` bash
python palindromo.py
```

El programa mostrará:

``` text
Error: mensaje de uso
```

Los mensajes de error se envían a la salida de errores (`sys.stderr`) y
el programa termina con un código de salida distinto de cero.

## 4. Funciones utilizadas

### `validar_cadena(cadena)`

Comprueba que la cadena no esté vacía y que solamente contenga ceros y
unos.

-   Devuelve `True` si la cadena es válida.
-   Devuelve `False` si contiene algún carácter incorrecto.

### `es_palindromo(cadena)`

Comprueba si la cadena es un palíndromo.

Utiliza dos variables: - `izquierda`: señala la primera posición. -
`derecha`: señala la última posición.

Mediante un bucle `while`, compara los caracteres de ambos extremos
hasta llegar al centro.

-   Devuelve `True` si todos los caracteres coinciden.
-   Devuelve `False` si encuentra alguna diferencia.

### `main()`

Es la función principal del programa. Comprueba los argumentos, valida
la cadena y muestra el resultado.

## 5. Control de errores

El programa contempla los siguientes errores:

-   Si no se introduce ningún argumento o se introducen varios, muestra
    `Error: mensaje de uso`.
-   Si la cadena contiene caracteres distintos de `0` y `1`, muestra
    `Error: cadena no válida`.

## 6. Conclusión

Con este ejercicio se trabaja el uso de funciones, condicionales, bucles
`while`, cadenas de texto, argumentos de ejecución y control de errores
en Python.
