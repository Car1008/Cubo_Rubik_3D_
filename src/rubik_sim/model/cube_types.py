from enum import IntEnum

class Color(IntEnum):
    """
    Códigos de color estándar para las caras del cubo.
    Basado en el estándar internacional de cubos (Western Color Scheme).
    """
    WHITE = 0
    YELLOW = 1
    GREEN = 2
    BLUE = 3
    RED = 4
    ORANGE = 5
    BLACK = 6  # Usado para el interior del cubo (caras ocultas)

class Face(IntEnum):
    """
    Índices de las caras relativas a la orientación del cubie.
    Define qué lado del sub-cubo estamos mirando.
    """
    UP = 0
    DOWN = 1
    LEFT = 2
    RIGHT = 3
    FRONT = 4
    BACK = 5