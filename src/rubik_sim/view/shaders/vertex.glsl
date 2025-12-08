#version 330 core

// Atributos de entrada (vienen desde Python/VBO)
layout(location = 0) in vec3 aPos;     // Posición del vértice (x,y,z)
layout(location = 1) in vec3 aNormal;  // Hacia dónde apunta la cara

// Matrices de transformación (Uniforms)
uniform mat4 u_model;       // Mueve el cubito a su lugar (X,Y,Z)
uniform mat4 u_view;        // La cámara
uniform mat4 u_projection;  // La perspectiva (lente)

// Datos que enviaremos al Fragment Shader
out vec3 vNormal;

void main()
{
    // Pasamos la normal tal cual al siguiente paso
    vNormal = aNormal;
    
    // Calculamos la posición final en pantalla multiplicando matrices
    // Orden: Proyección * Vista * Modelo * PosiciónOriginal
    gl_Position = u_projection * u_view * u_model * vec4(aPos, 1.0);
}