def evaluar_web(html: str) -> dict:
    """
    Evalúa la calidad del HTML generado.
    Devuelve un diccionario con:
    - puntuacion (0-100)
    - explicacion (texto)
    """

    score = 0
    explicacion = []

    # Reglas simples de evaluación
    if "<html" in html.lower():
        score += 20
        explicacion.append("Incluye estructura HTML básica.")

    if "<section" in html.lower():
        score += 20
        explicacion.append("Incluye secciones organizadas.")

    if "<style" in html.lower() or "class=" in html.lower():
        score += 20
        explicacion.append("Incluye estilos o clases CSS.")

    if "<h1" in html.lower():
        score += 20
        explicacion.append("Incluye un encabezado principal.")

    if "<meta" in html.lower():
        score += 20
        explicacion.append("Incluye metadatos.")

    if score == 0:
        explicacion.append("El HTML parece incompleto o vacío.")

    return {
        "puntuacion": score,
        "explicacion": " ".join(explicacion)
    }
