# Cifrado César

**Autor:** Daniel Álvarez López

## 1. Descripción

Este programa realiza el cifrado César utilizando el alfabeto español de 27 letras, incluida la Ñ.

Consiste en desplazar cada letra un número determinado de posiciones según la rotación indicada.

El programa conserva las mayúsculas y minúsculas, mantiene los espacios y signos de puntuación y elimina las tildes de las vocales.

## 2. Requisitos

- Tener Python 3 instalado.
- Disponer de una terminal para ejecutar el programa.

## 3. Ejecución

Para ejecutar el programa, hay que escribir en la terminal:

```bash
python cesar.py <rotacion> "<frase>"
```

- `rotacion`: número entero de posiciones que se desplazan las letras.
- `frase`: texto que queremos cifrar, escrito entre comillas.

## 4. Ejemplos de uso

**Ejemplo 1:**

```bash
python cesar.py 3 "Hola mundo"
```

Resultado:

```text
Krñd oxpgr
```

**Ejemplo 2:**

```bash
python cesar.py 5 "Programar en Python mola"
```

Resultado:

```text
Uwtlwfqfw jr Udymtr qtpf
```

**Ejemplo 3:**

```bash
python cesar.py -3 "Krñd oxpgr"
```

Resultado:

```text
Hola mundo
```

## 5. Funciones utilizadas

- `posicion(letra, lista)`: busca una letra y devuelve su posición.
- `quitar_tilde(letra)`: sustituye las vocales acentuadas por vocales sin tilde.
- `desplazar(letra, rotacion)`: desplaza una letra según la rotación.
- `cifrar(frase, rotacion)`: cifra una frase completa.
- `main()`: comprueba los argumentos y ejecuta el programa.

## 6. Control de errores

El programa comprueba que se introduzcan los dos argumentos necesarios y que la rotación sea un número entero.

Si los datos no son correctos, muestra un mensaje de error o las instrucciones de uso.

## 7. Restricciones

Para realizar la práctica se han utilizado listas, bucles, funciones y el operador módulo `%`.

No se han utilizado las funciones prohibidas `ord()`, `chr()`, `index()`, `find()`, `count()`, `str.translate()` ni `str.maketrans()`.

## 8. Conclusión

Con esta práctica he aprendido a trabajar con listas, recorrer elementos mediante bucles, utilizar el operador módulo y organizar un programa mediante funciones. También he aprendido a recibir argumentos desde la terminal utilizando `sys.argv`.
