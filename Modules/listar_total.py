from Modules import datos 

def listar_total():
    gastos = datos.cargar_datos()["gastos"]
    if not gastos:
        print("No hay gastos registrados.")
        return 0,0

    cantidad_gastos = len(gastos)
    total = 0 
    
    for gasto in gastos:
        total += float(gasto["Valor"])
    return cantidad_gastos, total