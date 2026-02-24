class Color:
    RESET = "\033[0m"
    NEGRITA = "\033[1m"
    ROJO = "\033[91m"
    VERDE = "\033[92m"
    AMARILLO = "\033[93m"
    AZUL = "\033[94m"
    MAGENTA = "\033[95m"
    CIAN = "\033[96m"
    BLANCO = "\033[97m"


def c(texto: str, color: str) -> str:
    return f"{color}{texto}{Color.RESET}"
