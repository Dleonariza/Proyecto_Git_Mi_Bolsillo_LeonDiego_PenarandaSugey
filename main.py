import json

from Modules import datos
from Modules import menu


def inicializar_archivo():
    try:
        with open(datos.ruta, "x", encoding="utf-8") as archivo:
            json.dump({"gastos": []}, archivo, indent=4, ensure_ascii=False)
    except FileExistsError:
        pass


if __name__ == "__main__":
    inicializar_archivo()
    menu.iniciar_menu()
