# Tropical Luxury Villa

[English / All languages](README.md)

Un progetto di architettura procedurale in Blender di ap2332 e OpenAI Codex. Contiene codice, modelli e rendering generati con l’IA.

![Piscina e villa](renders/Swimming_Pool.png)

[Scarica il progetto Blender](https://github.com/ap2332/blender1/releases/download/v1.0.0/Tropical_Luxury_Villa.blend) · [Guarda o scarica il movimento di camera di 15 secondi](https://github.com/ap2332/blender1/releases/download/v1.0.0/Tropical_Luxury_Villa_Golden_Hour.mp4) · [Sei rendering](renders/)

## Visualizzare la scena

Apri il progetto in Blender 5.3.1. La scena comprende una villa su due piani, tre camere da letto, soggiorno e sala da pranzo aperti, piscina a sfioro e giardino tropicale. Usa materiali procedurali e non richiede il download di risorse esterne.

- I fotogrammi 1–360 mostrano un’orbita della camera nell’ora dorata a 24 fps. Premi 0 sul tastierino numerico per la vista della camera e Spazio per riprodurre.
- Passa al fotogramma 400 per vedere l’illuminazione notturna. È fuori dall’intervallo del video.
- Seleziona un’altra camera nella raccolta «09 | Photography» e premi Ctrl + 0 sul tastierino numerico per cambiare inquadratura.

## Ricostruzione

Metti lo script in una cartella vuota separata ed esegui lì il comando seguente. Lo script sovrascrive i file con lo stesso nome: prima esegui una copia di quelli modificati.

```sh
blender -b --factory-startup -P Blender_Build_Script.py -- build
```

Rimuovi il `-- build` finale per esportare anche sei PNG da 1920 × 1080. Lo script crea i fotogrammi chiave; il video viene elaborato fotogramma per fotogramma con Cycles e codificato in H.264. Il video pubblicato usa 12 campioni e la riduzione del rumore OptiX; il progetto è impostato a 96 campioni.

## Licenza

[MIT-0](LICENSE-mit-0.md) OR [0BSD](LICENSE-0bsd.md) OR [CC0-1.0](LICENSE-cc0.md)
