"""n docente necesita calcular el promedio de un estudiante considerando varias evaluaciones.
Requerimientos
33. Solicitar nombre del estudiante y cantidad de evaluaciones.
34. Usar for para ingresar cada nota.
35. Cada nota debe estar entre 1.0 y 7.0.
36. Si una nota es inválida, debe volver a solicitarse hasta que sea correcta.
37. Calcular promedio, nota mayor y nota menor.
38. Si el promedio es mayor o igual a 4.0, mostrar “Aprobado”; en caso contrario, “Reprobado”.
39. Mostrar un reporte académico final con todos los resultados.
Conceptos obligatorios
• for
• while
• validación
• float
• promedio
Archivo sugerido: ejercicio_5.py"""
total_notas = []
suma_de_notas = 0
while True:
    nom = str(input("Ingrese su nombre: "))
    if nom != "":
        break
    else:
        print("Ingrese nuevamente su nombre")
while True:
    cantidad_evaluaciones = int(input("Ingrese la cantidad de evaluaciones: "))
    if cantidad_evaluaciones > 0:
        break
    else:
        print("Ingrese una cantidad de evaluaciones valida")
for i in range(cantidad_evaluaciones):
    Nota = float(input(f"Ingrese la Nota {i +1}°: "))
    if 1 <= Nota < 7:
        suma_de_notas += Nota
        total_notas.append(Nota)
    else:
        print("La nota ingresada no es valida, no sera tomada en cuenta.")
Prom = suma_de_notas/cantidad_evaluaciones
result : bool = (Prom >= 4.0)
print(f"Nombre: {nom}\nNotas: {total_notas}\nCantidad de evaluaciones: {cantidad_evaluaciones}\nPromedio: {Prom}\nAprobado" if result == True else "Reprobado")
    
        
    
