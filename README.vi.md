# Tropical Luxury Villa

[English / All languages](README.md)

Một dự án kiến trúc thủ tục trong Blender do ap2332 và OpenAI Codex thực hiện. Dự án có mã, mô hình và ảnh kết xuất do AI tạo.

![Hồ bơi và biệt thự](renders/Swimming_Pool.png)

[Tải dự án Blender](https://github.com/ap2332/blender1/releases/download/v1.0.0/Tropical_Luxury_Villa.blend) · [Xem hoặc tải đoạn chuyển động camera 15 giây](https://github.com/ap2332/blender1/releases/download/v1.0.0/Tropical_Luxury_Villa_Golden_Hour.mp4) · [Sáu ảnh kết xuất](renders/)

## Xem cảnh

Mở dự án bằng Blender 5.3.1. Cảnh gồm biệt thự hai tầng, ba phòng ngủ, phòng khách và phòng ăn không gian mở, hồ bơi vô cực và vườn nhiệt đới. Dự án dùng vật liệu thủ tục, không cần tải tài nguyên bên ngoài.

- Khung 1–360 là cảnh camera bay vòng trong giờ vàng ở 24 khung/giây. Nhấn phím 0 trên bàn phím số để vào góc nhìn camera và nhấn phím cách để phát.
- Chuyển đến khung 400 để xem trước ánh sáng ban đêm. Khung này nằm ngoài phạm vi video.
- Chọn camera khác trong bộ sưu tập «09 | Photography» rồi nhấn Ctrl + 0 trên bàn phím số để đổi bố cục.

## Dựng lại

Đặt tập lệnh vào một thư mục trống riêng rồi chạy lệnh dưới đây tại đó. Tập lệnh ghi đè tệp trùng tên; hãy sao lưu các tệp đã chỉnh sửa trước.

```sh
blender -b --factory-startup -P Blender_Build_Script.py -- build
```

Bỏ `-- build` ở cuối để xuất thêm sáu ảnh PNG 1920 × 1080. Tập lệnh tạo khung hình chính của camera; video được kết xuất từng khung bằng Cycles rồi mã hóa H.264. Video bản phát hành dùng 12 mẫu và khử nhiễu OptiX; mặc định của dự án là 96 mẫu.

## Giấy phép

[MIT-0](LICENSE-mit-0.md) OR [0BSD](LICENSE-0bsd.md) OR [CC0-1.0](LICENSE-cc0.md)
