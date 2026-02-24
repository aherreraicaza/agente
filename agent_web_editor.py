# agent_web_editor.py

from typing import Dict, Any

from web_tools.framer_api import modificar_web_framer
from web_tools.v0_api import modificar_web_v0


def modificar_web(proveedor: str, codigo_actual: str, instruccion: str) -> Dict[str, Any]:
    """
    Aplica cambios a una web ya generada usando el proveedor original.
    Si falla, intenta con otro proveedor compatible.
    """

    proveedores = {
        "framer": modificar_web_framer,
        "v0": modificar_web_v0,
    }

    # Si el proveedor original existe, lo intentamos primero
    if proveedor in proveedores:
        try:
            return proveedores[proveedor](codigo_actual, instruccion)
        except Exception:
            pass

    # Si falla, probamos con los demás
    for nombre, funcion in proveedores.items():
        if nombre == proveedor:
            continue
        try:
            return funcion(codigo_actual, instruccion)
        except Exception:
            continue

    return {
        "proveedor": proveedor,
        "codigo": codigo_actual,
        "metadata": {"error": "No se pudo modificar la web con ningún proveedor."}
    }
