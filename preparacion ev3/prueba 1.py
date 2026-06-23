"""Requerimientos
1. Solicitar nombre del cliente, tipo de cliente y monto de compra.
2. Los tipos de cliente válidos son: normal, frecuente y premium.
3. Si el monto es menor a $20.000, no aplica descuento.
4. Si el monto está entre $20.000 y $49.999, aplicar 8% de descuento.
5. Si el monto es $50.000 o más, aplicar 15% de descuento.
6. Si el cliente es premium, aplicar 5% adicional.
7. Si el cliente es frecuente y el monto es mayor o igual a $30.000, aplicar 3% adicional.
8. Validar que el monto no sea negativo.
9. Mostrar cliente, tipo de cliente, monto original, porcentaje de descuento y total final.
Conceptos obligatorios
• if / elif / else
• and / or
• try-except
• operaciones con porcentajes"""
descuento : int = 0
while True:
    try:
        nom = str(input("Ingrese su nombre: "))
        if nom != "":
            while True:
                tc = str(input("Ingrese su tipo de cliente: "))
                if tc == "normal" or tc == "frecuente" or tc == "premium":
                    break
                else:
                    print("Ingrese nuevamente el tipo de cliente")
            while True:
                monto = int(input("Ingrese el monto de la compra: "))
                if monto > 0:
                    break
                else:
                    print("Ingrese nuevamente el monto")
            break
        else:
            print("Reingrese el nombre")
    except ValueError:
        print("El tipo de dato ingresado no es valido, volviendo al inicio.")
    
monto_original = monto
if tc == "premium":
    if monto < 20000:
        descuento_total = 0.05
    elif 20000 <= monto < 49999: 
        descuento_1 = 0.08 #descuento de monto de compra
        descuento_2 = 0.05 #descuento tipo de cliente
        descuento_total = descuento_1 + descuento_2        
    elif monto >= 50000:
        descuento_1 = 0.15
        descuento_2 = 0.05
        descuento_total = descuento_1 + descuento_2
elif tc == "normal" and monto < 20000:
    descuento = 0
elif tc == "frecuente" and monto >= 30000:
    descuento_1 = 0.03 #descuento combinado entre monto y tc
    if monto >= 50000:
        descuento_2 = 0.15 #descuento monto de compra
        descuento_total = descuento_1 + descuento_2
    elif 30000 <= monto < 49999:
        descuento_2 = 0.08 #descuento monto de compra
        descuento_total = descuento_1 + descuento_2

resta_descuento = monto * descuento_total
monto_descuento_apply = monto - resta_descuento
#9. Mostrar cliente, tipo de cliente, monto original, porcentaje de descuento y total final.
print(f"Cliente: {nom}\nTipo de cliente: {tc}\nMonto origina: {monto_original}\nDescuento: {round(descuento_total * 100)}%\nTotal final: {round(monto_descuento_apply)}")        