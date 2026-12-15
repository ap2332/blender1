# Tropical Luxury Villa

[English / All languages](README.md)

Um projeto de arquitetura procedural no Blender, feito por ap2332 e OpenAI Codex. Contém código, modelos e renderizações gerados por IA.

![Piscina e vila](renders/Swimming_Pool.png)

[Baixar o projeto Blender](https://github.com/ap2332/blender1/releases/download/v1.0.0/Tropical_Luxury_Villa.blend) · [Assistir ou baixar o movimento de câmera de 15 segundos](https://github.com/ap2332/blender1/releases/download/v1.0.0/Tropical_Luxury_Villa_Golden_Hour.mp4) · [Seis renderizações](renders/)

## Visualizar a cena

Abra o projeto no Blender 5.3.1. A cena inclui uma vila de dois andares, três quartos, sala de estar e jantar integradas, piscina de borda infinita e jardim tropical. Os materiais são procedurais; não é preciso baixar recursos externos.

- Os quadros 1–360 mostram uma órbita de câmera na hora dourada a 24 fps. Pressione 0 no teclado numérico para ver pela câmera e Espaço para reproduzir.
- Avance ao quadro 400 para pré-visualizar a iluminação noturna. Ele está fora do intervalo do vídeo.
- Escolha outra câmera na coleção “09 | Photography” e pressione Ctrl + 0 no teclado numérico para mudar a composição.

## Reconstrução

Coloque o script em uma pasta separada e vazia e execute nela o comando abaixo. O script sobrescreve arquivos com o mesmo nome; faça backup das versões modificadas primeiro.

```sh
blender -b --factory-startup -P Blender_Build_Script.py -- build
```

Remova o `-- build` final para também exportar seis PNGs de 1920 × 1080. O script cria os quadros-chave da câmera; o vídeo é renderizado quadro a quadro no Cycles e codificado em H.264. O vídeo publicado usa 12 amostras e redução de ruído OptiX; o projeto usa 96 amostras por padrão.

## Licença

[MIT-0](LICENSE-mit-0.md) OR [0BSD](LICENSE-0bsd.md) OR [CC0-1.0](LICENSE-cc0.md)
