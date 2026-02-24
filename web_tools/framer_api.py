# web_tools/framer_api.py

"""
Stub de integración con Framer AI.

Para usar Framer de verdad necesitarás:
- Ver si ofrece API pública
- O automatizar el navegador (Playwright / Selenium)
- O usar endpoints internos bajo tu responsabilidad

De momento, esto devuelve una web simulada pero con la interfaz correcta.
"""

def generar_web_framer(descripcion: str):
    codigo = f"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8" />
  <title>Web para: {descripcion}</title>
  <style>
    body {{
      font-family: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
      margin: 0;
      padding: 0;
      background: #020617;
      color: #e5e7eb;
    }}
    header {{
      padding: 32px;
      background: radial-gradient(circle at top left, #1d4ed8, #020617);
    }}
    main {{
      padding: 32px;
      max-width: 960px;
      margin: 0 auto;
    }}
    .hero {{
      margin-bottom: 32px;
    }}
    .card {{
      background: #020617;
      border-radius: 16px;
      border: 1px solid #1f2937;
      padding: 24px;
      margin-bottom: 16px;
    }}
  </style>
</head>
<body>
  <header>
    <h1>Web generada (simulada) por Framer</h1>
    <p>{descripcion}</p>
  </header>
  <main>
    <section class="hero">
      <h2>Sección principal</h2>
      <p>Esta es una estructura base que luego puedes mejorar con una IA de diseño como Framer.</p>
    </section>
    <section class="card">
      <h3>Bloque de contenido</h3>
      <p>Aquí podrías mostrar servicios, productos o información clave.</p>
    </section>
  </main>
</body>
</html>
"""
    return {
        "proveedor": "framer",
        "tipo": "html",
        "codigo": codigo,
        "metadata": {"simulado": True}
    }

def modificar_web_framer(codigo_actual: str, instruccion: str):
    """
    Stub de modificación de web con Framer.
    En la versión real, enviarías el código + instrucción a Framer AI.
    """
    nuevo = codigo_actual + f"\n<!-- Cambio solicitado: {instruccion} -->"
    return {
        "proveedor": "framer",
        "codigo": nuevo,
        "metadata": {"simulado": True}
    }
