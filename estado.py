datos = {
   "ubicacion" : "hall",
    "salud_jugador" : 3,
    "balas" : 2,
    "linterna_encendida" : False,
    "estatua_movida" : False,
    "salud_zombie" : 2,
    "jefe_derrotado" : False,
    "contador_busquedas_inutiles" : 0,
    "hall_buscado" : False,
    "oficina_este_buscado" : False,
    "este_buscado" : False,
    "juego_activo" : True,
}

def obtener(clave):
    return datos.get(clave)

def actualizar(clave, valor):
    datos[clave] = valor

def modificar_numero(clave, cantidad):
    datos[clave] += cantidad