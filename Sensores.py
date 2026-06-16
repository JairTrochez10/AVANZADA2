sen1=True
sen2=True
sen3=False
sen4=True
contador=0

for i in [sen1, sen2, sen3, sen4]:
    if i==True:
        
        print(f"Sensor {i} esta encendido: {i}")
        contador+=1
    else:
        print(f"Sensor {i} esta apagado: {i}")

print(f"Cantidad de sensores encendidos: {contador}")

if contador==0:
    print("No hay sensores")
elif contador==1:
    print("Fallo Leve")
elif contador==2:
    print("Falla Inderminada")
elif contador==3:
    print("Falle 3")
elif contador==4:
    print("Fallo Grave")