import estado

def describir_hall(TITULO, RESET, estatua_movida):
    print(f"\n{TITULO}--- HALL PRINCIPAL ---{RESET}")
    if estatua_movida:
        print("El inmenso vestíbulo de la comisaría. La estatua está desplazada, revelando escaleras al 'subterraneo'.")
        print("Al 'oeste' está la oficina. Al 'este' el pasillo de las celdas. Al 'sur' la puerta principal.")
    else:
        print("El inmenso vestículo de la comisaría. Hay una estatua de una diosa.\nNotas que tiene una extraña ranura circular tallada en la base.")
        print("Al 'norte' ves el pie de las grandes escaleras.")
        print("Al 'oeste' está la oficina. Al 'este' un pasillo oscuro. Al 'sur' hay una enorme puerta doble con una cerradura extraña.")

def describir_ala_este(TITULO, RESET, linterna_encendida):
    print(f"\n{TITULO}--- ALA ESTE ---{RESET}")
    if linterna_encendida:
        print("El haz de tu linterna corta la oscuridad. El lugar está destrozado.")
        print("Al 'oeste' puedes volver al hall. Al 'sur' ves la puerta hacia el pasillo de celdas.")
    else:
        print("Está completamente a oscuras. No ves más allá de tu nariz. Escuchas pasos arrastrándose.")
        print("La única salida que recuerdas está a tu espalda, hacia el 'oeste'.")

def describir_subterraneo(TITULO, RESET, ALERTA, salud_jugador, balas, jefe_derrotado, linterna_encendida):
    print(f"\n{TITULO}--- SUBTERRÁNEO ---{RESET}")
    print(f"Salud: {salud_jugador} | Balas: {balas}")
    print("El aire aquí es denso y huele a humedad. Las escaleras suben de regreso 'arriba' al hall.")
    
    if jefe_derrotado:
        print("Los restos del monstruo humean el suelo. Hay un agujero en la pared que lleva a las 'calles'.")
    elif linterna_encendida:
        print(f"¡El rayo de luz de tu linterna revela a un {ALERTA}monstruo mutante{RESET} bloqueando la salida!")
    else:
        print("Sientes que algo enorme respira en la oscuridad...")

def describir_pie_escaleras(TITULO, RESET):
        print(f"\n{TITULO}--- PIE DE LAS ESCALERAS ---{RESET}")
        print("Estás en la parte norte del vestíbulo, bajo la sombra de la imponente estatua de la diosa.")
        print("A tu lado, unas majestuosas escaleras de mármol te invitan a ir hacia 'arriba'.")
        print("Al 'sur' puedes regresar al centro del hall.")

def describir_segundo_piso(TITULO, RESET):
    print(f"\n{TITULO}--- SEGUNDO PISO ---{RESET}")
    print("Estás en el balcón superior de la comisaría. La madera vieja cruje bajo tus pies y la oscuridad es opresiva.")
    print("La única salida segura es volver 'abajo' hacia el primer piso.")

def describir_oficina_oeste(TITULO,RESET):
    print(f"\n{TITULO}--- OFICINA OESTE ---{RESET}")
    print("Archiveros volcados, sillas rotas y olor a pólvora. La única salida es de vuelta al 'este'.")
    print("Hay un escritorio de un policía que podrías 'buscar'.")

def describir_pasillo(TITULO, RESET, ALERTA, salud_zombie, salud_jugador, balas):
    print(f"\n{TITULO}--- PASILLO DE CELDAS ---{RESET}")
    print(f"Salud: {salud_jugador} | Balas: {balas}")
    if salud_zombie > 0:
        print(f"¡Un {ALERTA}oficial de policía zombificado{RESET} bloquea el pasillo!.")
        print(" Al 'norte' esta el hall y a las 'calles' esta la salida de emergencia.")
    else:
        print("El cadáver del oficial está en el suelo manchando las baldosas.")
        print("Al 'norte' esta el hall. La puerta de emergencia hacia las 'calles' esta libre.")

def describir_calles_frente(TITULO, RESET):
    print(f"\n{TITULO}--- CALLES DE LA CIUDAD (FRENTE) ---{RESET}")
    print("Cruzas las enormes puertas del hall hacia la calle principal.")
    print("Una horda masiva de zombies te acorrala en las escaleras. No tienes suficiente munición...")
    print("No lograste escapar. Fin del juego.")

def describir_callejon_emergencia(TITULO, RESET, EXITO, salud_zombie):
    print(f"\n{TITULO}--- CALLEJÓN TRASERO ---{RESET}")
    if salud_zombie > 0:
        print("Intentas forzar la puerta de emergencia, pero el oficial zombie te muerde el cuello...")
        print("No loraste escapar. Fin del juego.")
        estado.actualizar("salud_jugador", 0)
        estado.actualizar("juego_activo", False)
    else:
        print("Empujas la puerta y sales a la lluviosa ciudad. Los callejones están llenos de fuego y destrucción.")
        print("Pero lograste salir de la comisaría con vida.")
        print(f"{EXITO}¡Felicidades! Has ganado el juego.{RESET}")
        estado.actualizar("juego_activo", False)

def describir_calles_alcantarrilla(TITULO, RESET, EXITO):
    print(f"\n{TITULO}--- CALLES DE LA CIUDAD (ALCANTARRILLADO) ---{RESET}")
    print("Sales por el agujero en la pared hacia los oscuros callejones.")
    print("Escuchas cómo el subterráneo de la comisaría colapsa detrás de ti.")
    print(f"{EXITO}Sobreviviste a la verdadera pesadilla. Has ganado el juego.{RESET}")
    estado.actualizar("juego_activo", False)