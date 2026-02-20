# Probar Pygame: crear versión del juego Cat Hand con Pygame

## Descripción

Explorar la posibilidad de crear una versión del juego **Cat Hand** utilizando **Pygame** como alternativa a la versión actual basada en WebAssembly/AssemblyScript.

## Objetivo

Crear un prototipo funcional del juego de la pata de gato (clicker) usando Pygame que incluya:

- [x] Configurar el entorno de desarrollo con Python y Pygame
- [x] Crear la ventana principal del juego
- [x] Implementar la mecánica de clicker (detectar clics del ratón)
- [x] Agregar gráficos de la pata de gato (generados con Pygame draw)
- [x] Implementar el sistema de puntuación
- [x] Agregar efectos visuales al hacer clic (partículas + animación de la pata)
- [ ] Agregar efectos de sonido

## Justificación

Pygame permite:
- Desarrollo rápido de prototipos de juegos en Python
- Fácil distribución multiplataforma (Windows, macOS, Linux)
- Amplia comunidad y documentación
- Buena opción para juegos 2D simples como este

## Requisitos técnicos

- Python 3.8+
- Pygame 2.x
- Estructura del proyecto:
  ```
  pygame_version/
  ├── main.py
  ├── assets/
  │   ├── images/
  │   └── sounds/
  └── requirements.txt
  ```

## Cómo ejecutar

```bash
cd pygame_version
pip install -r requirements.txt
python main.py
```

## Criterios de aceptación

1. El juego se ejecuta sin errores con `python main.py`
2. Se puede hacer clic en la pata del gato y se incrementa un contador
3. Hay feedback visual al hacer clic (partículas y animación de escala)
4. El juego mantiene un framerate estable (60 FPS)
