
import argparse
import sys
import subprocess
import platform
import re


# Comprueba si una dirección IPv4 cumple todas las reglas.
def validar_ip(ip):
    octetos = ip.split(".")

    if len(octetos) != 4:
        return False, "debe tener 4 octetos separados por puntos"

    for i, octeto in enumerate(octetos, start=1):

        if octeto == "":
            return False, f"el octeto {i} está vacío"

        if not octeto.isascii() or not octeto.isdigit():
            return False, f"el octeto {i} no es un número válido"

        if len(octeto) > 1 and octeto.startswith("0"):
            return False, f"el octeto {i} tiene ceros a la izquierda"

        if int(octeto) > 255:
            return False, f"el octeto {i} está fuera del rango 0-255"

    return True, ""


# Comprueba que una dirección MAC tenga el formato correcto.
def validar_mac(mac):
    mac = mac.replace("-", ":").upper()

    if re.fullmatch(r"[0-9A-F]{2}(:[0-9A-F]{2}){5}", mac):
        return mac

    return None


# Busca la tarjeta de red activa y obtiene su dirección MAC.
def obtener_mac():
    sistema_operativo = platform.system()

    try:
        if sistema_operativo == "Windows":

            orden_sistema = [
                "powershell",
                "-NoProfile",
                "-Command",
                "Get-NetAdapter | Where-Object { $_.Status -eq 'Up' } | "
                "Select-Object -First 1 | ForEach-Object { "
                '"$($_.Name)|$($_.MacAddress)" }'
            ]

            respuesta = subprocess.run(
                orden_sistema,
                capture_output=True,
                text=True,
                timeout=5
            )

            if respuesta.returncode == 0:
                datos = respuesta.stdout.strip().split("|", 1)

                if len(datos) == 2:
                    nombre_interfaz = datos[0].strip()
                    direccion_mac = validar_mac(datos[1].strip())

                    if nombre_interfaz and direccion_mac:
                        return nombre_interfaz, direccion_mac

        elif sistema_operativo == "Linux":

            respuesta = subprocess.run(
                ["ip", "route", "show", "default"],
                capture_output=True,
                text=True,
                timeout=5
            )

            elementos = respuesta.stdout.split()

            if "dev" in elementos:
                nombre_interfaz = elementos[elementos.index("dev") + 1]

                with open(
                    f"/sys/class/net/{nombre_interfaz}/address",
                    "r"
                ) as fichero:
                    direccion_mac = validar_mac(fichero.read().strip())

                if direccion_mac:
                    return nombre_interfaz, direccion_mac

    except (OSError, subprocess.TimeoutExpired, IndexError):
        pass

    return None, None


# Comprueba si una máquina responde al ping.
def comprobar_host(direccion_ip):
    sistema_operativo = platform.system()

    if sistema_operativo == "Windows":
        orden_sistema = [
            "ping", "-n", "1", "-w", "1000", direccion_ip
        ]

    elif sistema_operativo == "Linux":
        orden_sistema = [
            "ping", "-c", "1", "-W", "1", direccion_ip
        ]

    else:
        return False

    try:
        respuesta = subprocess.run(
            orden_sistema,
            capture_output=True,
            text=True,
            timeout=3
        )

        return respuesta.returncode == 0

    except (OSError, subprocess.TimeoutExpired):
        return False


# Función principal que controla los argumentos y ejecuta el programa.
def main():
    parser = argparse.ArgumentParser(
        description="Herramienta para comprobar direcciones de red.",
        allow_abbrev=False
    )

    parser.add_argument(
        "-ip",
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

    # Guarda los argumentos originales para comprobar su orden.
    argumentos = sys.argv[1:]

    # Comprueba que no se repitan los modificadores.
    for modificador in ("-ip", "-mac", "-ping"):

        if argumentos.count(modificador) > 1:
            print(f"[ERROR] No puedes repetir {modificador}.")
            sys.exit(2)

    # Comprueba que -ping aparezca antes de -ip.
    if "-ping" in argumentos and "-ip" in argumentos:

        if argumentos.index("-ping") > argumentos.index("-ip"):
            print("[ERROR] El modificador -ping debe aparecer antes de -ip.")
            sys.exit(2)

    args = parser.parse_args()

    # Comprueba que se haya introducido algún modificador.
    if args.ip is None and not args.mac and not args.ping:
        parser.print_help()
        sys.exit(2)

    error = False

    # Comprueba si el equipo responde al ping.
    if args.ping:

        if args.ip is None:
            print("[ERROR] Debes introducir una IP con -ip.")
            error = True

        else:
            valida, motivo = validar_ip(args.ip)

            if not valida:
                print(f"[ERROR] La IP no es válida: {motivo}.")
                error = True

            elif comprobar_host(args.ip):
                print(f"[OK] El equipo {args.ip} responde al ping.")

            else:
                print(f"[ERROR] El equipo {args.ip} no responde al ping.")
                error = True

    # Comprueba la IP si no se utiliza -ping.
    elif args.ip is not None:

        valida, motivo = validar_ip(args.ip)

        if valida:
            print(f"[OK] La IP {args.ip} es válida.")

        else:
            print(f"[ERROR] La IP {args.ip} no es válida: {motivo}.")
            error = True

    # Busca y muestra la tarjeta de red y su dirección MAC.
    if args.mac:

        interfaz, mac = obtener_mac()

        if interfaz is None:
            print("[ERROR] No se ha encontrado ninguna tarjeta activa.")
            error = True

        else:
            print(f"Interfaz activa: {interfaz}")
            print(f"MAC: {mac}")

    # Devuelve un código de salida según el resultado.
    if error:
        sys.exit(1)

    sys.exit(0)


# Punto de entrada del programa.
if __name__ == "__main__":
    main()
