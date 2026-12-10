
import argparse
import sys
import subprocess
import platform
import re


# Comprueba si una dirección IPv4 cumple todas las reglas.
def validar_ip(ip):
    partes_ip = ip.split(".")

    if len(partes_ip) != 4:
        return False, f"debe tener 4 octetos separados por puntos y tiene {len(partes_ip)}"

    for posicion, numero_octeto in enumerate(partes_ip, start=1):

        if numero_octeto == "":
            return False, f"el octeto {posicion} está vacío"

        if not numero_octeto.isascii() or not numero_octeto.isdigit():
            return False, f"el octeto {posicion} ('{numero_octeto}') no es un número"

        if len(numero_octeto) > 1 and numero_octeto.startswith("0"):
            return False, f"el octeto {posicion} ('{numero_octeto}') tiene ceros a la izquierda"

        # Evita convertir números demasiado grandes a entero.
        if len(numero_octeto) > 3 or int(numero_octeto) > 255:
            return False, f"el octeto {posicion} ({numero_octeto}) está fuera del rango 0-255"

    return True, ""


# Comprueba que una dirección MAC tenga el formato correcto.
def validar_mac(mac):
    mac = mac.replace("-", ":").upper()

    if re.fullmatch(r"[0-9A-F]{2}(:[0-9A-F]{2}){5}", mac):
        return mac

    return None


# Busca la tarjeta de red activa y obtiene su dirección MAC.
def obtener_mac():
    sistema = platform.system()

    try:
        if sistema == "Windows":

            comando = [
                "powershell",
                "-NoProfile",
                "-Command",
                "Get-NetAdapter | Where-Object { $_.Status -eq 'Up' } | "
                "Select-Object -First 1 | ForEach-Object { "
                '"$($_.Name)|$($_.MacAddress)" }'
            ]

            respuesta = subprocess.run(
                comando,
                capture_output=True,
                text=True,
                errors="replace",
                timeout=5
            )

            if respuesta.returncode == 0:
                datos_adaptador = respuesta.stdout.strip().split("|", 1)

                if len(datos_adaptador) == 2:
                    nombre_tarjeta = datos_adaptador[0].strip()
                    direccion_mac = validar_mac(datos_adaptador[1].strip())

                    if nombre_tarjeta and direccion_mac:
                        return nombre_tarjeta, direccion_mac

        elif sistema == "Linux":

            respuesta = subprocess.run(
                ["ip", "route", "show", "default"],
                capture_output=True,
                text=True,
                errors="replace",
                timeout=5
            )

            if respuesta.returncode == 0:
                partes_ruta = respuesta.stdout.split()

                if "dev" in partes_ruta:
                    posicion_dev = partes_ruta.index("dev")

                    if posicion_dev + 1 < len(partes_ruta):
                        nombre_tarjeta = partes_ruta[posicion_dev + 1]

                        with open(
                            f"/sys/class/net/{nombre_tarjeta}/address",
                            "r"
                        ) as fichero:
                            direccion_mac = validar_mac(fichero.read().strip())

                        if direccion_mac:
                            return nombre_tarjeta, direccion_mac

    except (OSError, subprocess.SubprocessError, ValueError, UnicodeError):
        return None, None

    return None, None


# Comprueba si una máquina responde al ping.
def comprobar_host(ip):
    sistema = platform.system()

    if sistema == "Windows":
        comando_ping = [
            "ping", "-n", "1", "-w", "1000", ip
        ]

    elif sistema == "Linux":
        comando_ping = [
            "ping", "-c", "1", "-W", "1", ip
        ]

    else:
        return False

    try:
        respuesta_ping = subprocess.run(
            comando_ping,
            capture_output=True,
            text=True,
            errors="replace",
            timeout=3
        )

        if respuesta_ping.returncode != 0:
            return False

        if sistema == "Windows":
            return "TTL=" in respuesta_ping.stdout.upper()

        return True

    except (OSError, subprocess.SubprocessError, UnicodeError, ValueError):
        return False


# Función principal que controla los argumentos.
def main():
    parser = argparse.ArgumentParser(
        description="Herramienta para comprobar direcciones de red.",
        allow_abbrev=False
    )

    parser.add_argument(
        "-ip",
        metavar="DIRECCION",
        help="Dirección IPv4 que se desea comprobar."
    )

    parser.add_argument(
        "-mac",
        action="store_true",
        help="Muestra la dirección MAC de la tarjeta activa."
    )

    parser.add_argument(
        "-ping",
        action="store_true",
        help="Comprueba si una dirección IP responde al ping."
    )

    argumentos = sys.argv[1:]

    # Si no se introduce nada, muestra la ayuda.
    if not argumentos:
        parser.print_help()
        return 0

    # Comprueba que no se repitan los modificadores.
    for modificador in ("-ip", "-mac", "-ping"):

        if argumentos.count(modificador) > 1:
            print(f"[ERROR] No puedes repetir {modificador}.")
            return 2

    # Comprueba que -ping esté en la posición correcta.
    if "-ping" in argumentos:

        if argumentos[0] != "-ping":
            print(
                "[ERROR] El modificador -ping debe ser el primer argumento: "
                "python redtool.py -ping -ip DIRECCION"
            )
            return 2

        if (
            len(argumentos) < 3
            or argumentos[1] != "-ip"
            or argumentos[2].startswith("-")
        ):
            print("[ERROR] El modificador -ping debe ir seguido de -ip DIRECCION.")
            return 2

    args = parser.parse_args()

    codigo_salida = 0

    # Comprueba la IP y realiza el ping si se ha solicitado.
    if args.ip is not None:

        valida, motivo = validar_ip(args.ip)

        if not valida:
            print(f"[ERROR] La IP {args.ip} no es válida: {motivo}.")
            codigo_salida = 1

        else:
            print(f"[OK] La IP {args.ip} es válida.")

            if args.ping:

                if comprobar_host(args.ip):
                    print(
                        f"[OK] La máquina {args.ip} está presente en la red "
                        "(responde al ping)."
                    )

                else:
                    print(
                        f"[ERROR] La máquina {args.ip} no responde: "
                        "no está presente en la red o bloquea el ping."
                    )
                    codigo_salida = 3

    # Busca y muestra la tarjeta de red y su MAC.
    if args.mac:

        interfaz, mac = obtener_mac()

        if interfaz is None:
            print("[ERROR] No se ha encontrado ninguna tarjeta activa.")

            if codigo_salida == 0:
                codigo_salida = 1

        else:
            print(f"Interfaz activa: {interfaz}")
            print(f"MAC: {mac}")

    return codigo_salida


if __name__ == "__main__":
    sys.exit(main())
