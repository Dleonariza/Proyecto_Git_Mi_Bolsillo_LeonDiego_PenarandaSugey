from Modules import datos

def listar_gastos():
    gastos = datos.cargar_datos()["gastos"]
    if not gastos:
        print("No hay gastos registrados")
    numero = 1
    for gasto in gastos: 
        print(f"{numero}. Descripción: {gasto["descripcion"]} | Categoría: {gasto["categoria"]} | Valor: {gasto["valor"]}\n")
        numero += 1