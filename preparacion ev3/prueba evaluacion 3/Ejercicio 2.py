total_asientos = 100
asientos_disponibles = 100
asientos_reservados = 0
cantidad_reservas = 0
print("¡Bienvenido al sistema de gestión de asientos de la Sala de Conferencias!")
while True:
    print("--- MENU PRINCIPAL ---\n1.-Asientos disponibles\n2.-Reservar asientos\n3.-Liberar asientos\n4.-Historial de reservas\n5.-Salir")
    op = int(input("Ingrese la opción: "))
    if op == 1:
        print(f"Asientos disponibles: {asientos_disponibles}")
    elif op == 2:
        print("¿Cuantos asientos desea reservar?")
        while True:
            if asientos_disponibles == 0:
                print("No quedan asientos disponibles")
                break
            else:    
                print(f"Asientos disponibles: {asientos_disponibles}")
                reserva = int(input("Ingrese la cantidad deseada: "))
                if reserva <= 0:
                    print("La cantidad ingresada no es valida, intentelo nuevamente")
                elif reserva > 100:
                    print("No puede superar la capacidad total de asientos, intentelo nuevamente ingresando una cantidad que no supere el total de asientos disponibles")
                else:
                    print(f"Se han reservado una cantidad de {reserva} asientos, muchas gracias por su reserva.")
                    asientos_disponibles -= reserva
                    asientos_reservados += reserva
                    cantidad_reservas += 1
                    break
    elif op == 3:
        while True:
            try:
                print(f"Asientos reservados: {asientos_reservados}")
                liberar = int(input("¿Cuantos asientos desea liberar?: "))
                if liberar > asientos_reservados:
                    print("La cantidad ingresada supera el total de asientos reservados, ingrese una cantidad valida")
                elif liberar > 100:
                    print("La cantidad ingresada supera el total de asientos de la sala, por favor ingrese una cantidad valida.")
                elif liberar <= 0:
                    print("la cantidad ingresada no es valida, intentelo nuevamente")
                else:
                    print(f"Se han liberado {liberar} asientos")
                    asientos_reservados -= liberar
                    asientos_disponibles += liberar
                    cantidad_reservas -= 1
                    print(f"Ahora quedan {asientos_reservados} reservados.")
                    break
            except ValueError:
                print("El dato ingresado no es valido, intentelo nuevamente desde el comienzo.")
    elif op == 4:
        print(f"Historial de reservas\nCantidad de reservas realizadas: {cantidad_reservas}")
    elif op == 5:
        print("Gracias por utilizar nuestro software, hasta la próxima.")
        break
    else:
        print("La opción ingresada no es valida, ingrese una especificada en el menu")


