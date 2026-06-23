i = 3
intentos : bool = (i != 0)
usuarios = ["admin", "duoc2026"]
contraseñas = ["jose", "estudiante2026"]
while intentos: 
    intentos : bool = (i != 0)
    sesión = str(input("Ingrese el nombre de usuario: "))
    if sesión == usuarios[0] or sesión == usuarios[1]:
        contra = str(input("Ingrese la contraseña del usuario: "))
        if sesión == usuarios[0] and contra == contraseñas[0] or sesión == usuarios[1] and contra == contraseñas[1]:
            print(f"Acceso condedido")
            break    
        else:
            i-=1
            print(f"Contraseña incorrecta, le quedan {i} intentos")
    else: 
        i -= 1
        print(f"reintentelo, le quedan {i} intentos")