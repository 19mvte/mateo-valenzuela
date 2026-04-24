print("Bienvenido a FoodBad")

nombre = input("Ingrese su nombre: ")

print("Seleccione un Combo: ")
print("1- Big Gloton (Normal $6500 / XL $8900): ")
print("2- Tocomples Full (Normal $3000 / XL $4500): ")
print("3- Fajitas Taliban (Normal $2400 / XL $3200): ")
print("4- Papas US Love (Normal $1450 / XL $2400): ")

combo = int(input("Ingrese opcion del (1-4): "))
formato = input("Formato (Normal / XL): ")

if combo == 1:
    if formato == "Normal":
        precio = 6500
    elif formato == "XL":
        precio = 8900
elif combo == 2:
    if formato == "Normal":
        precio = 3000
    elif formato == "XL":
        precio = 4500
elif combo == 3:
    if formato == "Normal":
        precio = 2400
    elif formato == "XL":
        precio = 3200
elif combo == 4:
    if formato == "Normal":
        precio = 1450
    elif formato == "XL":
        precio = 2400
        
bebida_op = input("Desea agregar bebida (si/no): ")
if bebida_op == "si" :
    print ("Bebidas: ")
    print("1- Normal ($1200)")
    print("2- Grande ($2300)")
    print("3- XL ($3200)")
    
    tipo_bebidas = int(input("Seleccione bebida (1-3): "))
    if tipo_bebidas == 1:
        bebida = 1200
    elif tipo_bebidas == 2:
        precio = 2300
    elif tipo_bebidas == 3:
        precio = 3200
        
        precio = precio + bebida_op
        
elif bebida_op == "no":
    bebida = 0
    
iva = precio * 0.19
total = precio + iva 
print("-"  * 45)
print("Total productos", precio )
print("total de iva", iva )
print("-"  * 45)
print("total a pagar", total)

