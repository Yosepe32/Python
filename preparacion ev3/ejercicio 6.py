iva = 0.19
productos = []
total = 0
cantidad_total = 0
vendidos = int(input("Ingrese la cantidad de productos vendidos: "))
for i in range(vendidos):
    nom = str(input("ingrese el nombre del producto: "))
    productos.append(nom)
    while True:
        precio = int(input("ingrese el precio del producto: "))
        if precio > 0:
            total += precio
            break
        else:
            print("ingrese el precio nuevamente")
    while True:   
        cantidad = int(input("ingrese la cantidad del producto: "))
        if cantidad > 0:
            cantidad_total += cantidad
            break
        else:
            print("ingrese la cantidad nuevamente")
total_sub = total
if total_sub > 100000:
    result = True
    descuento = total * 0.1
    total_sub = total - descuento
else: 
    result = False            
aumento = total_sub * 0.19
total_con_iva = total_sub + aumento
print(f"BOLETA\nsubtotal: {round(total_sub)}")
print(f"descuento: {round(descuento)}" if result == True else f"descuento: 0%")
print(f"IVA: {round(aumento)}\ntotal final: {round(total_con_iva)}")    
