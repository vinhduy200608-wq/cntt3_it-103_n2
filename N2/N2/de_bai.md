## N2. Bảng giá thuê đồ cắm trại

- Mức: Nâng cao (bắt buộc khi được giao)
- Mức AI: AI-0
- Kiến thức: màu, chữ, `text-transform`, `text-decoration` (Lesson 02); bộ chọn lớp, hậu duệ (Lesson 03)

**Bối cảnh.** Cửa hàng Lều Xanh cho thuê lều, bếp, túi ngủ theo ngày. Khách xem bảng giá trên điện thoại, hay hỏi lại món nào còn, món nào hết. Cùng lớp `price` được dùng cho giá trong bảng và giá trọn bộ ở khung khuyến mãi; chủ cửa hàng chỉ muốn đổi giá trong bảng, khung khuyến mãi giữ như hiện tại.

**Giao diện mẫu.** Trang hoàn thành phải trông như ảnh dưới đây (thanh trên cùng của ảnh là tên tab). Ảnh để đối chiếu; yêu cầu chấm vẫn theo đề.

Ở điện thoại (390 px):

![Giao diện mẫu N2, 390 px](mau/mau_390.png)

Ở máy tính (1280 px):

![Giao diện mẫu N2, 1280 px](mau/mau_1280.png)

**Yêu cầu.** Thêm lớp `sold-out` cho hai hàng (`tr`) của món đang "Hết hàng"; viết `css/style.css` (đã nối sẵn) để trang hiện như sau. Tự chọn bộ chọn; không dùng id.

- Thân trang: phông Arial, dự phòng họ chung không chân; dòng cao 1,5; chữ `#262626`; nền `#f7f9f4`.
- Tên cửa hàng (`site-name`): 24 px, đậm 700, màu `#1f5f3a`.
- Liên kết điều hướng: hiện chữ in hoa (mã HTML giữ nguyên), màu `#1f5f3a`, không gạch chân.
- Ô tiêu đề bảng: căn trái, chữ `#1d3d2a`, nền `#e3efe6`.
- Giá trong bảng: đậm 700, màu `#9c3b16`. Giá ở khung khuyến mãi không đổi.
- Hàng hết hàng (cả tên món, giá, tình trạng): màu chữ `#5c5c5c`, gạch ngang chữ, để khách thấy món này tạm không thuê được. Giá trong hàng này vẫn giữ màu `#9c3b16` ở mục trên.

Tệp phát: `N2.zip` (link sẽ gắn trên LMS).

**Đầu vào.** `starter/index.html`, `starter/css/style.css`.

**Đầu ra.** Hai tệp đã sửa. Kiểm ở ngăn Computed:

| Phần tử | Kiểu tính toán |
|---|---|
| "60.000 đồng" trong bảng | `color: rgb(156, 59, 22)`, `font-weight: 700` |
| "150.000 đồng" ở khung khuyến mãi | `color: rgb(38, 38, 38)`, `font-weight: 700` (đậm vì thẻ `strong`) |

**Tự kiểm.** Trong thư mục `N2`, chạy `python kiem_tra.py` (macOS, Linux: `python3 kiem_tra.py`).
