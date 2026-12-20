"""Bài N2 - kiểm cấu trúc.  Chạy:  python kiem_tra.py   (kiểm starter/index.html và starter/css/style.css)
Kiểm thư mục khác:  python kiem_tra.py duong/dan/index.html
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cong_cu"))
try:
    from kiem_css import BaiKiemCss, DanhSachPhong
except ImportError:
    sys.exit("Không thấy cong_cu/kiem_css.py và cong_cu/kiem_html.py. Giữ nguyên thư mục cong_cu nằm cạnh thư mục bài tập.")

k = BaiKiemCss(__file__, "N2")
k.bo_khung(tieu_de="Lều Xanh - cho thuê đồ cắm trại")
k.dong_the()
k.long_nhau()
k.khong_dung_s05()
k.lien_ket_trong_trang()
k.chu_nguyen_van(["Bảng giá", "Khuyến mãi", "Lưu ý khi thuê"], "a", "Chữ của liên kết điều hướng giữ nguyên như đã viết", trong="nav")
k.nhom("HTML và tệp CSS")
k.co_lop("sold-out", "Hai hàng của món \"Hết hàng\" mang lớp sold-out", the="tr", chua_chu="Hết hàng", so=2)
k.co_tep_css()
k.lien_ket_css()
k.khong_css_trong_trang()
k.kiem_tep_css()
k.nhom("Các phần đề yêu cầu")
k.quy_tac("body", {"font-family": DanhSachPhong("Arial", "sans-serif", can_co_san=False), "line-height": "1.5",
                   "color": "#262626", "background-color": "#f7f9f4"}, "Thân trang: Arial, sans-serif; dòng cao 1.5; chữ #262626; nền #f7f9f4")
k.quy_tac(".site-name", {"font-size": "24px", "font-weight": "700", "color": "#1f5f3a"}, "Tên cửa hàng (.site-name): 24px, đậm 700, màu #1f5f3a")
k.quy_tac("nav a", {"color": "#1f5f3a", "text-decoration": "none"}, "Liên kết điều hướng: màu #1f5f3a, không gạch chân")
k.quy_tac(("nav", "nav a", "nav ul", "nav li"), {"text-transform": "uppercase"}, "Liên kết điều hướng hiện chữ in hoa bằng CSS")
k.quy_tac("th", {"text-align": "left", "color": "#1d3d2a", "background-color": "#e3efe6"}, "Ô tiêu đề bảng: căn trái, chữ #1d3d2a, nền #e3efe6")
k.quy_tac_hau_due("price", {"font-weight": "700", "color": "#9c3b16"}, "Giá trong bảng: đậm 700, màu #9c3b16, chọn theo vùng bảng",
                  to_tien=("table", "tbody", "tr", "section"))
k.khong_quy_tac(".price", "color", "Tô màu mọi .price, cả giá trong khung khuyến mãi", "Bộ chọn này đổi cả giá trong khung khuyến mãi; đề yêu cầu giữ nguyên giá đó.")
k.quy_tac(".sold-out", {"color": "#5c5c5c", "text-decoration": "line-through"}, "Hàng hết hàng: màu #5c5c5c, gạch ngang chữ")
k.ket_luan()
