# Archivo: run.py
import sys
import os

# 1. Agregamos la carpeta 'src' a la ruta de búsqueda de Python
current_dir = os.path.dirname(os.path.abspath(__file__))
src_path = os.path.join(current_dir, 'src')
sys.path.append(src_path)

print(f"Ruta src agregada: {src_path}")

try:
    # 2. Intentamos importar el cubo. 
    # NOTA: Ajusta esta línea según tus carpetas reales.
    
    # Si tu estructura es: src/rubik_sim/model/cube.py
    from rubik_sim.model.cube import RubiksCube
    from rubik_sim.model.cube_types import Face, Color
    
except ImportError:
    # Si tu estructura es: src/model/cube.py (sin la carpeta rubik_sim)
    print("⚠️ No encontré el paquete 'rubik_sim', intentando importar 'model' directo...")
    from model.cube import RubiksCube
    from model.cube_types import Face, Color

# 3. Probamos que funcione
print("\n--- INICIANDO PRUEBA DEL MOTOR ---")
mi_cubo = RubiksCube()
print("✅ ¡ÉXITO! Cubo creado en memoria.")

print("Estado inicial de la cara FRONTAL (centro):")
# Accedemos al cubie central de la cara frontal (X=1, Y=1, Z=2)
# El índice 4 corresponde a Face.FRONT
color_frente = mi_cubo.get_state()[1, 1, 2, Face.FRONT]
print(f"Color ID: {color_frente} (Debería ser 4 - ROJO)")

print("\nGirando cara DERECHA...")
mi_cubo.rotate_face(Face.RIGHT, clockwise=True)
print("✅ Giro completado sin errores.")