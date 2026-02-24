from memoria import recordar, obtener

def analizar_texto(texto):
    t = texto.lower().strip()

    # -----------------------------------------
    # Detectar nombre
    # -----------------------------------------
    if "mi nombre es" in t:
        nombre = texto.split("mi nombre es", 1)[1].strip()
        recordar("nombre", nombre)
        return f"Encantado, {nombre}. Lo recordaré."

    # -----------------------------------------
    # Detectar gustos
    # -----------------------------------------
    if "me gusta" in t:
        gusto = texto.split("me gusta", 1)[1].strip()
        recordar("gusto", gusto)
        return f"Perfecto, tendré en cuenta que te gusta {gusto}."

    # -----------------------------------------
    # Detectar intención de crear una web
    # -----------------------------------------
    disparadores_web = [
        "quiero una web",
        "quiero una página web",
        "quiero hacer una web",
        "quiero hacer una página web",
        "quiero crear una web",
        "quiero crear una página web",
        "quiero un sitio web",
        "quiero una web sencilla",
        "quiero una página sencilla",
        "quiero un sitio sencillo"
    ]

    for d in disparadores_web:
        if d in t:
            recordar("proyecto", "crear una página web")
            return (
                "Perfecto, una web sencilla es un gran punto de partida. "
                "¿La quieres informativa, tipo portfolio o algo más moderno?"
            )

    # -----------------------------------------
    # Detectar proyectos generales
    # -----------------------------------------
    disparadores_generales = [
        "estoy trabajando en",
        "mi proyecto es",
        "quiero crear",
        "estoy creando",
        "quiero desarrollar",
        "voy a hacer",
        "estoy construyendo",
        "quiero lanzar",
        "quiero montar",
        "estoy diseñando",
        "estoy preparando",
        "quiero empezar",
        "quiero iniciar",
        "quiero hacer",
        "quiero algo"
    ]

    for d in disparadores_generales:
        if d in t:
            proyecto = texto.split(d, 1)[1].strip()
            recordar("proyecto", proyecto)
            return (
                f"Genial, {proyecto} suena interesante. "
                f"¿Qué estilo buscas? ¿Algo sencillo, moderno o más completo?"
            )

    return None  # No se detectó nada especial
