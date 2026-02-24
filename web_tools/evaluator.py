# web_tools/evaluator.py

from bs4 import BeautifulSoup

def evaluar_web(codigo_html: str) -> dict:
    """
    Evalúa la calidad de una web generada.
    Retorna:
    {
        "puntuacion": 0-100,
        "problemas": [...],
        "sugerencias": [...]
    }
    """

    problemas = []
    sugerencias = []
    puntuacion = 100

    soup = BeautifulSoup(codigo_html, "html.parser")

    # ---------------------------------------------------------
    # 1. Verificar título
    # ---------------------------------------------------------
    if not soup.title or not soup.title.string.strip():
        problemas.append("La página no tiene <title> adecuado.")
        sugerencias.append("Añade un <title> descriptivo y único.")
        puntuacion -= 10

    # ---------------------------------------------------------
    # 2. Verificar encabezados
    # ---------------------------------------------------------
    h1 = soup.find("h1")
    if not h1:
        problemas.append("Falta un encabezado principal <h1>.")
        sugerencias.append("Incluye un <h1> que describa el propósito de la página.")
        puntuacion -= 10

    # ---------------------------------------------------------
    # 3. Verificar contraste básico
    # ---------------------------------------------------------
    if "#000" in codigo_html and "#000000" in codigo_html:
        problemas.append("Posible contraste pobre detectado.")
        sugerencias.append("Asegura que el texto tenga suficiente contraste con el fondo.")
        puntuacion -= 5

    # ---------------------------------------------------------
    # 4. Verificar meta descripción
    # ---------------------------------------------------------
    meta_desc = soup.find("meta", attrs={"name": "description"})
    if not meta_desc:
        problemas.append("Falta meta descripción.")
        sugerencias.append("Añade <meta name='description' content='...'> para SEO.")
        puntuacion -= 10

    # ---------------------------------------------------------
    # 5. Verificar imágenes sin alt
    # ---------------------------------------------------------
    imgs = soup.find_all("img")
    for img in imgs:
        if not img.get("alt"):
            problemas.append("Imagen sin atributo alt.")
            sugerencias.append("Añade texto alternativo a las imágenes.")
            puntuacion -= 5
            break

    return {
        "puntuacion": max(0, puntuacion),
        "problemas": problemas,
        "sugerencias": sugerencias
    }
