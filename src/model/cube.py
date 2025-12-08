import numpy as np
from typing import Final, Tuple
from Cubo_Rubik_3D_.src.model.types import Face, Color


class RubiksCube:
    """
    Representa el estado lógico de un Cubo Rubik 3x3x3 utilizando tensores NumPy.
    El estado se almacena en un array de dimensiones (3, 3, 3, 6).
    """

    def __init__(self) -> None:
        """Inicializa un nuevo Cubo Rubik en estado resuelto."""
        # Dimensión 4 es 6 para las 6 caras: U, D, L, R, F, B
        # Usamos int8 para ahorrar memoria (solo necesitamos valores 0-6)
        self._state: np.ndarray = np.zeros((3, 3, 3, 6), dtype=np.int8)
        self._initialize_solved_state()

    def _initialize_solved_state(self) -> None:
        """
        Pinta el cubo interno para que coincida con el estado resuelto.
        Asignamos el color por defecto a cada cara según su normal.
        """
        # Inicializar todo a NEGRO (interior del cubo)
        self._state.fill(Color.BLACK)

        # Cara ARRIBA (UP): Plano Y=2 (Índice Y es el segundo eje)
        self._state[:, 2, :, Face.UP] = Color.WHITE

        # Cara ABAJO (DOWN): Plano Y=0
        self._state[:, 0, :, Face.DOWN] = Color.YELLOW

        # Cara IZQUIERDA (LEFT): Plano X=0
        self._state[0, :, :, Face.LEFT] = Color.GREEN

        # Cara DERECHA (RIGHT): Plano X=2
        self._state[2, :, :, Face.RIGHT] = Color.BLUE

        # Cara FRENTE (FRONT): Plano Z=2 (Asumiendo Z crece hacia el espectador)
        self._state[:, :, 2, Face.FRONT] = Color.RED

        # Cara ATRÁS (BACK): Plano Z=0
        self._state[:, :, 0, Face.BACK] = Color.ORANGE

    def get_state(self) -> np.ndarray:
        """Retorna una copia profunda del estado actual del cubo."""
        return self._state.copy()

    def rotate_face(self, face: Face, clockwise: bool = True) -> None:
        """
        Ejecuta una rotación de 90 grados en la cara especificada.
        Maneja tanto la traslación de los cubies como la permutación de sus caras.
        """
        # k determina la dirección. k=-1 suele ser horario en ejes estándar,
        # pero depende de si miramos el eje de frente o de espaldas.
        k = -1 if clockwise else 1

        if face == Face.RIGHT:
            # 1. Transformación Posicional (Mover los bloques)
            # Seleccionamos el "corte" del cubo en X=2
            layer = self._state[2, :, :, :]
            # Rotamos este corte 2D. En un slice [Y, Z, Faces], los ejes espaciales son 0 (Y) y 1 (Z).
            self._state[2, :, :, :] = np.rot90(layer, k=k, axes=(0, 1))
            
            # 2. Transformación de Orientación (Cambiar las pegatinas de lugar)
            self._permute_stickers_x_axis(2, clockwise)

        # Aquí irían el resto de las caras (LEFT, UP, DOWN, etc.)
        # Por brevedad y siguiendo el PDF, implementamos la estructura base.
        elif face == Face.UP:
             # Slice en Y=2. Dimensiones resultantes: (X, Z, Faces)
            layer = self._state[:, 2, :, :]
            # Rotar sobre plano X-Z (ejes 0 y 1 del slice)
            # Nota: La dirección de k puede invertirse dependiendo de la regla de la mano derecha
            self._state[:, 2, :, :] = np.rot90(layer, k=k, axes=(0, 1))
            # TODO: Implementar _permute_stickers_y_axis(2, clockwise)
            pass

    def _permute_stickers_x_axis(self, x_index: int, clockwise: bool) -> None:
        """
        Permuta los identificadores de color de las caras tras una rotación en el eje X.
        Ciclo de caras afectadas: UP -> FRONT -> DOWN -> BACK -> UP
        """
        slice_view = self._state[x_index, :, :, :]
        original = slice_view.copy()

        if clockwise:
            # UP toma el color de FRONT
            slice_view[..., Face.UP] = original[..., Face.FRONT]
            # BACK toma el color de UP
            slice_view[..., Face.BACK] = original[..., Face.UP]
            # DOWN toma el color de BACK
            slice_view[..., Face.DOWN] = original[..., Face.BACK]
            # FRONT toma el color de DOWN
            slice_view[..., Face.FRONT] = original[..., Face.DOWN]
        else:
            # Inverso para antihorario
            slice_view[..., Face.UP] = original[..., Face.BACK]
            slice_view[..., Face.BACK] = original[..., Face.DOWN]
            slice_view[..., Face.DOWN] = original[..., Face.FRONT]
            slice_view[..., Face.FRONT] = original[..., Face.UP]