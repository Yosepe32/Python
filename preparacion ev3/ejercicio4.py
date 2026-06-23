#25. El saldo inicial debe ser $500.000.
#26. Mostrar un menú con: 1) Consultar saldo, 2) Depositar, 3) Retirar, 4) Ver movimientos, 5) Salir.
#27. Al depositar, validar que el monto sea mayor a 0.
#28. Al retirar, validar que el monto sea mayor a 0 y no supere el saldo disponible.
#29. Contar cuántos depósitos y retiros se han realizado.
#30. Mostrar el saldo actualizado después de cada operación.
#31. Usar try-except para controlar errores al ingresar montos.
#32. Finalizar solo cuando el usuario seleccione salir.
#Conceptos obligatorios
#• while True
#• menú
#• try-except
#• acumuladores
#• contadores
movimientos = []
saldo = 500000
while True: 
    try:
        print("MENU\n1.-Consultar saldo\n2.-Depositar\n3.-Retirar\n4.-Ver movimientos\n5.-Salir")
        op = int(input("Seleccione una opción: "))
        if op == 1:
            print(f"Su saldo es de: {saldo}")
        elif op == 2:
            print("¿Cuanto desea depositar?")
            monto = int(input("Ingrese el monto deseado: "))
            if monto > 1:
                saldo += monto
                movimientos.append(f"Deposito de: {monto}")
            elif monto <= 0:
                print("Ingrese un monto valido")
        elif op == 3:
            print("¿Cuanto desea retirar?")
            retiro = int(input("Ingrese la cantidad que desea retirar: "))
            if retiro > 0:
                saldo -= retiro
                movimientos.append(f"Retiro de: {retiro}")
                print("El retiro ha sido hecho con exito")      
            elif retiro <= 0:
                print("la cantidad ingresada no es valida, intentelo nuevamente")    
        elif op == 4:
            for movs in range(len(movimientos)):
                print(f"{movimientos[movs]}")
        elif op == 5:
            print("Cerrando programa")
            break
        else: 
            print("Opción invalida, intentelo nuevamente")
    except ValueError:
        print("ha habido un error, intentelo de nuevo por favor.")
