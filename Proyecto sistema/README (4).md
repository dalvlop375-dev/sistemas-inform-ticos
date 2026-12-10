# redtool.py - Herramienta de red

## Descripción

`redtool.py` es un programa desarrollado en Python que permite realizar comprobaciones básicas de red desde la terminal.

Permite validar direcciones IPv4, consultar la dirección MAC de la tarjeta de red activa y comprobar si un equipo responde a una petición ping.

## Requisitos

Para utilizar el programa se necesita:

- Python 3.7 o superior.
- Un sistema operativo Windows o Linux.
- Conexión a una red para consultar la tarjeta activa y realizar comprobaciones ping.
- En Linux, los comandos `ip` y `ping` deben estar disponibles.
- En Windows, PowerShell y el comando `ping` deben estar disponibles.

No es necesario instalar librerías externas de Python, ya que se utilizan módulos incluidos en Python.

## Instalación y ejecución

### 1. Comprobar que Python está instalado

En Windows, abrir CMD o PowerShell y ejecutar:

```bash
python --version
```

En Linux, abrir una terminal y ejecutar:

```bash
python3 --version
```

Debe aparecer la versión de Python instalada.

### 2. Guardar el archivo

Guardar el archivo `redtool.py` dentro de una carpeta del ordenador.

Por ejemplo:

```text
redtool/
└── redtool.py
```

### 3. Abrir la terminal en la carpeta

Entrar desde la terminal en la carpeta donde se encuentra el archivo.

En Windows:

```bash
cd C:\Users\Usuario\Desktop\redtool
```

En Linux:

```bash
cd /home/usuario/redtool
```

Hay que sustituir las rutas de ejemplo por la ubicación real de la carpeta.

### 4. Ejecutar el programa

En Windows:

```bash
python redtool.py
```

En Linux:

```bash
python3 redtool.py
```

Si no se introduce ningún modificador, el programa muestra la ayuda con las opciones disponibles.

## Uso

El programa dispone de tres modificadores opcionales:

### Modificador -ip

Permite comprobar si una dirección IPv4 tiene un formato válido.

**Sintaxis:**

```bash
python redtool.py -ip DIRECCION
```

**Ejemplo correcto:**

```bash
python redtool.py -ip 192.168.1.1
```

**Salida aproximada:**

```text
[OK] La IP 192.168.1.1 es válida.
```

**Ejemplo incorrecto:**

```bash
python redtool.py -ip 192.168.1.300
```

**Salida aproximada:**

```text
[ERROR] La IP 192.168.1.300 no es válida: el octeto 4 (300) está fuera del rango 0-255.
```

### Modificador -mac

Permite mostrar el nombre de la tarjeta de red activa y su dirección MAC.

**Sintaxis:**

```bash
python redtool.py -mac
```

**Salida aproximada:**

```text
Interfaz activa: Wi-Fi
MAC: AA:BB:CC:DD:EE:FF
```

El nombre de la interfaz y la dirección MAC dependerán del ordenador.

### Modificador -ping

Permite comprobar si una dirección IP responde a una petición ping.

Este modificador debe aparecer siempre en primer lugar y seguido de `-ip` y una dirección IPv4.

**Sintaxis:**

```bash
python redtool.py -ping -ip DIRECCION
```

**Ejemplo:**

```bash
python redtool.py -ping -ip 8.8.8.8
```

Si la máquina responde:

```text
[OK] La IP 8.8.8.8 es válida.
[OK] La máquina 8.8.8.8 está presente en la red (responde al ping).
```

Si no responde:

```text
[OK] La IP 192.0.2.1 es válida.
[ERROR] La máquina 192.0.2.1 no responde: no está presente en la red o bloquea el ping.
```

Que un equipo no responda al ping no significa necesariamente que esté apagado, ya que puede bloquear este tipo de peticiones.

### Combinar modificadores

Los modificadores `-ip` y `-mac` se pueden utilizar juntos.

También se puede combinar `-ping` con `-mac`, respetando el orden obligatorio de `-ping`.

**Ejemplo:**

```bash
python redtool.py -ping -ip 8.8.8.8 -mac
```

Primero se valida la IP y se realiza el ping. Después se muestra la tarjeta de red activa y su dirección MAC.

## Funcionamiento

### Validación de direcciones IPv4

La función `validar_ip(ip)` comprueba que la dirección IPv4 cumpla las siguientes condiciones:

- Debe contener exactamente cuatro octetos separados por puntos.
- Ningún octeto puede estar vacío.
- Todos los octetos deben contener números.
- No se permiten ceros a la izquierda.
- Cada octeto debe estar comprendido entre 0 y 255.

La función devuelve si la dirección es válida y, en caso contrario, el motivo del error.

### Obtención de la dirección MAC

La función `obtener_mac()` identifica el sistema operativo mediante el módulo `platform`.

- **Windows:** utiliza PowerShell para buscar una tarjeta de red cuyo estado sea `Up` y obtener su nombre y dirección MAC.
- **Linux:** consulta la ruta de red predeterminada mediante el comando `ip route show default`. Después obtiene la dirección MAC de la interfaz correspondiente.

La función `validar_mac(mac)` comprueba que la dirección MAC tenga seis pares de caracteres hexadecimales. También permite normalizar direcciones que utilicen guiones en lugar de dos puntos.

### Comprobación mediante ping

La función `comprobar_host(ip)` utiliza el módulo `subprocess` para ejecutar el comando ping del sistema operativo.

- **Windows:** utiliza `ping -n 1 -w 1000 DIRECCION`, enviando un paquete y estableciendo un tiempo de espera de 1000 milisegundos. Comprueba el código de retorno y que la respuesta contenga `TTL=`.
- **Linux:** utiliza `ping -c 1 -W 1 DIRECCION`, enviando un paquete y esperando un máximo de un segundo.

La función devuelve `True` si considera que el equipo responde y `False` si no responde o se produce un error.

### Función principal

La función `main()` configura los argumentos mediante `argparse`, comprueba los modificadores introducidos y ejecuta las funciones correspondientes.

También controla los errores y devuelve un código de salida:

| Código | Significado |
|---|---|
| 0 | Ejecución correcta. |
| 1 | Dirección IP no válida o error al obtener la tarjeta de red. |
| 2 | Uso incorrecto de los modificadores de ping. |
| 3 | El equipo no responde al ping. |

El programa utiliza `sys.exit(main())` para devolver el código de salida al sistema operativo.

## Reutilización del código

Esta práctica parte del programa desarrollado en la práctica anterior `redtool.py`.

Se han reutilizado y adaptado las funciones de validación de direcciones IPv4, validación de MAC y obtención de la tarjeta de red activa.

Como ampliación, se ha añadido el modificador `-ping` y la función `comprobar_host(ip)`, que permite comprobar si una dirección IP responde.

También se ha adaptado la función principal para gestionar los nuevos argumentos, controlar el orden obligatorio de `-ping` y devolver los códigos de salida correspondientes.

## Autor

- **Nombre:** Daniel Álvarez López
- **Curso:** 1º DAW A
- **Fecha:** 10/12/2026

## Uso de herramientas de IA

Se ha utilizado ChatGPT como herramienta de apoyo para comprender, revisar y resolver dudas sobre el funcionamiento del código, así como para organizar la documentación de esta práctica.