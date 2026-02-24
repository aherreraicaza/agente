import os

def run(carpeta="proyectos_web"):
    og = """
  <meta property="og:title" content="Mi sitio web">
  <meta property="og:description" content="Descripción automática">
  <meta property="og:type" content="website">
"""
    for root, dirs, files in os.walk(carpeta):
        for f in files:
            if f.endswith(".html"):
                ruta = os.path.join(root, f)
                with open(ruta, "r", encoding="utf-8") as file:
                    html = file.read()

                html = html.replace("</head>", og + "\n</head>")

                with open(ruta, "w", encoding="utf-8") as file:
                    file.write(html)

    return "✔ OpenGraph añadido."
