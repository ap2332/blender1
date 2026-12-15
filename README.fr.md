# Tropical Luxury Villa

[English / All languages](README.md)

Un projet d’architecture procédurale dans Blender, réalisé par ap2332 et OpenAI Codex. Il contient du code, des modèles et des rendus générés par IA.

![Piscine et villa](renders/Swimming_Pool.png)

[Télécharger le projet Blender](https://github.com/ap2332/blender1/releases/download/v1.0.0/Tropical_Luxury_Villa.blend) · [Regarder ou télécharger le mouvement de caméra de 15 secondes](https://github.com/ap2332/blender1/releases/download/v1.0.0/Tropical_Luxury_Villa_Golden_Hour.mp4) · [Six rendus](renders/)

## Voir la scène

Ouvrez le projet dans Blender 5.3.1. La scène comprend une villa à deux étages, trois chambres, un séjour et une salle à manger ouverts, une piscine à débordement et un jardin tropical. Les matériaux sont procéduraux : aucune ressource externe n’est à télécharger.

- Les images 1 à 360 montrent un travelling circulaire à l’heure dorée, à 24 images/s. Appuyez sur 0 au pavé numérique pour passer à la caméra, puis sur Espace pour lancer la lecture.
- Passez à l’image 400 pour prévisualiser l’éclairage nocturne. Elle est en dehors de la plage de la vidéo.
- Choisissez une autre caméra dans la collection « 09 | Photography », puis appuyez sur Ctrl + 0 du pavé numérique pour changer de cadrage.

## Reconstruire le projet

Placez le script dans un dossier vide distinct et lancez-y la commande suivante. Le script écrase les fichiers de même nom : sauvegardez d’abord les versions modifiées.

```sh
blender -b --factory-startup -P Blender_Build_Script.py -- build
```

Retirez le `-- build` final pour exporter également six PNG de 1920 × 1080. Le script crée les images clés de la caméra ; la vidéo est rendue image par image dans Cycles puis encodée en H.264. La vidéo publiée utilise 12 échantillons et le débruitage OptiX ; le projet est réglé par défaut sur 96 échantillons.

## Licence

[MIT-0](LICENSE-mit-0.md) OR [0BSD](LICENSE-0bsd.md) OR [CC0-1.0](LICENSE-cc0.md)
