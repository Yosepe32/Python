Result = ()
descuento_cliente = 0
monto = 0
monto_original = 0
monto_desc = 0
monto_desc1 = 0
monto_final = 0
print("SUPERMERCADO ATRAVESADO")
while True:
    nom = str(input("Ingrese su nombre: "))
    if nom != "":
        tc = str(input("Ingrese su tipo de cliente (normal, frecuente, premium): "))
        if tc == "normal" or tc == "frecuente" or tc == "premium": 
            monto = int(input("Ingrese el valor del monto: "))
            if monto > 0:
                monto_original = monto
                break
    else:
        print("Hubo algun error, reintentelo")
try:
    if monto < 20000:
        monto = monto
        if  tc == "premium":
            si = 1
            descuento = 0.05
            monto_des = monto * descuento
            monto_final = monto - monto_des 
        else:
            print("No aplica para ningun descuento")
    elif  20000 <= monto <= 49999:
        si = 1
        descuento = 0.08
        monto_des = monto * descuento
        monto_desc = monto - monto_des
        monto_final = monto_desc
        if  tc == "premium":
            si = 1
            descuento1 = 0.05
            monto_desc1 = monto_desc * descuento1
            monto_final = monto_desc - monto_desc1 
        elif tc == "frecuente" and monto >= 30000:
            si = 1
            descuento1 = 0.03
            monto_desc1 = monto_desc * descuento1
            monto_final = monto_final - monto_desc1
    elif monto > 50000:
        si = 1
        descuento = 0.15
        monto_des = monto * descuento
        monto_desc = monto - monto_des
        monto_final = monto_desc
        if  tc == "premium":
            si = 1
            descuento1 = 0.05
            monto_desc1 = monto_desc * descuento1
            monto_final = monto_desc - monto_desc1 
        elif tc == "frecuente" and monto >= 30000:
            si = 1
            descuento1 = 0.03
            monto_desc1 = monto_desc * descuento1
            monto_final = monto_final - monto_desc1
except ValueError or ZeroDivisionError:
    print("Reintententelo")
    
print(f"Nombre: {nom}\nTipo de cliente: {tc}\nMonto Original: {monto}")
if si == 1:
    print(f"Monto Final: {round(monto_final)}")