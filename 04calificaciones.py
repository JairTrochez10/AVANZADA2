#crear un arreglo de 4 calificaciones, calcular el promedio y mostrarlo 

calificaciones = [0,0,0,0]

for i in range(4):
    calificaciones[i]=float(input(f"Ingrese la calificación {i+1}: "))
    if calificaciones[i]<=0 or calificaciones[i]>100:
        print("Calificación inválida, debe estar entre 0 y 100")
        calificaciones[i] = float(input(f"Ingrese la calificación {i+1} nuevamente: "))

promedio = sum(calificaciones) / len(calificaciones)
print(f"El promedio es: {promedio}")