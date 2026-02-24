from pathlib import Path
import webbrowser
import base64

from openai import OpenAI
from web_tools.framer_api import generar_web_framer
from web_tools.v0_api import generar_web_v0
from evaluar_web import evaluar_web

# -------------------------------------------------------------------
# ESTADO GLOBAL
# -------------------------------------------------------------------
ultimo_codigo = None
ultimo_proveedor = None


# -------------------------------------------------------------------
# HELPERS DE INTENCIÓN
# -------------------------------------------------------------------
def _es_pedido_web(t: str) -> bool:
    t = t.lower()
    claves = [
        "haz una web", "genera una web", "crea una web",
        "hazme una página", "hazme una pagina",
        "landing", "página para", "pagina para",
        "web para", "sitio web", "landing page"
    ]
    return any(c in t for c in claves)


def _es_pedido_imagen(t: str) -> bool:
    t = t.lower()
    claves = [
        "imagen de", "imagen ia", "genera una imagen", "haz una imagen",
        "crea una imagen", "quiero una imagen", "dibuja", "ilustra",
        "representa", "imagen estilo", "imagen realista", "imagen anime",
        "imagen midjourney", "imagen futurista"
    ]
    return any(c in t for c in claves)


def _es_pedido_conversion(t: str) -> bool:
    t = t.lower()
    claves = [
        "pásala a react", "pasala a react", "conviértela a react",
        "convertir a react", "hazla en react",
        "pásala a next", "pásala a nextjs", "pasala a nextjs",
        "conviértela a next", "convertir a next", "hazla en next",
        "hazla en nextjs"
    ]
    return any(c in t for c in claves)


def _es_pedido_modificacion_web(t: str) -> bool:
    t = t.lower()
    claves = [
        "modifica la web", "cambia la web", "ajusta la web",
        "cambia el color", "añade una sección", "agrega una sección",
        "quita la sección", "elimina la sección"
    ]
    return any(c in t for c in claves)


# -------------------------------------------------------------------
# HELPERS DE LLM (AJUSTA ESTAS FUNCIONES A TU IMPLEMENTACIÓN REAL)
# -------------------------------------------------------------------
def _llamar_modelo_llm(prompt: str) -> str:
    """
    Ajusta esta función a cómo estés llamando ahora a tu modelo de lenguaje.
    Aquí solo dejo un placeholder.
    """
    from openai import OpenAI
    client = OpenAI()
    resp = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7,
    )
    return resp.choices[0].message.content


def _forzar_bloque_html(respuesta: str) -> str:
    """
    Extrae el contenido entre ```html ... ``` si existe.
    Si no, devuelve la respuesta tal cual.
    """
    txt = respuesta.strip()
    if "```html" in txt:
        parte = txt.split("```html", 1)[1]
        if "```" in parte:
            parte = parte.split("```", 1)[0]
        return parte.strip()
    if "```" in txt:
        parte = txt.split("```", 1)[1]
        if "```" in parte:
            parte = parte.split("```", 1)[0]
        return parte.strip()
    return txt


# -------------------------------------------------------------------
# FUNCIÓN PRINCIPAL
# -------------------------------------------------------------------
def generar_respuesta(texto_usuario: str) -> str:
    global ultimo_codigo, ultimo_proveedor

    t = texto_usuario.lower().strip()

    # --------------------------------------------------------
    # 0) INTENCIÓN: IMAGEN (DALL·E 3) — SOLO SI EL USUARIO LO PIDE
    # --------------------------------------------------------
    if _es_pedido_imagen(t):
        descripcion = texto_usuario

        estilo = ""
        if "midjourney" in t:
            estilo = "in the style of Midjourney, ultra-detailed, cinematic, dramatic lighting"
        elif "realista" in t or "realistic" in t:
            estilo = "hyper-realistic, detailed textures, natural lighting"
        elif "anime" in t:
            estilo = "anime style, vibrant colors, clean line art"
        elif "minimalista" in t:
            estilo = "minimalist, clean composition, soft lighting"

        prompt_imagen = f"{descripcion}. {estilo}".strip()

        try:
            client = OpenAI()
            respuesta = client.images.generate(
                model="gpt-image-1",
                prompt=prompt_imagen,
                size="1024x1024"
            )

            imagen_base64 = respuesta.data[0].b64_json
            img_bytes = base64.b64decode(imagen_base64)
            ruta_img = Path.cwd() / "imagen_ia.png"
            ruta_img.write_bytes(img_bytes)

            return (
                "He generado tu imagen con DALL·E 3.\n\n"
                f"Descripción interpretada: {prompt_imagen}\n\n"
                f"La imagen se ha guardado como: {ruta_img}"
            )

        except Exception as e:
            return f"No pude generar la imagen: {e}"

    # --------------------------------------------------------
    # 1) INTENCIÓN: CONVERSIÓN HTML → REACT → NEXT.JS
    # --------------------------------------------------------
    if _es_pedido_conversion(t) and ultimo_codigo:
        prompt_react = (
            "Convierte este HTML en React (JSX) limpio, profesional y bien estructurado. "
            "Usa className en lugar de class, elimina atributos inválidos, "
            "divide en componentes si es necesario y devuelve SOLO el código final "
            "dentro de ```jsx.\n\n"
            f"{ultimo_codigo}"
        )

        react_code = _llamar_modelo_llm(prompt_react)
        react_code = react_code.replace("```html", "```jsx")
        react_code = _forzar_bloque_html(react_code)

        ruta_react = Path.cwd() / "web_multi_ia_react.jsx"
        ruta_react.write_text(react_code, encoding="utf-8")

        prompt_next = (
            "Convierte este código React en un proyecto Next.js moderno usando la carpeta 'app'. "
            "Crea una estructura profesional con: /app/layout.jsx, /app/page.jsx, "
            "/app/globals.css y componentes si son necesarios. "
            "Devuélveme SOLO el contenido de cada archivo en formato:\n\n"
            "FILE: ruta/del/archivo\n"
            "```jsx\n"
            "código\n"
            "```\n\n"
            "Aquí tienes el código React:\n\n"
            f"{react_code}"
        )

        next_output = _llamar_modelo_llm(prompt_next)

        carpeta_next = Path.cwd() / "web_multi_ia_nextjs"
        carpeta_next.mkdir(exist_ok=True)

        archivo_actual = None
        buffer = []

        for linea in next_output.splitlines():
            if linea.startswith("FILE:"):
                if archivo_actual and buffer:
                    ruta_archivo = carpeta_next / archivo_actual
                    ruta_archivo.parent.mkdir(parents=True, exist_ok=True)
                    ruta_archivo.write_text("\n".join(buffer), encoding="utf-8")
                archivo_actual = linea.replace("FILE:", "").strip()
                buffer = []
            else:
                buffer.append(linea)

        if archivo_actual and buffer:
            ruta_archivo = carpeta_next / archivo_actual
            ruta_archivo.parent.mkdir(parents=True, exist_ok=True)
            ruta_archivo.write_text("\n".join(buffer), encoding="utf-8")

        return (
            "He convertido la web ganadora a React y Next.js.\n\n"
            f"- React guardado en: {ruta_react}\n"
            f"- Proyecto Next.js creado en: {carpeta_next}\n\n"
            "La transformación está lista."
        )

    # --------------------------------------------------------
    # 2) INTENCIÓN: GENERACIÓN DE WEB (MULTI-VERSIÓN + EVALUACIÓN)
    # --------------------------------------------------------
    if _es_pedido_web(t):
        descripcion = texto_usuario
        versiones = []

        # Versión 1 — Framer
        try:
            v1 = generar_web_framer(descripcion)
            if v1 and v1.get("codigo"):
                versiones.append(("Framer", v1["codigo"]))
        except Exception:
            pass

        # Versión 2 — V0
        try:
            v2 = generar_web_v0(descripcion)
            if v2 and v2.get("codigo"):
                versiones.append(("V0", v2["codigo"]))
        except Exception:
            pass

        # Versión 3 — Estilo Apple (LLM)
        prompt_apple = (
            "Genera una página web estilo Apple: minimalista, mucho espacio en blanco, "
            "tipografía grande, hero limpio, diseño elegante y profesional. "
            "Devuélveme SOLO el HTML final dentro de ```html.\n\n"
            f"Descripción: {descripcion}"
        )
        html_apple = _llamar_modelo_llm(prompt_apple)
        html_apple = _forzar_bloque_html(html_apple)
        versiones.append(("Apple", html_apple))

        # Versión 4 — Estilo Minimalista (LLM)
        prompt_minimal = (
            "Genera una página web extremadamente minimalista, moderna, limpia y profesional. "
            "Muy pocos elementos, mucho aire, colores neutros. "
            "Devuélveme SOLO el HTML final dentro de ```html.\n\n"
            f"Descripción: {descripcion}"
        )
        html_minimal = _llamar_modelo_llm(prompt_minimal)
        html_minimal = _forzar_bloque_html(html_minimal)
        versiones.append(("Minimalista", html_minimal))

        # Evaluación
        puntuaciones = []
        for nombre, codigo in versiones:
            try:
                score = evaluar_web(codigo)
                puntuaciones.append((nombre, codigo, score))
            except Exception:
                continue

        if not puntuaciones:
            return "No pude evaluar ninguna versión generada."

        puntuaciones.sort(key=lambda x: x[2]["puntuacion"], reverse=True)
        mejor_nombre, mejor_codigo, mejor_score = puntuaciones[0]

        ultimo_proveedor = mejor_nombre
        ultimo_codigo = mejor_codigo

        ruta = Path.cwd() / "web_multi_ia.html"
        ruta.write_text(mejor_codigo, encoding="utf-8")
        webbrowser.open(ruta.as_uri())

        return (
            "He generado 4 versiones de la web y he seleccionado la mejor.\n\n"
            f"Versión ganadora: {mejor_nombre}\n"
            f"Puntuación: {mejor_score['puntuacion']}/100\n\n"
            f"Motivo profesional:\n- {mejor_score['explicacion']}\n\n"
            "La web final ya está abierta en tu navegador."
        )

    # --------------------------------------------------------
    # 3) INTENCIÓN: MODIFICACIÓN DE LA WEB EXISTENTE
    # --------------------------------------------------------
    if _es_pedido_modificacion_web(t) and ultimo_codigo:
        prompt_mod = (
            "Tienes el siguiente HTML de una web. El usuario quiere que la modifiques "
            "según su petición. Devuélveme SOLO el HTML final dentro de ```html.\n\n"
            f"HTML actual:\n{ultimo_codigo}\n\n"
            f"Petición del usuario:\n{texto_usuario}"
        )
        nuevo_html = _llamar_modelo_llm(prompt_mod)
        nuevo_html = _forzar_bloque_html(nuevo_html)

        ultimo_codigo = nuevo_html
        ruta = Path.cwd() / "web_multi_ia.html"
        ruta.write_text(nuevo_html, encoding="utf-8")
        webbrowser.open(ruta.as_uri())

        return (
            "He modificado la web existente según tu petición y la he vuelto a abrir en el navegador."
        )

    # --------------------------------------------------------
    # 4) RESPUESTA NORMAL (TEXTO) — SI NO ES WEB, NI IMAGEN, NI CONVERSIÓN
    # --------------------------------------------------------
    prompt_chat = (
        "Responde al usuario de forma útil, clara y profesional. "
        "Si no te está pidiendo una web, ni una imagen, ni una conversión de código, "
        "simplemente conversa o responde a su pregunta.\n\n"
        f"Usuario: {texto_usuario}"
    )
    respuesta = _llamar_modelo_llm(prompt_chat)
    return respuesta
