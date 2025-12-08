#version 330 core

out vec4 FragColor;
in vec3 vNormal;

// Recibimos los 6 colores actuales del cubie desde Python
// Orden del array: UP, DOWN, LEFT, RIGHT, FRONT, BACK
uniform vec3 u_faceColors[6]; 

void main()
{
    vec3 color = vec3(0.0); // Negro por defecto (interior)
    float epsilon = 0.5;

    // Lógica: Si la normal apunta hacia arriba (Y > 0.5), usa el color UP
    // Si apunta a la derecha (X > 0.5), usa el color RIGHT, etc.
    
    if      (vNormal.y >  epsilon) color = u_faceColors[0]; // UP
    else if (vNormal.y < -epsilon) color = u_faceColors[1]; // DOWN
    else if (vNormal.x < -epsilon) color = u_faceColors[2]; // LEFT
    else if (vNormal.x >  epsilon) color = u_faceColors[3]; // RIGHT
    else if (vNormal.z >  epsilon) color = u_faceColors[4]; // FRONT
    else if (vNormal.z < -epsilon) color = u_faceColors[5]; // BACK

    FragColor = vec4(color, 1.0);
}