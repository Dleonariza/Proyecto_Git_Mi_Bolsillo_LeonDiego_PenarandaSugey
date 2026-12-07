from Modules import datos

def pedir_valor(etiqueta:str):
    while True:
        try:
            valor = int(input(etiqueta))
        except ValueError:
            print("El valor debe ser un número.")
            continue

        if valor <= 0:
            print("El valor debe ser mayor que cero.")
            continue

        return valor

def pedir_texto(etiqueta:str):
    while True:
        dato = input(etiqueta).strip()

        if dato.replace(" ", "").isalpha():
            return dato

        print("Debe ser texto.")

def registrar_gasto():
    gastos_json = datos.cargar_datos()
    gastos = gastos_json["gastos"]

    descripcion = pedir_texto("Descripción: ")
    categoria = pedir_texto("Categoría: ")
    valor = pedir_valor("valor: ")

    gasto = {
        "descripcion" : descripcion,
        "categoria" : categoria,
        "valor" : valor
    }

    gastos.append(gasto)
    datos.guardar_datos(gastos_json)
    print(f"Gasto {descripcion} registrado correctamente.")
    input("Presione Enter para continuar...")