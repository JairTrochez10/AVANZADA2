import os
from ftplib import FTP

# CONFIGURACION DE TU ENTORNO
SERVIDOR_IP = "11.11.1.214"
USUARIO = "ftpuser"
CONTRASENA = "123"  # <-- Asegurate de que sea la contraseña actual de tu server

# Ruta automatica al Escritorio de tu Windows para subir/bajar archivos
ESCRITORIO = os.path.join(os.path.expanduser("~"), "Desktop")


def conectar_ftp():
    try:
        ftp = FTP(SERVIDOR_IP)
        ftp.login(user=USUARIO, passwd=CONTRASENA)
        ftp.set_pasv(True)
        return ftp
    except Exception as e:
        print(f"Error al conectar con el servidor: {e}")
        return None


def mostrar_menu():
    print("\n" + "=" * 30)
    print("      MENU PRINCIPAL FTP")
    print("=" * 30)
    print("1. Enlistar archivos del servidor")
    print("2. Descargar archivo")
    print("3. Subir archivo")
    print("4. Salir")
    print("=" * 30)


while True:
    mostrar_menu()
    opcion = input("Seleccione una opcion (1-4): ")

    if opcion == "1":
        print("\n--- Enlistando archivos en el servidor ---")
        ftp = conectar_ftp()
        if ftp:
            try:
                ftp.retrlines("LIST")
                ftp.quit()
            except Exception as e:
                print(f"Error al enlistar: {e}")

    elif opcion == "2":
        archivo_remoto = input(
            "\nEscriba el nombre del archivo a descargar (ej: archivoSexi.txt): "
        )
        ruta_destino = os.path.join(ESCRITORIO, archivo_remoto)

        print(f"Descargando {archivo_remoto}...")
        ftp = conectar_ftp()
        if ftp:
            try:
                with open(ruta_destino, "wb") as archivo_local:
                    ftp.retrbinary(f"RETR {archivo_remoto}", archivo_local.write)
                print(f"Exito! Archivo guardado en el Escritorio: {ruta_destino}")
                ftp.quit()
            except Exception as e:
                print(f"Error al descargar: {e}")

    elif opcion == "3":
        archivo_local_nombre = input(
            "\nEscriba el nombre del archivo que esta en su Escritorio para subir: "
        )
        ruta_origen = os.path.join(ESCRITORIO, archivo_local_nombre)

        if not os.path.exists(ruta_origen):
            print(
                f"Error: El archivo '{archivo_local_nombre}' no existe en tu Escritorio de Windows."
            )
            print("Crea un archivo de texto en tu escritorio antes de intentar subirlo.")
            continue

        print(f"Subiendo {archivo_local_nombre} al servidor...")
        ftp = conectar_ftp()
        if ftp:
            try:
                with open(ruta_origen, "rb") as archivo_local:
                    ftp.storbinary(f"STOR {archivo_local_nombre}", archivo_local)
                print("Exito! Archivo subido correctamente al servidor.")
                ftp.quit()
            except Exception as e:
                print(f"Error al subir: {e}")

    elif opcion == "4":
        print("\nSaliendo del programa. Adios!")
        break

    else:
        print("\nOpcion no valida. Por favor intente de nuevo.")