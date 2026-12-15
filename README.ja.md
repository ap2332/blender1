# Tropical Luxury Villa

[English / All languages](README.md)

ap2332 と OpenAI Codex が共同制作した Blender のプロシージャル建築プロジェクトです。AI で生成されたコード、モデル、レンダリングを含みます。

![プールとヴィラ](renders/Swimming_Pool.png)

[Blender プロジェクトをダウンロード](https://github.com/ap2332/blender1/releases/download/v1.0.0/Tropical_Luxury_Villa.blend) · [15 秒のカメラワークを見る／ダウンロードする](https://github.com/ap2332/blender1/releases/download/v1.0.0/Tropical_Luxury_Villa_Golden_Hour.mp4) · [6 枚のレンダリング画像](renders/)

## シーンを見る

Blender 5.3.1 でプロジェクトを開きます。二階建てのヴィラ、寝室 3 室、開放的なリビングとダイニング、インフィニティプール、熱帯の庭園を収録しています。プロシージャルマテリアルを使用しており、外部素材のダウンロードは不要です。

- 1～360 フレームは、ゴールデンアワーにヴィラを周回する 24 fps のカメラワークです。テンキーの 0 でカメラビューに切り替え、スペースキーで再生します。
- 400 フレームに移動すると夜間照明を確認できます。このフレームは動画の範囲外です。
- 「09 | Photography」コレクションで別のカメラを選び、Ctrl + テンキーの 0 で構図を切り替えます。

## 再構築

スクリプトを別の空フォルダーに置き、その中で以下のコマンドを実行します。同名ファイルが上書きされるので、編集済みのファイルは先にバックアップしてください。

```sh
blender -b --factory-startup -P Blender_Build_Script.py -- build
```

末尾の `-- build` を外すと、1920 × 1080 の PNG も 6 枚書き出します。カメラのキーフレームはスクリプトが作成し、動画は Cycles でフレームごとにレンダリングして H.264 でエンコードします。リリース動画は 12 サンプルと OptiX のノイズ除去を使用し、プロジェクトの既定値は 96 サンプルです。

## ライセンス

[MIT-0](LICENSE-mit-0.md) OR [0BSD](LICENSE-0bsd.md) OR [CC0-1.0](LICENSE-cc0.md)
