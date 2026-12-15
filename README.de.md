# Tropical Luxury Villa

[English / All languages](README.md)

Ein Projekt für prozedurale Architektur in Blender von ap2332 und OpenAI Codex. Es enthält KI-generierten Code, Modelle und Renderings.

![Pool und Villa](renders/Swimming_Pool.png)

[Blender-Projekt herunterladen](https://github.com/ap2332/blender1/releases/download/v1.0.0/Tropical_Luxury_Villa.blend) · [15-sekündige Kamerafahrt ansehen oder herunterladen](https://github.com/ap2332/blender1/releases/download/v1.0.0/Tropical_Luxury_Villa_Golden_Hour.mp4) · [Sechs Renderings](renders/)

## Szene ansehen

Öffne das Projekt in Blender 5.3.1. Die Szene umfasst eine zweistöckige Villa, drei Schlafzimmer, einen offenen Wohn- und Essbereich, einen Infinity-Pool und einen tropischen Garten. Sie verwendet prozedurale Materialien; externe Ressourcen müssen nicht heruntergeladen werden.

- Die Frames 1–360 zeigen eine Kamerafahrt um die Villa zur goldenen Stunde mit 24 fps. Drücke Ziffernblock 0 für die Kameraansicht und die Leertaste für die Wiedergabe.
- Springe zu Frame 400 für eine Vorschau der Nachtbeleuchtung. Dieser Frame liegt außerhalb des Videos.
- Wähle eine andere Kamera in der Sammlung „09 | Photography“ und drücke Strg + Ziffernblock 0, um die Bildkomposition zu wechseln.

## Neu erstellen

Lege das Skript in einen separaten leeren Ordner und führe dort den folgenden Befehl aus. Das Skript überschreibt gleichnamige Dateien; sichere geänderte Versionen zuerst.

```sh
blender -b --factory-startup -P Blender_Build_Script.py -- build
```

Entferne das abschließende `-- build`, um außerdem sechs PNGs mit 1920 × 1080 zu exportieren. Das Skript erstellt die Kamera-Keyframes; das Video wird in Cycles Bild für Bild gerendert und als H.264 kodiert. Das veröffentlichte Video verwendet 12 Samples und OptiX-Entrauschung; das Projekt verwendet standardmäßig 96 Samples.

## Lizenz

[MIT-0](LICENSE-mit-0.md) OR [0BSD](LICENSE-0bsd.md) OR [CC0-1.0](LICENSE-cc0.md)
