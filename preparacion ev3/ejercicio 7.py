"""Una empresa de transporte necesita clasificar pasajeros por edad y calcular la recaudación.
Requerimientos
48. Solicitar cantidad de pasajeros.
49. Por cada pasajero, solicitar nombre y edad.
50. Clasificar: niño (<12), joven (12-17), adulto (18-59), adulto mayor (60+).
51. Asignar tarifa: niño $2.000, joven $3.000, adulto $5.000, adulto mayor $2.500.
52. Contar pasajeros por categoría.
53. Acumular recaudación total.
54. Validar que la edad no sea negativa.
55. Mostrar reporte final con cantidades por categoría y total recaudado.
Conceptos obligatorios
• for
• if / elif / else
• contadores
• acumuladores
• validaciones"""
lista_nom = []
edades = []
total_niño = 0
total_joven = 0
total_adulto = 0
total_adulto_mayor = 0
total_ganancia = 0
cantidad_pasajeros = int(input("Ingrese la cantidad de pasajeros: "))
for i in range(cantidad_pasajeros):
    nom = str(input("Ingrese su nombre: "))
    lista_nom.append(nom)
    while True:
        try:
            edad = int(input("Ingrese su edad: "))
            edades.append(edad)
            if edad < 12:
                total_niño += 1
                total_ganancia += 2000
            elif 12 <= edad <= 17:
                total_joven += 1
                total_ganancia += 3000
            elif 18 <= edad <= 59:
                total_adulto += 1
                total_ganancia += 5000
            elif edad > 60:
                total_adulto_mayor += 1
                total_ganancia += 2500
            break
        except ValueError:
            print("ingrese la edad nuevamente")
print(F"TOTAL DEL DIA\nNiños: {total_niño}\nJoven: {total_joven}\nAdulto: {total_adulto}\nAdulto Mayor: {total_adulto_mayor}\nTotal ganado: {total_ganancia}")
#55. Mostrar reporte final con cantidades por categoría y total recaudado.