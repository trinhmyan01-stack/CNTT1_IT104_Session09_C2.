"""Bài N4 - kiểm cấu trúc.  Chạy:  python kiem_tra.py   (kiểm starter/index.html và starter/css/style.css)
Kiểm thư mục khác:  python kiem_tra.py duong/dan/index.html
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cong_cu"))
try:
    from kiem_css import BaiKiemCss
except ImportError:
    sys.exit("Không thấy cong_cu/kiem_css.py và cong_cu/kiem_html.py. Giữ nguyên thư mục cong_cu nằm cạnh thư mục bài tập.")

k = BaiKiemCss(__file__, "N4")
k.bo_khung(tieu_de="Thủy cung mini Sóng Biếc")
k.dong_the()
k.long_nhau()
k.khong_dung_s05()
k.co_tep_css()
k.lien_ket_css()
k.khong_css_trong_trang()
k.nhom("Tệp css/style.css")
k.kiem_tep_css_s10()
k.nhom("Ba thẻ số liệu")
k.hop_linh_hoat(".stats", "Khối số liệu là hộp linh hoạt, có đúng ba thẻ, cách nhau 1rem", mong={"gap": "1rem"}, con=".stat-card", so_con=3)
k.hop_huong_dong(".stats", "Ba thẻ tự xuống dòng khi hết chỗ (flex-wrap: wrap)", huong="row", dong="wrap")
k.phan_tu_co_gian(".stat-card", "Mỗi thẻ có kích thước cơ sở 10rem và nhận chỗ thừa của dòng (flex: 1 1 10rem)", gian_toi_thieu=1, co_so="10rem", so=3)
k.khong_dat_thuoc_tinh(".stat-card", ["width"], "Thẻ không có bề rộng cố định", "Các thẻ cùng hàng rộng bằng nhau nhờ hệ số giãn và kích thước cơ sở, không nhờ bề rộng cố định.")
k.khong_gia_tri_s09(".stats", "align-items", ["flex-start", "flex-end", "center", "baseline"], "Ba thẻ cao bằng nhau (không đổi align-items khỏi stretch)",
                    "Thẻ cùng hàng cao bằng nhau là hành vi mặc định của hộp linh hoạt.")
k.nhom("Hộp vé vào cửa")
k.hop_linh_hoat(".ticket-box", "Hộp vé là hộp linh hoạt cao 14rem: ba mục xếp cột, dồn mục đầu lên trên, mục cuối xuống dưới, không giãn ngang",
                mong={"justify-content": "space-between", "align-items": "flex-start", "height": "14rem"}, con=("h2", ".ticket-price", ".buy-link"), so_con=3)
k.hop_huong_dong(".ticket-box", "Ba mục xếp thành cột dọc (flex-direction: column)", huong="column")
k.ket_luan()
