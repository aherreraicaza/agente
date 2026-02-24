# agent_web_builder.py

from typing import Literal, Dict, Any, List

from web_tools.framer_api import generar_web_framer
from web_tools.v0_api import generar_web_v0

TipoSalida = Literal["html", "react", "nextjs"]


def _elegir_proveedores(tipo: TipoSalida) -> List:
    if tipo == "react":
        return [generar_web_v0, generar_web_framer]

    if tipo == "nextjs":
        return [generar_web_v0]

    return [generar_web_framer, generar_web_v0]


def construir_web(descripcion: str, tipo: TipoSalida = "html") -> Dict[str, Any]:
    proveedores = _elegir_proveedores(tipo)
    candidatos = []

    for proveedor in proveedores:
        try:
            resultado = proveedor(descripcion)
            if resultado and resultado.get("codigo"):
                candidatos.append(resultado)
        except Exception:
            continue

    if not candidatos:
        return {
            "proveedor": None,
            "tipo": tipo,
            "codigo": "",
            "metadata": {"error": "Ningún proveedor devolvió un resultado válido."}
        }

    return candidatos[0]
