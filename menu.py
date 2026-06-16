def menu():
    import os
    os.system("cls")
    print("="*40)
    print("      CONVERSOR DE TEMPERATURAS")
    print("="*40)
    print("1. Grados Celsius a Grados Fahrenheit")
    print("2. Grados Celsius a Kelvin")
    print("3. Grados Celsius a Rankine")
    print("4. Grados Fahrenheit a Grados Celsius")
    print("5. Grados Fahrenheit a Kelvin")
    print("6. Grados Fahrenheit a Rankine")
    print("7. Kelvin a Grados Celsius")
    print("8. Kelvin a Grados Fahrenheit")
    print("9. Salir")
    print("="*40)

def menumostrar():
    import os
    os.system("cls")
    while True:
        menu()
        opcion = input("Seleccione una opción (1-9): ")

        if opcion == "9":
            print("\nSistema cerrado.")
            break

        if opcion in ["1", "2", "3", "4", "5", "6", "7", "8"]:
            if opcion == "1":
                while True:
                    import os
                    os.system("cls")
                    valor = float(input("Ingrese el valor de temperatura a convertir: "))
                    resultado = valor * 1.8 + 32
                    print(f"\nResultado: {valor} °C = {resultado:.2f} °F")
                    op=int(input("1.Repetir\n-1.Volver\nOpcion: "))
                    if op==-1:
                        break
                    else:
                        continue
            
            elif opcion == "2":
                while True:
                    valor = float(input("Ingrese el valor de temperatura a convertir: "))
                    resultado = valor + 273.15
                    print(f"\nResultado: {valor} °C = {resultado:.2f} K")
                    op=int(input("1.Repetir\n-1.Volver\nOpcion: "))
                    if op==-1:
                        break
                    else:
                        continue
            
            elif opcion == "3":
                while True:
                    valor = float(input("Ingrese el valor de temperatura a convertir: "))
                    resultado = (valor + 273.15) * 1.8
                    print(f"\nResultado: {valor} °C = {resultado:.2f} R")
                    op=int(input("1.Repetir\n-1.Volver\nOpcion: "))
                    if op==-1:
                        break
                    else:
                        continue
            
            elif opcion == "4":
                while True:
                    valor = float(input("Ingrese el valor de temperatura a convertir: "))
                    resultado = (valor - 32) / 1.8
                    print(f"\nResultado: {valor} °F = {resultado:.2f} °C")
                    op=int(input("1.Repetir\n-1.Volver\nOpcion: "))
                    if op==-1:
                        break
                    else:
                        continue
            
            elif opcion == "5":
                while True:
                    valor = float(input("Ingrese el valor de temperatura a convertir: "))
                    resultado = (valor + 459.67) / 1.8
                    print(f"\nResultado: {valor} °F = {resultado:.2f} K")
                    op=int(input("1.Repetir\n-1.Volver\nOpcion: "))
                    if op==-1:
                        break
                    else:
                        continue
            
            elif opcion == "6":
                while True:
                    valor = float(input("Ingrese el valor de temperatura a convertir: "))
                    resultado = valor + 459.67
                    print(f"\nResultado: {valor} °F = {resultado:.2f} R")
                    op=int(input("1.Repetir\n-1.Volver\nOpcion: "))
                    if op==-1:
                        break
                    else:
                        continue
            
            elif opcion == "7":
                while True:
                    valor = float(input("Ingrese el valor de temperatura a convertir: "))
                    resultado = valor - 273.15
                    print(f"\nResultado: {valor} K = {resultado:.2f} °C")
                    op=int(input("1.Repetir\n-1.Volver\nOpcion: "))
                    if op==-1:
                        break
                    else:
                        continue
            
            elif opcion == "8":
                while True:
                    valor = float(input("Ingrese el valor de temperatura a convertir: "))
                    resultado = (9 * valor) - 459.67
                    print(f"\nResultado: {valor} K = {resultado:.2f} °F")
                    op=int(input("1.Repetir\n-1.Volver\nOpcion: "))
                    if op==-1:
                        break
                    else:
                        continue
        else:
            print("\nOpción no válida. Por favor, elija un número del 1 al 9.")


menumostrar()
#ejercicos de clases con funciones con numpy con pandas
