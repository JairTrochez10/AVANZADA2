from Clases.Cuadratica import *
import math
import numpy as np

print("Solucion Ecuacion Cuadratica")
z= Cuadratica(1,0,-1)
z.raices() 
respuesta =np.roots([1,0,-1])
print(respuesta)