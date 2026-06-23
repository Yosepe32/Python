profesor_titular = 0
profesor_asociado = 0
print("Registro de Profesores")
while True:
    cantidad_profesores = int(input("Ingrese la cantidad de profesores que desea ingresar: "))
    if cantidad_profesores <= 0:
        print("¡Cantidad inválida! Ingresa un entero positivo para continuar.")
    else:
        cantidad_profesores_original = cantidad_profesores
        break
while cantidad_profesores > 0:
    codigo_docente = str(input("Cree un codigo para el docente (este no debe incluir espacios): "))
    if codigo_docente == " ":
        print("el codigo no debe tener espacios")
    else:
        cantidad_profesores -= 1
while cantidad_profesores_original > 0:
    hora_catedra = int(input("Ingrese la cantidad de horas catedra del profesor: "))
    if hora_catedra <= 0:
        print("ingrese una cantidad de horas validas.")
    elif hora_catedra >= 60:
        profesor_titular += 1
        cantidad_profesores_original -= 1
    elif 0 < hora_catedra < 60:
        profesor_asociado += 1
        cantidad_profesores_original -= 1
print(f"La universidad cuenta con {profesor_titular} profesores titulares y {profesor_asociado} profesor asociados")

        
