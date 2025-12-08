# Cubo_Rubik_3D_
En este contenedor estará comprimido todo el desarrollo del proyecto de crear un simulador en Python de un cubo Rubik 3d..


organigrama:
Cubo_Rubik_3D_/              <-- Carpeta raíz actual
├── .gitignore               <-- Archivos temporales de python, y demas (no se sube al repositorio)
├── README.md                <-- Este ARCHIVO
├── mypy.ini                 <-- Configuración de tipos 
├── pyproject.toml           <-- Dependencias del proyecto
└── src/                     <-- Carpeta principal de código fuente
    └── rubik_sim/           <-- Nombre de tu paquete Python 
        ├── __init__.py      <-- Archivo vacío para marcarlo como paquete
        ├── main.py          <-- Punto de entrada (donde corre el programa)
        ├── config.py        <-- Constantes globales
        │
        ├── model/           <-- [CAPA MODELO - Lógica Matemática]
        │   ├── __init__.py
        │   ├── cube.py      <-- Clase RubiksCube (NumPy)
        │   └── types.py     <-- Enums de Color y Face
        │
        ├── view/            <-- [CAPA VISTA - OpenGL/Qt]
        │   ├── __init__.py
        │   ├── gl_widget.py <-- Widget de PySide6
        │   ├── renderer.py  
        │   ├── camera.py
        │   └── shaders/     <-- Carpeta para código GLSL
        │       ├── vertex.glsl
        │       └── fragment.glsl
        │
        ├── controller/      <-- [CAPA CONTROLADOR - Inputs]
        │   ├── __init__.py
        │   └── input_manager.py
        │
        └── assets/          <-- Iconos o recursos extra