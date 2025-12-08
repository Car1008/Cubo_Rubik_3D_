import numpy as np
from typing import Final, Tuple
from Cubo_Rubik_3D_.src.model.cube_types import Face, Color

class RubiksCube:
    """
    Representa el estado lógico de un Cubo Rubik 3x3x3 utilizando tensores NumPy.
    El estado se almacena en un array de dimensiones (3, 3, 3, 6).
    """

    def __init__(self) -> None:
        """Inicializa un nuevo Cubo Rubik en estado resuelto."""
        self._state: np.ndarray = np.zeros((3, 3, 3, 6), dtype=np.int8)
        self._initialize_solved_state()

    def _initialize_solved_state(self) -> None:
        """Pinta el cubo interno para que coincida con el estado resuelto."""
        self._state.fill(Color.BLACK)
        self._state[:, 2, :, Face.UP] = Color.WHITE
        self._state[:, 0, :, Face.DOWN] = Color.YELLOW
        self._state[0, :, :, Face.LEFT] = Color.GREEN
        self._state[2, :, :, Face.RIGHT] = Color.BLUE
        self._state[:, :, 2, Face.FRONT] = Color.RED
        self._state[:, :, 0, Face.BACK] = Color.ORANGE

    def get_state(self) -> np.ndarray:
        """Retorna una copia profunda del estado actual del cubo."""
        return self._state.copy()

    def rotate_face(self, face: Face, clockwise: bool = True) -> None:
        """
        Ejecuta una rotación de 90 grados en la cara especificada.
        Maneja tanto la traslación de los cubies como la permutación de sus caras.
        """
        # --- ROTACIONES EN EL EJE X (LEFT / RIGHT) ---
        if face in (Face.LEFT, Face.RIGHT):
            x_idx = 0 if face == Face.LEFT else 2
            # Para la cara IZQUIERDA (x=0), el giro horario es k=1 (regla mano derecha inversa al ver de frente)
            # Para la cara DERECHA (x=2), el giro horario es k=-1
            k = 1 if (face == Face.LEFT and clockwise) or (face == Face.RIGHT and not clockwise) else -1
            
            # 1. Rotación Posicional (Ejes Y-Z son 0 y 1 del slice)
            self._state[x_idx, :, :, :] = np.rot90(self._state[x_idx, :, :, :], k=k, axes=(0, 1))
            # 2. Permutación de Stickers
            self._permute_stickers_x_axis(x_idx, clockwise if face == Face.RIGHT else not clockwise)

        # --- ROTACIONES EN EL EJE Y (DOWN / UP) ---
        elif face in (Face.DOWN, Face.UP):
            y_idx = 0 if face == Face.DOWN else 2
            # Ajuste de dirección k según si miramos desde arriba o abajo
            k = 1 if (face == Face.DOWN and clockwise) or (face == Face.UP and not clockwise) else -1
            
            # 1. Rotación Posicional (Ejes X-Z son 0 y 1 del slice)
            self._state[:, y_idx, :, :] = np.rot90(self._state[:, y_idx, :, :], k=k, axes=(0, 1))
            # 2. Permutación de Stickers
            self._permute_stickers_y_axis(y_idx, clockwise if face == Face.UP else not clockwise)

        # --- ROTACIONES EN EL EJE Z (BACK / FRONT) ---
        elif face in (Face.BACK, Face.FRONT):
            z_idx = 0 if face == Face.BACK else 2
            k = 1 if (face == Face.BACK and clockwise) or (face == Face.FRONT and not clockwise) else -1
            
            # 1. Rotación Posicional (Ejes X-Y son 0 y 1 del slice)
            self._state[:, :, z_idx, :] = np.rot90(self._state[:, :, z_idx, :], k=k, axes=(0, 1))
            # 2. Permutación de Stickers
            self._permute_stickers_z_axis(z_idx, clockwise if face == Face.FRONT else not clockwise)

    # --- HELPERS DE PERMUTACIÓN DE STICKERS ---
    # Estos métodos cambian los colores de lugar. 
    # Ej: Si caunto se rota en X, lo que era la cara 'Arriba' pasa a ser 'Frente'.

    def _permute_stickers_x_axis(self, x_index: int, clockwise: bool) -> None:
        """Ciclo X: UP -> FRONT -> DOWN -> BACK -> UP"""
        slice_view = self._state[x_index, :, :, :]
        original = slice_view.copy()
        if clockwise:
            slice_view[..., Face.UP] = original[..., Face.FRONT]
            slice_view[..., Face.FRONT] = original[..., Face.DOWN]
            slice_view[..., Face.DOWN] = original[..., Face.BACK]
            slice_view[..., Face.BACK] = original[..., Face.UP]
        else:
            slice_view[..., Face.UP] = original[..., Face.BACK]
            slice_view[..., Face.BACK] = original[..., Face.DOWN]
            slice_view[..., Face.DOWN] = original[..., Face.FRONT]
            slice_view[..., Face.FRONT] = original[..., Face.UP]

    def _permute_stickers_y_axis(self, y_index: int, clockwise: bool) -> None:
        """Ciclo Y: FRONT -> RIGHT -> BACK -> LEFT -> FRONT"""
        slice_view = self._state[:, y_index, :, :]
        original = slice_view.copy()
        if clockwise:
            slice_view[..., Face.FRONT] = original[..., Face.RIGHT]
            slice_view[..., Face.RIGHT] = original[..., Face.BACK]
            slice_view[..., Face.BACK] = original[..., Face.LEFT]
            slice_view[..., Face.LEFT] = original[..., Face.FRONT]
        else:
            slice_view[..., Face.FRONT] = original[..., Face.LEFT]
            slice_view[..., Face.LEFT] = original[..., Face.BACK]
            slice_view[..., Face.BACK] = original[..., Face.RIGHT]
            slice_view[..., Face.RIGHT] = original[..., Face.FRONT]

    def _permute_stickers_z_axis(self, z_index: int, clockwise: bool) -> None:
        """Ciclo Z: UP -> RIGHT -> DOWN -> LEFT -> UP"""
        slice_view = self._state[:, :, z_index, :]
        original = slice_view.copy()
        if clockwise:
            slice_view[..., Face.UP] = original[..., Face.LEFT]
            slice_view[..., Face.LEFT] = original[..., Face.DOWN]
            slice_view[..., Face.DOWN] = original[..., Face.RIGHT]
            slice_view[..., Face.RIGHT] = original[..., Face.UP]
        else:
            slice_view[..., Face.UP] = original[..., Face.RIGHT]
            slice_view[..., Face.RIGHT] = original[..., Face.DOWN]
            slice_view[..., Face.DOWN] = original[..., Face.LEFT]
            slice_view[..., Face.LEFT] = original[..., Face.UP]