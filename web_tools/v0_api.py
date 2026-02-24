# web_tools/v0_api.py

"""
Stub de integración con V0 (Vercel AI).

Para usar V0 de verdad:
- Necesitarás su API o automatización de navegador.
"""

def generar_web_v0(descripcion: str):
    codigo = f"""import React from "react";

export default function Page() {{
  return (
    <main style={{{{ fontFamily: "system-ui", padding: "2rem" }}}}>
      <h1>Web generada (simulada) por V0</h1>
      <p>{descripcion}</p>
      <section style={{{{ marginTop: "1.5rem" }}}}>
        <h2>Sección principal</h2>
        <p>Esta estructura está pensada para un proyecto React / Next.js.</p>
      </section>
    </main>
  );
}}
"""
    return {
        "proveedor": "v0",
        "tipo": "react",
        "codigo": codigo,
        "metadata": {"simulado": True}
    }

def modificar_web_v0(codigo_actual: str, instruccion: str):
    nuevo = codigo_actual + f"\n// Cambio solicitado: {instruccion}"
    return {
        "proveedor": "v0",
        "codigo": nuevo,
        "metadata": {"simulado": True}
    }
