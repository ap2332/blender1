# Tropical Luxury Villa

[English / All languages](README.md)

Un proyecto de arquitectura procedural en Blender creado por ap2332 y OpenAI Codex. Incluye código, modelos y renderizados generados por IA.

![Piscina y villa](renders/Swimming_Pool.png)

[Descargar el proyecto de Blender](https://github.com/ap2332/blender1/releases/download/v1.0.0/Tropical_Luxury_Villa.blend) · [Ver o descargar el recorrido de cámara de 15 segundos](https://github.com/ap2332/blender1/releases/download/v1.0.0/Tropical_Luxury_Villa_Golden_Hour.mp4) · [Seis renderizados](renders/)

## Ver la escena

Abre el proyecto en Blender 5.3.1. La escena incluye una villa de dos plantas, tres dormitorios, sala y comedor abiertos, una piscina infinita y un jardín tropical. Usa materiales procedurales y no requiere descargar recursos externos.

- Los fotogramas 1–360 muestran una órbita de cámara durante la hora dorada a 24 FPS. Pulsa 0 en el teclado numérico para ver la cámara y Espacio para reproducir.
- Salta al fotograma 400 para previsualizar la iluminación nocturna. Está fuera del intervalo del vídeo.
- Elige otra cámara en la colección «09 | Photography» y pulsa Ctrl + 0 del teclado numérico para cambiar de composición.

## Reconstrucción

Coloca el script en una carpeta vacía independiente y ejecuta allí el siguiente comando. El script sobrescribe archivos con el mismo nombre; antes haz una copia de los que hayas modificado.

```sh
blender -b --factory-startup -P Blender_Build_Script.py -- build
```

Quita el `-- build` final para exportar también seis PNG de 1920 × 1080. El script crea los fotogramas clave; el vídeo se renderiza fotograma a fotograma en Cycles y se codifica en H.264. El vídeo publicado usa 12 muestras y reducción de ruido OptiX; el proyecto usa 96 muestras por defecto.

## Licencia

[MIT-0](LICENSE-mit-0.md) OR [0BSD](LICENSE-0bsd.md) OR [CC0-1.0](LICENSE-cc0.md)
