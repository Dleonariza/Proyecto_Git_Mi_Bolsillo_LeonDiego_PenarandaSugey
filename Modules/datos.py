import json

ruta = "gastos.json"

def inicializar_archivo():
    try:
        with open(ruta, "x", encoding="utf-8") as archivo:
            json.dump({"gastos": []}, archivo, indent=4, ensure_ascii=False)
    except FileExistsError:
        pass

def cargar_datos():
    try:
        with open(ruta, "r", encoding = "utf-8") as archivo:
            datos = json.load(archivo)
            return datos
    except FileNotFoundError:
        print("El archivo no se encontró.")
        return {
            "gastos": []
        }
    
def guardar_datos(datos:dict):
    try:
        with open(ruta, "w", encoding = "utf-8") as archivo:
            json.dump(datos, archivo, indent=4, ensure_ascii=False)
    except Exception as e:
        print(f"Ocurrió un error al guardar los datos: {e}")