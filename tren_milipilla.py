usuario = (input("Ingrese Tipo de usuario, (Adulto, Estudiante, Adulto Mayor): "))
horario = (input("Horario del viaje (Normal, Punta) : "))

if usuario == "adulto":
    if horario == "normal":
        tarifa = 790
    elif horario == "punta":
        tarifa = 890 
        
elif usuario == "estudiante":
    if horario == "normal":
        tarifa = 490
    elif horario == "punta":
        tarifa = 590
        
elif usuario == "adulto mayor":
    if horario == "normal":
        tarifa = 390
    elif horario == "punta":
        tarifa = 590
print ("la tarifa a apgar es de:", tarifa)
print ("gracias por viajar con nosotros ")
