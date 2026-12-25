import estado
import inventario

def fabricar_municion():
    tiene_chatarra = inventario.tiene_objeto("chatarra")
    tiene_polvora = inventario.tiene_objeto("polvora")
    if tiene_chatarra and tiene_polvora:
        inventario.remover_objeto("chatarra")
        inventario.remover_objeto("polvora")
        estado.modificar_numero("balas", 5)
        print("\n[CRAFTEO] Combinaste la chatarra y la pólvora para fabricar 5 balas de pistola.")
        print(f"Balas actuales: {estado.obtener('balas')}")

    elif tiene_chatarra and not tiene_polvora:
      print("\nTienes chatarra, pero necesitas 'pólvora' para fabricar la munición.")

    elif tiene_polvora and not tiene_chatarra:
        print("\nTienes pólvora, pero necesitas 'chatarra' para fabricar la munición.")

    else:
      print("\nNecesitas 'chatarra' y 'polvora' en tu inventario para fabricar munición.")

def encender_linterna():
    if not inventario.tiene_objeto("linterna"):
      print("\nNo tienes ninguna linterna en tu inventario.")

    elif estado.obtener("linterna_encendida"):
      print("\nLa linterna ya está encendida.")

    else:
      estado.actualizar("linterna_encendida", True)
      print("\nEnciendes la linterna. Un rayo de luz ilumina la oscuridad.")

def apagar_linterna():
    if not inventario.tiene_objeto("linterna"):
      print("\nNo tienes ninguna linterna en tu inventario.")

    elif not estado.obtener("linterna_encendida"):
      print("\nLa linterna ya está apaagada.")

    else:
      estado.actualizar("linterna_encendida", False)
      print("\nApagas la linterna. La oscuridad te rodea de nuevo.")

def usar_curacion(EXITO, RESET):
  salud_actual = estado.obtener("salud_jugador")
  if inventario.tiene_objeto("mezcla verde+roja"):
    inventario.remover_objeto("mezcla verde+roja")
    estado.actualizar("salud_jugador", 3)
    print(f"\n{EXITO}Usaste la mezcla Verde+Roja. ¡Tu salud se restaura por completo!{RESET}")
    print(f"{EXITO}Salud actual: {estado.obtener('salud_jugador')}{RESET}")

  elif inventario.tiene_objeto("mezcla verde+verde"):
     inventario.remover_objeto("mezcla verde+verde")
     estado.modificar_numero("salud_jugador", 2)
     print(f"\n{EXITO}Usaste la mezcla Verde+Verde. Restauras bastante salud.{RESET}")
     print(f"{EXITO}Salud actual: {estado.obtener('salud_jugador')}{RESET}")

  elif inventario.tiene_objeto("hierba verde"):
     inventario.remover_objeto("hierba verde")
     estado.modificar_numero("salud_jugador", 1)
     print(f"\n{EXITO}Masticas la hierba verde. Su sabor es amargo pero tus heridas se cierran un poco.{RESET}")
     print(f"{EXITO}Salud actual: {estado.obtener('salud_jugador')}{RESET}")

  else:
     print("\nBuscastes desesperadamente en tu mochila, pero no tienes nada para curarte.")

def ejecutar_busqueda(OBJETO, ALERTA, RESET):
  ubicacion = estado.obtener("ubicacion")
  busqueda_fallida = False

  if ubicacion == "hall":
    if not estado.obtener("hall_buscado"):
      print(f"Revisas atrás del mostrador. Encuentras una {OBJETO}'llave de picas'{RESET} y {OBJETO}'chatarra'{RESET}.")
      inventario.agregar_objeto("llave de picas")
      inventario.agregar_objeto("chatarra")
      estado.actualizar("hall_buscado", True)
    else:
      print("Ya revisaste atrás del mostrador. No hay nada más aquí.")
      busqueda_fallida = True

  elif ubicacion == "subterraneo":
    if not inventario.tiene_objeto("lanzagranadas"):
      print("Te deslizas por el lodo esquivando los escombros...")
      print(f"¡Encuentras un {OBJETO}'lanzagranadas'{RESET} peaso entre los restos de un soldado!")
      inventario.agregar_objeto("lanzagranadas")
    else:
      print("No hay tiempo para buscar más. ¡El monstruo te persigue!")
      busqueda_fallida = True

  elif ubicacion == "ala_este":
    if not estado.obtener("este_buscado"):
      if estado.obtener("linterna_encendida"):
        print("Revisas las taquillas destrozadas bajo la luz de tu linterna.")
        print(f"¡Encuentras un pesado {OBJETO}'medallon del leon'{RESET} de bronce!")
        inventario.agregar_objeto("medallon del leon")
        estado.actualizar("este_buscado", True)
      else:
        print("Está demasiado oscuro para buscar algo aquí. Necesitas una fuente de luz.")
    else:
      print("Ya revisaste las taquillas del ala este. Están vacías.")
      busqueda_fallida = True

  elif ubicacion == "oficina_oeste":
    if not estado.obtener("oficina_oeste_buscado"):
      print(f"Revisas el escritorio del policía. Encuentras una {OBJETO}'hierba verde'{RESET} y {OBJETO}'polvora'{RESET}.")
      inventario.agregar_objeto("hierba verde")
      inventario.agregar_objeto("polvora")
      estado.actualizar("oficina_oeste_buscado", True)

    else:
      print("El escritorio de la oficina oeste ya está completamente saqueado.")
      busqueda_fallida = True

  if busqueda_fallida:
    estado.modificar_numero("contador_busquedas_inutiles", 1)
    contador = estado.obtener("contador_busquedas_inutiles")

    if contador ==1:
      print("No encuentras nada de valor aquí")
    elif contador ==2:
      print(f"{ALERTA} Ya revisaste a fondo. Seguir buscando aquí es una pérdida de tiempo.{RESET}")
    elif contador ==3:
      print(f"{ALERTA}¡Deja de hacer ruido! Estás revolviendo basura inútil y podrías atraer a los infectados...{RESET}")

    else:
      print(f"\n{ALERTA}¡TE LO ADVERTI! Hiciste demasiado ruido...{RESET}")
      print(f"{ALERTA}De las sombras emerge un infectado enorme empuñando un hacha de bomberos.{RESET}")
      print(f"{ALERTA}Antes de que puedas reaccionar, el hacha se hunde en tu cabeza.{RESET}")
      estado.actualizar("salud_jugador", 0)
      print(f"Tu salud cae de golpe a: {estado.obtener('salud_jugador')}")
      print(f"\n{ALERTA} Tu terquedad te costó la vida... Fin del juego.{RESET}")
      estado.actualizar("juego_activo", False)