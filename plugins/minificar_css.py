import os, re

def run(carpeta="proyectos_web"):
    count = 0
    for root, dirs, files in os.walk(carpeta):
        for f in files:
            if f.endswith(".css"):
                ruta = os.path.join(root, f)
                with open(ruta, "r", encoding="utf-8") as file:
                    css = file.read()

                css = re.sub(r"\s+", " ", css)
                with open(ruta, "w", encoding="utf-8") as file:
                    file.write(css)
                count += 1

    return f"✔ CSS minificado ({count} archivos)."
