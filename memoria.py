import json
import os

# ============================================================
# CONFIGURACIÓN DE MEMORIA (LISTA PARA BACKEND)
# ============================================================

# Carpeta donde se guardará la memoria local
CARPETA = os.path.join(os.path.expanduser("~"), "AppData", "Roaming", "MiAgenteIA")
ARCHIVO = os.path.join(CARPETA, "memoria.json")

# Crear carpeta si no existe
os.makedirs(CARPETA, exist_ok=True)

# ------------------------------------------------------------
# Cargar memoria local
# ------------------------------------------------------------
def cargar_memoria():
    if not os.path.exists(ARCHIVO):
        return {}

    try:
        with open(ARCHIVO, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return {}

# ------------------------------------------------------------
# Guardar memoria local
# ------------------------------------------------------------
def guardar_memoria(memoria):
    try:
        with open(ARCHIVO, "w", encoding="utf-8") as f:
            json.dump(memoria, f, ensure_ascii=False, indent=4)
    except:
        pass

# Memoria en RAM (cargada al iniciar)
_memoria = cargar_memoria()

# ------------------------------------------------------------
# API DE MEMORIA (ESTILO BACKEND)
# ------------------------------------------------------------
def recordar(clave, valor):
    _memoria[clave] = valor
    guardar_memoria(_memoria)

def obtener(clave):
    return _memoria.get(clave, None)

def borrar(clave):
    if clave in _memoria:
        del _memoria[clave]
        guardar_memoria(_memoria)

def toda():
    return _memoria
