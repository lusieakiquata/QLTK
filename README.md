# QLTK — Quản Lý Tài Khoản (HTTH Manager)

Ứng dụng desktop nhỏ gọn viết bằng Python/Tkinter để quản lý danh sách tài khoản game: xem tất cả tài khoản trong một bảng, thêm tài khoản mới (kèm server và kích thước cửa sổ mong muốn) và lưu trực tiếp vào file `data.csv`.

<p align="center">
  <img src="logo.png" alt="QLTK logo" width="200">
</p>

## Tính năng hiện có

- **Bảng tài khoản**: hiển thị STT, ID, tài khoản, server, kích thước và trạng thái cho mọi dòng trong `data.csv`.
- **Thêm tài khoản**: nhập tài khoản, mật khẩu, chọn server (S1 Merry, S2 Sunny, S3 Red Force, S4 orojackson), chỉnh chiều rộng/chiều cao cửa sổ — danh sách và file CSV được cập nhật ngay.
- **ID tự tăng**: ID mới luôn bằng `max(id) + 1`.
- **Lưu bền**: mọi thay đổi được ghi lại vào `data.csv` (UTF-8, phân cách dấu phẩy).
- **Logo riêng** hiển thị trong cửa sổ.

## Công nghệ

| Thành phần | Thư viện |
|---|---|
| Giao diện | `tkinter` / `ttk` (có sẵn trong Python) |
| Xử lý dữ liệu | `pandas` |
| Hình ảnh | `Pillow` (PIL) |

## Cấu trúc dự án

```
QLTK/
├── QL.py         # Toàn bộ ứng dụng (UI + xử lý dữ liệu)
├── data.csv      # Dữ liệu tài khoản (id, tk, mk, server, width, height)
└── logo.png      # Logo hiển thị trong ứng dụng
```

## Cài đặt và chạy

Yêu cầu: Python 3.9+ (đã kèm Tkinter).

```bash
pip install -r requirements.txt
python QL.py
```

> Chạy lệnh trong thư mục chứa `QL.py`, `data.csv` và `logo.png` — chương trình đọc hai file này theo đường dẫn tương đối.

## Định dạng `data.csv`

```csv
id,tk,mk,server,width,height
101,example_user,example_pass,S3 Red Force,300,350
```

| Cột | Ý nghĩa |
|---|---|
| `id` | Mã tài khoản (tự tăng khi thêm) |
| `tk` | Tên đăng nhập |
| `mk` | Mật khẩu |
| `server` | Server game (S1 Merry / S2 Sunny / S3 Red Force / S4 orojackson) |
| `width`, `height` | Kích thước cửa sổ game mong muốn khi mở tài khoản |

## Giới hạn & ghi chú

- **Mật khẩu lưu dạng văn bản thường** trong `data.csv` — chỉ nên dùng trên máy cá nhân; không commit dữ liệu tài khoản thật lên repo công khai.
- Các nút **Sửa / Xóa / Mở tất cả / Đăng nhập / Đóng** đã có giao diện nhưng chưa gắn chức năng (đang phát triển).
- Kiểm tra dữ liệu nhập còn đơn giản (chưa validate server rỗng hoặc kích thước không phải số).

## Hướng phát triển

- Hoàn thiện Sửa / Xóa tài khoản và ghi lại CSV.
- Nút **Mở tất cả**: mở lần lượt các cửa sổ game theo server và kích thước đã lưu.
- **Đăng nhập**: tự động điền tài khoản/mật khẩu vào cửa sổ game.
- Mã hóa hoặc che mật khẩu khi lưu trữ.
