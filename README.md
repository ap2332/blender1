# Tropical Luxury Villa

[繁體中文（台灣）](README.zh-TW.md) · [简体中文（中国）](README.zh-CN.md) · [Español](README.es.md) · [Deutsch](README.de.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Português (Brasil)](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [العربية](README.ar.md) · [Bahasa Indonesia](README.id.md) · [Tiếng Việt](README.vi.md) · [Türkçe](README.tr.md)

A procedural architecture project in Blender by ap2332 and OpenAI Codex. This project contains AI-generated code, models, and renders.

![Pool and villa](renders/Swimming_Pool.png)

[Download the Blender project](https://github.com/ap2332/blender1/releases/download/v1.0.0/Tropical_Luxury_Villa.blend) · [Watch or download the 15-second camera move](https://github.com/ap2332/blender1/releases/download/v1.0.0/Tropical_Luxury_Villa_Golden_Hour.mp4) · [Six renders](renders/)

## Viewing the scene

Open the project in Blender 5.3.1. The scene includes a two-story villa, three bedrooms, an open-plan living and dining area, an infinity pool, and a tropical garden. It uses procedural materials, with no external assets to download.

- Frames 1–360 are a golden-hour camera orbit at 24 fps. Press Numpad 0 for the camera view and Space to play.
- Jump to frame 400 to preview nighttime lighting. This frame is outside the video range.
- Select another camera in the “09 | Photography” collection and press Ctrl + Numpad 0 to switch compositions.

## Rebuilding

Put the script in a separate empty folder and run the following command there. The script overwrites files with the same names; back up modified versions first.

```sh
blender -b --factory-startup -P Blender_Build_Script.py -- build
```

Remove the final `-- build` to also export six 1920 × 1080 PNGs. The script creates the camera keyframes; the video is rendered frame by frame in Cycles and encoded as H.264. The release video uses 12 samples and OptiX denoising; the project defaults to 96 samples.

## License

[MIT-0](LICENSE-mit-0.md) OR [0BSD](LICENSE-0bsd.md) OR [CC0-1.0](LICENSE-cc0.md)

These licensing options apply only to original material that https://github.com/ap2332 has the right to license. Third-party code, data, assets, and notices retain their existing terms.
