def ejerclase():
	while True:
		import os
		os.system("cls")
		print("\n--- EJERCICIOS EN CLASE ---")
		print("1. Ejercicio 1 Basico")
		print("2. Promedio de 4 notas")
		print("3. Ciclos for")
		print("4. Arreglo de calificaciones")
		print("5. Factorial")
		print("-1. Volver")

		opcion = int(input("Seleccione una opcion: "))

		if opcion == 1:
			while True:
				print("\n--- Ejercicio 1 Basico ---")
				z = None

				if z:
					print("Verdadero")
				else:
					print("Falso")

				print(type(z))
				
				print("1.Repetir")
				print("-1.Volver")
				op = int(input("Opcion: "))
				if op == -1:
					break
				
		elif opcion == 2:
			while True:
				print("\n--- Promedio de 4 notas ---")

				n1 = float(input("Nota 1: "))
				n2 = float(input("Nota 2: "))
				n3 = float(input("Nota 3: "))
				n4 = float(input("Nota 4: "))

				prom = (n1+n2+n3+n4)/4
				print("Promedio:", prom)
				
				print("1.Repetir")
				print("-1.Volver")
				op = int(input("Opcion: "))
				if op == -1:
					break
				
		elif opcion == 3:
			while True:
				print("\n--- Ciclos For ---")

				for i in range(1, 6):
					print("Numero:", i)

				num = int(input("Ingrese un numero para contar pares: "))
				for i in range(1, num+1):
					if i % 2 == 0:
						print(i)
						
				print("1.Repetir")
				print("-1.Volver")
				op = int(input("Opcion: "))
				if op == -1:
					break
				
		elif opcion == 4:
			while True:
				print("\n--- Calificaciones ---")

				c = []

				for i in range(4):
					n = float(input(f"Nota {i+1}: "))
					c.append(n)

				prom = sum(c)/len(c)

				if prom >= 70:
					print("Aprobado")
				else:
					print("Reprobado")

				print("Promedio:", prom)
				
				print("1.Repetir")
				print("-1.Volver")
				op = int(input("Opcion: "))
				if op == -1:
					break

		elif opcion == 5:
			while True:
				print("\n--- Factorial ---")

				n = int(input("Numero: "))

				f = 1
				for i in range(1, n+1):
					f *= i

				print("Factorial:", f)

				print("1.Repetir")
				print("-1.Volver")
				op = int(input("Opcion: "))
				if op == -1:
					break

		elif opcion == -1:
			break

		else:
			print("Opcion invalida")

def ejerpropuestos():
	while True:
		import os
		os.system("cls")
		print("\n--- EJERCICIOS PROPUESTOS ---")
		print("1. Suma de 3 numeros")
		print("2. Mayor de 3 numeros")
		print("3. Par o impar")
		print("4. Tabla de multiplicar")
		print("5. Contador de digitos")
		print("6. Invertir numero")
		print("7. Numero primo")
		print("8. Area de figuras")
		print("9. Conversor de temperatura")
		print("10. Menu de operaciones")
		print("-1. Volver")

		opcion = int(input("Seleccione una opcion: "))

		# 1
		if opcion == 1:
			while True:
				print("\n--- Suma de 3 numeros ---")
				a = int(input("A: "))
				b = int(input("B: "))
				c = int(input("C: "))
				print("Suma:", a+b+c)
				
				print("1.Repetir")
				print("-1.Volver")
				op = int(input("Opcion: "))
				if op == -1:
					break   

		# 2
		elif opcion == 2:
			while True:
				print("\n--- Mayor de 3 numeros ---")
				a = int(input("A: "))
				b = int(input("B: "))
				c = int(input("C: "))

				print("Mayor:", max(a,b,c))

				print("1.Repetir")
				print("-1.Volver")
				op = int(input("Opcion: "))
				if op == -1:
					break

		# 3
		elif opcion == 3:
			while True:
				print("\n--- Par o impar ---")
				n = int(input("Numero: "))

				if n % 2 == 0:
					print("Par")
				else:
					print("Impar")

				print("1.Repetir")
				print("-1.Volver")
				op = int(input("Opcion: "))
				if op == -1:
					break

		# 4
		elif opcion == 4:
			while True:
				print("\n--- Tabla de multiplicar ---")
				n = int(input("Numero: "))

				for i in range(1, 11):
					print(n, "x", i, "=", n*i)

				print("1.Repetir")
				print("-1.Volver")
				op = int(input("Opcion: "))
				if op == -1:
					break

		# 5
		elif opcion == 5:
			while True:
				print("\n--- Contador de digitos ---")
				n = input("Numero: ")
				print("Digitos:", len(n))

				print("1.Repetir")
				print("-1.Volver")
				op = int(input("Opcion: "))
				if op == -1:
					break

		# 6
		elif opcion == 6:
			while True:
				print("\n--- Invertir numero ---")
				n = input("Numero: ")
				print("Invertido:", n[::-1])

				print("1.Repetir")
				print("-1.Volver")
				op = int(input("Opcion: "))
				if op   == -1:
					break

		# 7
		elif opcion == 7:
			while True:
				print("\n--- Numero primo ---")
				n = int(input("Numero: "))

				if n < 2:
					print("No primo")
				else:
					primo = True
					for i in range(2, n):
						if n % i == 0:
							primo = False

					print("Primo" if primo else "No primo")

				print("1.Repetir")
				print("-1.Volver")
				op = int(input("Opcion: "))
				if op == -1:
					break

		# 8
		elif opcion == 8:
			while True:
				print("\n--- Area de figuras ---")
				print("1. Cuadrado")
				print("2. Circulo")

				op = int(input("Opcion: "))

				if op == 1:
					l = int(input("Lado: "))
					print("Area:", l*l)

				elif op == 2:
					r = float(input("Radio: "))
					print("Area:", 3.14*r*r)

				print("1.Repetir")
				print("-1.Volver")
				op = int(input("Opcion: "))
				if op == -1:
					break

		# 9
		elif opcion == 9:
			while True:
				print("\n--- Temperatura ---")
				c = float(input("Celsius: "))
				f = (c*9/5)+32
				print("Fahrenheit:", f)

				print("1.Repetir")
				print("-1.Volver")
				op = int(input("Opcion: "))
				if op == -1:
					break

		# 10
		elif opcion == 10:
			while True:
				print("\n--- Operaciones ---")
				a = int(input("A: "))
				b = int(input("B: "))

				print("1 suma 2 resta 3 multi 4 division")
				op = int(input("Opcion: "))

				if op == 1:
					print(a+b)
				elif op == 2:
					print(a-b)
				elif op == 3:
					print(a*b)
				elif op == 4:
					print(a/b)

				print("1.Repetir")
				print("-1.Volver")
				op = int(input("Opcion: "))
				if op == -1:
					break


		elif opcion == -1:
			break

		else:
			print("Opcion invalida")

while True:
	import os
	os.system("cls")
	print("\n====== MENU PRINCIPAL ======")
	print("1. Ejercicios en clase")
	print("2. Ejercicios propuestos")
	print("-1. Salir")

	opcion = int(input("Seleccione una opcion: "))

	if opcion == 1:
		ejerclase()

	elif opcion == 2:
		ejerpropuestos()

	elif opcion == -1:
		print("Programa finalizado")
		break

	else:
		print("Opcion invalida")