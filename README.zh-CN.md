# Tropical Luxury Villa

[English / All languages](README.md)

由 ap2332 与 OpenAI Codex 共同制作的 Blender 程序化建筑项目。本项目包含 AI 生成的代码、模型和渲染内容。

![泳池与别墅](renders/Swimming_Pool.png)

[下载 Blender 项目](https://github.com/ap2332/blender1/releases/download/v1.0.0/Tropical_Luxury_Villa.blend) · [观看或下载 15 秒运镜](https://github.com/ap2332/blender1/releases/download/v1.0.0/Tropical_Luxury_Villa_Golden_Hour.mp4) · [六张渲染图](renders/)

## 查看场景

使用 Blender 5.3.1 打开项目。场景包含两层别墅、三间卧室、开放式客餐厅、无边际泳池和热带庭院，使用程序化材质，无需下载外部素材。

- 第 1–360 帧是黄金时刻环绕运镜，每秒 24 帧。按数字小键盘 0 切换到摄像机视角，按空格播放。
- 跳至第 400 帧可预览夜间照明。该帧不在视频范围内。
- 在「09 | Photography」集合中选择其他摄像机，按 Ctrl + 数字小键盘 0 切换构图。

## 重新构建

将脚本放入单独的空文件夹，在该目录运行以下命令。脚本会覆盖同名文件，请先备份已修改的版本。

```sh
blender -b --factory-startup -P Blender_Build_Script.py -- build
```

移除末尾的 `-- build` 可同时导出六张 1920 × 1080 PNG。脚本创建摄像机关键帧；视频由 Cycles 逐帧渲染并编码为 H.264。发行版视频使用 12 个采样与 OptiX 降噪，项目默认使用 96 个采样。

## 许可

[MIT-0](LICENSE-mit-0.md) OR [0BSD](LICENSE-0bsd.md) OR [CC0-1.0](LICENSE-cc0.md)
