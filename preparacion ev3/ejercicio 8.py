"""Una biblioteca necesita un sistema básico por consola para registrar préstamos y revisar estadísticas.
Requerimientos
56. Crear un menú con: 1) Registrar préstamo, 2) Buscar libro, 3) Ver estadísticas, 4) Salir.
FPY1101 - Actividad de preparación nivel alto | Python EA2
57. El sistema debe iniciar con 3 libros disponibles definidos en variables.
58. Al registrar préstamo, solicitar nombre del estudiante y libro solicitado.
59. Validar si el libro existe usando comparaciones de strings.
60. Si existe, aumentar contador de préstamos y mostrar préstamo registrado.
61. Si no existe, mostrar “Libro no disponible”.
62. La opción buscar libro debe indicar si el libro está disponible.
63. La opción estadísticas debe mostrar total de préstamos realizados y último libro solicitado.
64. Usar while True, if/elif/else y try-except para opciones inválidas.
Conceptos obligatorios
• menú
• while True
• strings
• contadores
• try-except
Archivo sugerido: ejercicio_8.py"""

print("Menu")
libros = ["la metamorfosis", "el caballero de la armadura oxidada", "the hound of the baskervilles"]
contador_prestamos = 0
last_book = ""
while True:
    print("1.-Registrar prestamo\n2.-Buscar libro\n3.-Ver estadisticas\n4.-Salir")
    op = int(input("Ingrese una opcion: "))
    if op == 1:
        nom = str(input("Ingrese su nombre: "))
        while True:
            libro = str(input("Ingrese el nombre del libro: "))
            if libro in libros:
                print("Prestamo registrado.")
                contador_prestamos += 1
                libros.remove(libro)
                last_book = libro
                break
            else:
                print("Libro no disponible.")          
    elif op == 2:
        for i in range(len(libros)):
            print(f"Libro: {libros[i]} (disponible)")
    elif op == 3:
        print(f"Prestamos: {contador_prestamos}\nUltimo libro: {last_book}")
    elif op == 4:
        print("Cerrando Menu...")
        break
    else:
        print("Opción ingresada no valida, intentelo nuevamente")
    