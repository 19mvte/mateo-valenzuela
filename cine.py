print ("Bienvenido al Cine.XxX")

usuario = input("Ingrese el Nombre de Usuario: ")
contraseña = input("Ingrese la contraseña: ")

publico = input("Indique el tipo de publico (Normal, Estudiante, Adulto Mayor): ")
sala = input("Tipo de Sala (Normal, 3D, 4DX): ")
cantidad_entradas = int(input("Cantidad de entradas que desea comprar: "))

if publico == "normal" :
    if sala == "normal":
        precio = 5600
    elif sala =="3D":
        precio = 7800
    elif sala == "4DX" :
        precio = 12000
elif publico == "estudiante" :
    if sala == "normal":
        precio = 3.400
    elif sala =="3D":
        precio = 4800
    elif sala == "4DX" :
        precio = 7000
elif publico == "adulto mayor" :
    if sala == "normal":
        precio = 2500
    elif sala =="3D":
        precio = 3500
    elif sala == "4DX" :
        precio = 4800
subtotal = precio * cantidad_entradas
iva = subtotal*0.19
total = subtotal + iva

print("-"  * 45)
print("Sub Total es ", subtotal)
print("Su IVA es de", iva) 
print("-"  * 45)
print("Total:", total)

