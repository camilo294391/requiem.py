import estado
import inventario
from mapa import mapa

def procesar_movimiento(comando_jugador):
    ubicacion_actual = estado.obtener("ubicacion")

    if comando_jugador == "arriba":
        if ubicacion_actual == "subterraneo":
            print("Subes las escaleras de piedra de regreso al hall...")
            estado.actualizar("ubicacion", "hall")
        elif ubicacion_actual in mapa and "arriba" in mapa[ubicacion_actual]:
            estado.actualizar("ubicacion", mapa[ubicacion_actual]["arriba"])
        else:
            print("No puedes subir por aquí.")

    elif comando_jugador == "abajo":
        if ubicacion_actual == "hall" and not estado.obtener("estatua_movida"):
            print("La estatua bloquea el acceso al subterráneo.")
        elif ubicacion_actual in mapa and "abajo" in mapa[ubicacion_actual]:
            estado.actualizar("ubicacion", mapa[ubicacion_actual]["abajo"])
        else:
            print("No puedes bajar por aquí.")

    elif comando_jugador in ["norte", "este", "oeste"]:
        if comando_jugador in mapa.get(ubicacion_actual, {}):
            nueva_sala = mapa[ubicacion_actual][comando_jugador]
            estado.actualizar("ubicacion", nueva_sala)
            print(f"Te mueves hacia el {comando_jugador}.")
        else:
            print(f"No hay paso hacia el {comando_jugador}.")

    elif comando_jugador == "sur":
        if ubicacion_actual == "hall":
            if inventario.tiene_objeto("llave de picas"):
                print("Metes la llave de picas en la cerradura. ¡Clic! La enorme puerta se abre hacia el exterior...")
                estado.actualizar("ubicacion", "calles_frente")
            else:
                print("Empujas la puerta, pero está cerrada con llave. Tiene grabada una pica.")
        elif "sur" in mapa.get(ubicacion_actual, {}):
            estado.actualizar("ubicacion", mapa[ubicacion_actual]["sur"])
            print("Te mueves hacia el sur.")
        else:
            print("No puedes ir por ahí.")

    elif comando_jugador == "subterraneo":
        if ubicacion_actual == "hall":
            if estado.obtener("estatua_movida"):
                print("Bajas por las frías escaleras de piedra hacia la oscuridad...")
                estado.actualizar("ubicacion", "subterraneo")
            else:
                print("La enorme estatua bloquea el camino. Parece que necesita una pieza en su base para moverse...")
        else:
            print("No puedes ir por ahí.")

    elif comando_jugador == "calles":
        if ubicacion_actual == "pasillo":
            print("Empujas la pesada puerta de emergencia para salir del edificio.")
            estado.actualizar("ubicacion", "callejon_emergencia")
        elif ubicacion_actual == "subterraneo" and estado.obtener("jefe_derrotado"):
            print("Avanzas a través del agujero humeante en la pared...")
            estado.actualizar("ubicacion", "calles_alcantarilla")
        else:
            print("No hay salida hacia las calles desde aquí.")

    elif comando_jugador == "teleport pasillo":
        estado.actualizar("ubicacion", "pasillo")
        inventario.agregar_objeto("linterna")
        estado.actualizar("salud_zombie", 2)
        print("\n[MODO DEBUG]: Teletransportado al pasillo frente al zombie.")

    elif comando_jugador == "teleport final":
        estado.actualizar("ubicacion", "subterraneo")
        estado.actualizar("jefe_derrotado", False)
        print("\n[MODO DEBUG]: Teletransportado al subterráneo con lanzagranadas.")