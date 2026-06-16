import pandas as pd
from array import array

# Arreglo
edades = array("i", [18, 19, 20, 18])

#Lista
estudiantes = ["Juan", "María", "Pedro", "Ana"]
#Diccionario
notas = {
    "Juan": 85,
    "María": 92,
    "Pedro": 78,
    "Ana": 90
}
print("Lista de estudiantes:")
print(estudiantes)

print("\nDiccionario de notas:")
print(notas)

print("\nArreglo de edades:")
print(edades)

print("\nRecorrido de datos:")
for i in range(len(estudiantes)):
    nombre = estudiantes[i]
    nota = notas[nombre]
    edad = edades[i]
    print(f"Estudiante: {nombre} | Edad: {edad} | Nota: {nota}")

print("\nAgregando un nuevo estudiante:")
estudiantes.append("Jair")
notas["Jair"] = 88
edades.append(20)

for i in range(len(estudiantes)):
    nombre = estudiantes[i]
    nota = notas[nombre]
    edad = edades[i]
    print(f"Estudiante: {nombre} | Edad: {edad} | Nota: {nota}")

pandas_df = pd.DataFrame({
    "Nota": notas.values()
})
print("\nDataFrame de notas:")
print(pandas_df)