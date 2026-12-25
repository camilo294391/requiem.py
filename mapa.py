mapa = {
    "hall": {
        "oeste": "oficina_oeste",
        "este": "ala_este",
        "abajo": "subterraneo",
        "norte": "pie_escaleras"
        },
    "pie_escaleras": {
        "sur": "hall",
        "arriba": "segundo_piso"
        },
    "segundo_piso": {
        "abajo": "pie_escaleras"
        },
    "oficina_oeste": {
        "este": "hall",
        "norte": "cuarto_oscuro"
        },
    "cuarto_oscuro": {
        "sur": "oficina_oeste"
        },
    "ala_este": {
        "oeste": "hall",
        "sur": "pasillo"
        },
    "pasillo": {
        "norte": "ala_este",
        "sur": "callejon_emergencia"
        },
    "subterraneo": {
        "arriba": "hall"
        }
}