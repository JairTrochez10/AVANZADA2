#un programa que de las solucines complejas y no reales
# ax2+bx+c=0
# delta= b2-4ac
#x= -b+-raizdelta/2a

import os
os.system("cls")
print("Solucion Ecuacion Cuadratica")
a=float(input("Ingrese a:"))
b=float(input("Ingrese b:"))
c=float(input("Ingrese c:"))

if a==0:
    print("No es ecuacion Cuadratica")

des=b**2-4*a*c
if des>0:
    x1=(-b+des**0.5)/(2*a)
    x2=(-b-des**0.5)/(2*a)
    print(f"El valor de x1 es: {x1}\nEl valor de x2 es: {x2}")
if des<0:
    real=-b/(2*a)
    comple=abs(des)**0.5/(2*a)
    print(f"x={real} + {comple}i")
    print(f"x={real} - {comple}i")
