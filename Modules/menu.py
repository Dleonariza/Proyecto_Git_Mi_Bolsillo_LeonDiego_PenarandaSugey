from Modules import registrar_gasto
from Modules import listar_total
from Modules import listar_gastos


def mostrar_menu():
    print("==========================================")
    print("  MIBOLSILLO - FONDO DE EMPLEADOS UNIDOS  ")
    print("==========================================")
    print("1. Registrar gasto")
    print("2. Listar gastos")
    print("3. Ver total gastado")
    print("4. Salir")
    print("==========================================")


def formatear_pesos(valor):
    return "$" + f"{valor:,.0f}".replace(",", ".")

def iniciar_menu():
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        match opcion:
            case "1":
                registrar_gasto.registrar_gasto()
                print("Gasto registrado correctamente.")
            case "2":
                listar_gastos.listar_gastos()
            case "3":
                cantidad, total = listar_total.listar_total()
                print(f"Gastos registrados: {cantidad}")
                print(f"Total gastado: {formatear_pesos(total)}")
            case "4":
                print("¡Hasta pronto!")
                break
            case _:
                print("Opción no válida. Intente de nuevo.")
        print()
