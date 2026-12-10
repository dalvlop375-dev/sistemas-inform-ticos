# README - RedTool

## Descripción

RedTool es un programa desarrollado en Python que permite comprobar si una dirección IPv4 es válida y consultar la dirección MAC de la tarjeta de red activa del equipo. Permite utilizar ambas funciones por separado o al mismo tiempo.

## Requisitos

Para utilizar el programa se necesita:

- Tener instalado Python 3.7 o superior.
- Disponer de un ordenador con Windows o Linux.
- Tener una conexión de red y una tarjeta de red activa para consultar la MAC.
- En Windows, disponer de PowerShell y del módulo NetAdapter.
- En Linux, tener instalado el comando `ip` y acceso a `/sys/class/net/`.

No es necesario instalar librerías adicionales de Python.

## Uso

### Preparación y ejecución

1. Descargar o copiar el archivo `redtool.py` en una carpeta del ordenador.
2. Instalar Python 3.7 o superior si todavía no está instalado.
3. Abrir Visual Studio Code o una terminal.
4. Acceder a la carpeta donde se encuentra `redtool.py`.
5. Abrir una terminal en esa carpeta.
6. Ejecutar el programa escribiendo:

```bash
python redtool.py
```

Si el sistema utiliza `python3`, se debe escribir:

```bash
python3 redtool.py
```

### 1. Comprobar una dirección IP

Sintaxis:

```bash
python redtool.py -ip DIRECCION
```

Ejemplo:

```bash
python redtool.py -ip 192.168.1.10
```

Salida:

```text
[OK] La IP 192.168.1.10 es válida.
```

Si la dirección no es válida, el programa muestra el motivo del error.

### 2. Consultar la dirección MAC

Sintaxis:

```bash
python redtool.py -mac
```

Ejemplo de salida:

```text
Interfaz activa: Ethernet
MAC: 00:1A:2B:3C:4D:5E
```

El nombre de la interfaz y la dirección MAC dependerán del equipo.

### 3. Utilizar ambos modificadores

También se pueden combinar:

```bash
python redtool.py -ip 192.168.1.10 -mac
```

El programa comprueba la IP y muestra la información de la tarjeta de red.

## Funcionamiento

### Validación de la dirección IP

La función `validar_ip(ip)` divide la dirección mediante los puntos y comprueba que tenga exactamente cuatro octetos. Después verifica que cada octeto contenga números, que no tenga ceros a la izquierda y que su valor esté comprendido entre 0 y 255.

### Obtención de la dirección MAC

La función `obtener_mac()` identifica primero el sistema operativo mediante el módulo `platform`.

- **Windows:** utiliza PowerShell y los comandos `Get-NetRoute` y `Get-NetAdapter` para localizar la interfaz de red correspondiente y obtener su dirección MAC.
- **Linux:** utiliza el comando `ip` para localizar la interfaz de red y consulta el archivo `/sys/class/net/` para obtener su dirección MAC.

Finalmente, muestra el nombre de la interfaz y la dirección MAC en mayúsculas y separada por dos puntos.

## Autor

- **Nombre:** Daniel Álvarez López
- **Curso:** 1º DAW A
- **Fecha:** 30/11/2026