# Tropical Luxury Villa

[English / All languages](README.md)

ap2332 與 OpenAI Codex 共同製作的 Blender 程序化建築專案。本專案含 AI 生成的程式碼、模型與渲染內容。

![泳池與別墅](renders/Swimming_Pool.png)

[下載 Blender 專案](https://github.com/ap2332/blender1/releases/download/v1.0.0/Tropical_Luxury_Villa.blend) · [觀看或下載 15 秒運鏡](https://github.com/ap2332/blender1/releases/download/v1.0.0/Tropical_Luxury_Villa_Golden_Hour.mp4) · [六張成圖](renders/)

## 檢視場景

以 Blender 5.3.1 開啟專案。場景包含兩層別墅、三間臥室、開放式客餐廳、無邊際泳池與熱帶庭園，使用程序化材質，無需下載外部素材。

- 第 1–360 格為黃金時刻環繞運鏡，每秒 24 格。按數字鍵盤 0 切換攝影機視角，按空白鍵播放。
- 跳至第 400 格可預覽夜間照明。此格位於影片範圍外。
- 在「09 | Photography」集合選擇其他攝影機，按 Ctrl + 數字鍵盤 0 切換構圖。

## 重建

把腳本放進獨立的空資料夾，於該目錄執行以下指令。腳本會寫入同名檔案，請先備份修改過的版本。

```sh
blender -b --factory-startup -P Blender_Build_Script.py -- build
```

移除最後的 `-- build` 可一併輸出六張 1920 × 1080 PNG。腳本建立運鏡關鍵格，影片另由 Cycles 逐格渲染並編成 H.264。發行版影片使用 12 採樣與 OptiX 降噪，專案預設為 96 採樣。

## 授權

[MIT-0](LICENSE-mit-0.md) OR [0BSD](LICENSE-0bsd.md) OR [CC0-1.0](LICENSE-cc0.md)
