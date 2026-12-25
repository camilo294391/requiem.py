inventario = ["linterna", "pistola"]

def mostrar_inventario(TITULO, RESET):
    print(f"\n{TITULO}--- INVENtARIO ---{RESET}")
    if len(inventario) > 0:
        for item in inventario:
            print(f"- {item.capitalize()}")
    else:
        print("Tu mochila está vacía.")
    print("------------------\n")

def agregar_objeto(item):
    inventario.append(item)
    print(f"Has obtenido: {item}")

def remover_objeto(item):
    if item in inventario:
        inventario.remove(item)
    else:
        print("No tienes ningun objeto")

def tiene_objeto(item):
    return item in inventario