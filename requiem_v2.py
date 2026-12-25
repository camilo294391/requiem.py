import random
import escenarios
import inventario
import estado
import funciones
import movimiento
from mapa import mapa


TITULO = "\033[1;96m"
ALERTA = "\033[1;91m"
OBJETO = "\033[93m"
EXITO = "\033[1;92m"
RESET = "\033[0m"

def procesar_accion(comando_jugador):
    match comando_jugador:
        case "arriba" | "abajo" | "norte" | "este" | "oeste" | "sur" | "subterraneo" | "calles" | "teleport pasillo" | "teleport final":
            movimiento.procesar_movimiento(comando_jugador)

        case "ayuda":
            ubicacion = estado.obtener("ubicacion")
            salud_zombie = estado.obtener("salud_zombie")

            print(f"\n{TITULO}--- GUÍA DE SUPERVIVENCIA ---{RESET}")
            print("Sistema: salir")
            print("Movimiento: norte, sur, este, oeste, arriba, abajo")
            print("Exploración: buscar, inventario, salida")
            print("Acción: disparar, curar")

            if inventario.tiene_objeto("linterna"):
                print("Iluminación: encender linterna, apagar linterna")

            if inventario.tiene_objeto("polvora") or inventario.tiene_objeto("chatarra"):
                print("Supervivencia: fabricar munición")

            if inventario.tiene_objeto("medallon del leon"):
                print("Puzzles: colocar medallon")

            if ubicacion == "subterraneo" or (ubicacion == "pasillo" and salud_zombie > 0):
                print("Combate avanzado: esquivar")
                
            if inventario.tiene_objeto("lanzagranadas"):
                print("Armas pesadas: usar lanzagranadas")

            print("----------------------------\n")

        case "buscar":
            funciones.ejecutar_busqueda(OBJETO, ALERTA, RESET)
                        
        case "fabricar municion":
            funciones.fabricar_municion()
        
        case "encender linterna":
            funciones.encender_linterna()
        
        case "apagar linterna":
            funciones.apagar_linterna()
        
        case "usar lanzagranadas":
                    if estado.obtener("ubicacion") == "subterraneo":
                        if not estado.obtener("linterna_encendida"):
                            print("No ves absolutamente nada. Disparar a ciegas contra un monstruo es un suicidio. ¡Necesitas ver a tu objetivo!")
                        elif inventario.tiene_objeto("lanzagranadas"):                        
                            print("¡Apuntas el enorme cañón del lanzagranadas al monstruo mutado y aprietas el gatillo!")
                            print("¡BOOM! La explosión ilumina el sótano y destroza el monstruo en pedazos.")
                            print("Detrás de sus restos, ves que la explosión voló una pared, revelando una salida hacia las 'calles'.")
        
                            mapa["subterraneo"]["calles"] = "calles_alcantarilla"
                            inventario.remover_objeto("lanzagranadas")
                            estado.actualizar("jefe_derrotado", True)
                        else:
                         print("¿De qué hablas? No tienes ningún lanzagranadas.")
                         
                    else:
                        print("Es un arma demasiado destructiva para usarla aquí. Guárdala para una emergencia.")
                        
        case "disparar":
            ubicacion = estado.obtener("ubicacion")
            salud_zombie = estado.obtener("salud_zombie")
            balas = estado.obtener("balas")

            if ubicacion == "pasillo" and salud_zombie > 0:
                if balas > 0:
                    print("¡Levantas tu pistola y apuntas!")
                    estado.modificar_numero("balas", -1)
                    estado.modificar_numero("salud_zombie", -1)
                    print(f"le distes al zombie. Balas restantes: {estado.obtener('balas')}")

                    if estado.obtener("salud_zombie") <= 0:
                        print("¡El zombie se desploma sin vida!")
                    else:
                        estado.modificar_numero("salud_jugador", -1)
                        print(f"El zombie ruge y te araña violentamente. Salud actual: {estado.obtener('salud_jugador')}")
                        if estado.obtener("salud_jugador") <= 0:
                            print("Caes al suelo desangrado...")
                            estado.actualizar("juego_activo",  False)
                else:
                    print("¡Clic, clic! Tu arma está vacía. Necesitas munición.")
                    print("¡El zombie aprovecha tu error y te muerde!")
                    estado.modificar_numero("salud_jugador", -1)
                    if estado.obtener("salud_jugador") <=0:
                        print("No puedes resistir más... Fin del juego.")
                        estado.actualizar("juego_activo", False)

            elif ubicacion == "pasillo" and salud_zombie <= 0:
                print("El oficial ya está muerto. No malgastes munición.")

            elif ubicacion == "subterraneo" and not estado.obtener("jefe_derrotado"):
                if balas > 0:
                    estado.modificar_numero("balas", -1)
                    if estado.obtener("linterna_encendida"):
                        print("¡PUM! La bala impacta de lleno, pero rebota inofensivamente contra su gruesa piel mutada.")
                        print("El monstruo ruge enfurecido y se tensa, preparándose para atacar. ¡Una pistola normal no le hara nada!")
                    else:
                        print("¡PUM! Disparas a ciegas en la oscuridad. Escuchas un gruñido ensordecedor que se prepara para embestirte.")
                    print(f"Te quedan {estado.obtener('balas')} balas.")
                else:
                    print("No te quedan balas en el cargador.")

            else:
                if balas > 0:
                    estado.modificar_numero("balas", -1)
                    print(f"¡PUM! disparas tu arma. El eco resuena en la habitación. Te quedan {estado.obtener('balas')} balas.")
                else:
                    print("No te quedan balas en el cargador.")

        case "esquivar":
                if estado.obtener("ubicacion") == "pasillo" and estado.obtener("salud_zombie") > 0:
                    print("Intentas escabullirte por el estrecho pasillo esquivando al oficial...")
                    probabilidad = random.randint(1, 100)

                    if probabilidad <= 50:
                        print(f"{EXITO}Logras deslizarte por debajo de sus brazos podridos y evitas el daño.{RESET}")
                    else:
                        print(f"{ALERTA}Intentaste esquivar al zombie pero fallas, te termina acorralando contra la pared y hunde sus dientes en tu brazo.{RESET}")
                        estado.modificar_numero("salud_jugador", -1)
                        print(f"Tu salud baja a: {estado.obtener('salud_jugador')}")

                        if estado.obtener("salud_jugador") <=0:
                            print(f"\n{ALERTA}Caes al suelo sin fuerzas. Eres la próxima comida del zombie... Fin del juego.{RESET}")
                            estado.actualizar("juego_activo", False)

                elif estado.obtener("ubicacion") == "subterraneo" and not estado.obtener("jefe_derrotado"):
                    print("¡Te tiras al suelo justo cuando una garra gigante pasa silbando sobre tu cabeza!")
                    print("Sobreviviste a este ataque, pero no podrás esquivar para siempre.")
                else:
                    print("Estás saltando de un lado a otro sin razón. No hay nada amenazante aquí.")
        
        case "curar" | "usar hierba":
            funciones.usar_curacion(EXITO, RESET)

        case "colocar medallon":
            if estado.obtener("ubicacion") == "hall":
                if inventario.tiene_objeto("medallon del leon"):
                    print("Te acercas a la enorme estatua de la diosa en el centro del vestíbulo.")
                    print("Colocas el medallón de bronce en la ranura circular de la base. ¡Encaja perfectamente!")
                    print("Escuchas un fuerte estruendo mecánico. La estatua se desplaza, revelando unas escaleras hacia el 'subterraneo'.")

                    inventario.remover_objeto("medallon del leon")
                    estado.actualizar("estatua_movida", True)
                elif estado.obtener("estatua_movida"):
                    print("Ya encajaste el medallón. El camino al subterráneo está abierto.")
                else:
                    print("No tienes nada en tu mochila que encaje en esa ranura.")
            else:
                print("No hay donde usar el medallón aquí.")
        
        case "salidas_posibles" | "salidas" | "salida":
            salidas = ", ".join(mapa[estado.obtener("ubicacion")].keys())
            print(f"Salidas disponibles desde aquí: {salidas}")
        
        case "inventario":
            inventario.mostrar_inventario(TITULO, RESET)

        case "salir":
            print("Te rindes ante el terror... Fin del juego.")
            estado.actualizar("juego_activo", False)
    
        case _:
            print("No entiendes cómo hacer eso. (Escribe 'ayuda' si estás perdido)")

DESCRIPCIONES_ESCENARIOS = {
    "hall": lambda: escenarios.describir_hall(TITULO, RESET, estado.obtener("estatua_movida")),
    "ala_este": lambda: escenarios.describir_ala_este(TITULO, RESET, estado.obtener("linterna_encendida")),
    "subterraneo": lambda: escenarios.describir_subterraneo(TITULO, RESET, ALERTA, estado.obtener("salud_jugador"),estado.obtener("balas"), estado.obtener("jefe_derrotado"), estado.obtener("linterna_encendida")),
    "pie_escaleras": lambda: escenarios.describir_pie_escaleras(TITULO, RESET),
    "segundo_piso": lambda: escenarios.describir_segundo_piso(TITULO, RESET),
    "oficina_oeste": lambda: escenarios.describir_oficina_oeste(TITULO, RESET),
    "pasillo": lambda: escenarios.describir_pasillo(TITULO, RESET, ALERTA, estado.obtener("salud_zombie"), estado.obtener("salud_jugador"), estado.obtener("balas")),
    "callejon_emergencia": lambda: escenarios.describir_callejon_emergencia(TITULO, RESET, estado.obtener("salud_zombie")),
    "calles_frente": lambda: escenarios.describir_calles_frente(TITULO, RESET),
    "calles_alcantarilla": lambda: escenarios.describir_calles_alcantarrilla(TITULO, RESET, EXITO)
    }

while estado.obtener("juego_activo"):
    ubicacion_actual = estado.obtener("ubicacion")

    if ubicacion_actual in DESCRIPCIONES_ESCENARIOS:
        DESCRIPCIONES_ESCENARIOS[ubicacion_actual]()
    else:
        print(f"\nTe encuentras en {ubicacion_actual}")

    comando = input("\n¿Qué vas a hacer?: ").strip().lower()
    procesar_accion(comando)
    if not estado.obtener("juego_activo"):
        break

    ubicacion_nueva = str(estado.obtener("ubicacion")).strip()
    salud_actual = estado.obtener("salud_jugador")

    if ubicacion_nueva == "calles_alcantarrilla":
        escenarios.describir_calles_alcantarrilla(TITULO, RESET, EXITO)
        estado.actualizar("juego_activo", False)
        break

    elif ubicacion_nueva == "callejon_emergencia":
        escenarios.describir_callejon_emergencia(TITULO, RESET, EXITO, estado.obtener("salud_zombie"))
        estado.actualizar("juego_activo", False)
        break

    elif ubicacion_nueva.startswith("calles"):
        escenarios.describir_calles_frente(TITULO, RESET)
        estado.actualizar("juego_activo", False)
        break