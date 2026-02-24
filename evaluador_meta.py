import re
from format_validator import validate_and_normalize, FormatError


class EvaluadorMeta:
    """
    Evalúa respuestas generadas por el modelo según:
    - Formato correcto
    - Archivos generados
    - Coherencia con la arquitectura esperada
    """

    # ---------------------------------------------------------
    # MÉTODO PRINCIPAL
    # ---------------------------------------------------------

    def evaluar_respuesta(self, respuesta_raw: str, arquitectura: dict) -> dict:
        """
        Procesa la respuesta del modelo y devuelve un dict con:
        - errores: lista de errores detectados
        - archivos_generados: número de archivos detectados
        - coherencia: porcentaje de coincidencia con la arquitectura esperada
        """

        resultado = {
            "errores": [],
            "archivos_generados": 0,
            "coherencia": 0.0
        }

        # -----------------------------------------------------
        # 1. Validación de formato
        # -----------------------------------------------------
        if not respuesta_raw or not isinstance(respuesta_raw, str):
            resultado["errores"].append("La respuesta está vacía o no es texto.")
            return resultado

        try:
            respuesta = validate_and_normalize(respuesta_raw)
        except FormatError as e:
            resultado["errores"].append(str(e))
            return resultado
        except Exception as e:
            resultado["errores"].append(f"Error inesperado validando formato: {e}")
            return resultado

        # -----------------------------------------------------
        # 2. Contar archivos generados
        # -----------------------------------------------------
        # Busca patrones del tipo:
        # ARCHIVO: nombre.ext
        # ```
        patron = r"ARCHIVO:\s*(.+?)\s*\n```"
        try:
            archivos = re.findall(patron, respuesta)
        except Exception as e:
            resultado["errores"].append(f"Error analizando archivos: {e}")
            archivos = []

        resultado["archivos_generados"] = len(archivos)

        # -----------------------------------------------------
        # 3. Medir coherencia con la arquitectura esperada
        # -----------------------------------------------------
        try:
            esperados = set(arquitectura.get("archivos", []))
        except Exception:
            resultado["errores"].append("La arquitectura no tiene un campo 'archivos' válido.")
            return resultado

        generados = set(archivos)

        if esperados:
            interseccion = len(esperados.intersection(generados))
            resultado["coherencia"] = interseccion / len(esperados)
        else:
            resultado["coherencia"] = 0.0

        return resultado
