from Modules import datos

def pedir_texto(etiqueta:str):
    while True:

        dato = input(etiqueta)

        if not dato.isalpha():
            print("Debe ser texto.")
        return dato

def registrar_gasto():
    gastos_json = datos.cargar_datos()
    gastos = gastos_json["gastos"]

    descripcion = pedir_texto("Descripción: ")
    categoria = pedir_texto("Categoría: ")
    valor = int(input("Valor: "))

    gasto = {
        "Descripcion" : descripcion,
        "Categoria" : categoria,
        "Valor" : valor
    }

    gastos.append(gasto)
    datos.guardar_datos(gastos_json)