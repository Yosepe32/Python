#Un docente necesita registrar la asistencia de un curso y calcular el porcentaje de presencia.
#Requerimientos
#10. Solicitar la cantidad de estudiantes del curso.
#11. Por cada estudiante, solicitar nombre y estado de asistencia: P para presente, A para ausente, J para
#justificado.
#12. Contar presentes, ausentes y justificados.
#13. Calcular el porcentaje de asistencia considerando presentes + justificados como asistencia válida.
#14. Si el porcentaje es mayor o igual a 75%, mostrar “Curso con asistencia aceptable”.
#15. Si es menor a 75%, mostrar “Curso con asistencia crítica”.
#16. Validar opciones inválidas y no contarlas como asistencia.
#17. Mostrar reporte final con totales y porcentaje.
#Conceptos obligatorios
#• for
# contadores
#• condicionales
#• strings

estudiante_list = []
asistencia_list = []
A : int =(0)
P : int = (0)
total = (0)
ingresos = int(input("Ingrese la cantidad de estudiantes: "))
for i in range(ingresos):
    estudiantes = str(input("Ingrese su nombre: "))
    estudiante_list.append(estudiantes)
    asistencia = str(input("Ingrese su estado de asistencia (P para presenta, A para ausente, J para justificado): "))
    asistencia_list.append(asistencia)
    if "A" in asistencia_list:
        A += 1
        total +=1
    elif asistencia == "P":
        P += 1
        total +=1
    elif asistencia == "J":
        P += 1
        total +=1    
    else:
        print("Opción no valida")
        break
if P == 0 or A == 0:
    print("Datos ingresados no validos, por favor reintentelo ingresando datos validos. Cerrando sesión...")
elif P > 0 or A > 1:
    porcentaje_asistencia = (P/total)*100
    if porcentaje_asistencia >= 75:
        print(f"Curso con asistencia aceptable")
    else: 
        print("Curso con asistencia crítica")
    for j in range(len(estudiante_list)):
        print(f"Nombre :{estudiante_list[j]}")
        print(f"Asistencia: {asistencia_list[j]}")
        