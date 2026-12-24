## N4. Ba thẻ số liệu và hộp vé của thủy cung mini

- Mức: Nâng cao (bắt buộc khi được giao)
- Mức AI: AI-0
- Kiến thức: `flex-wrap`, `flex: 1 1 <kích thước cơ sở>`, `align-items` mặc định, trục chính đổi theo `flex-direction`, `justify-content` ở hộp cột (Lesson 01, Lesson 02, Lesson 03)

**Bối cảnh.** Thủy cung mini Sóng Biếc có ba thẻ số liệu với lượng chữ khác nhau và một hộp vé vào cửa. Chủ thủy cung muốn ba thẻ rộng bằng nhau và nằm một hàng trên máy tính; trên điện thoại hẹp thẻ phải tự xuống dòng, không bị ép nhỏ cho chữ dồn chật; thẻ cùng hàng luôn cao bằng nhau. Hộp vé cao cố định: tiêu đề ở trên cùng, nút "Mua vé" ở dưới cùng, nút chỉ rộng bằng chữ của nó.

**Giao diện mẫu.** Trang hoàn thành phải trông như ảnh dưới đây (thanh trên cùng của ảnh là tên tab). Ảnh để đối chiếu; yêu cầu chấm vẫn theo đề.

Ở điện thoại (390 px):

![Giao diện mẫu N4, 390 px](mau/mau_390.png)

Ở máy tính (1280 px):

![Giao diện mẫu N4, 1280 px](mau/mau_1280.png)

**Yêu cầu.** Sửa `css/style.css`:

| Bộ chọn | Hiển thị cần có |
|---|---|
| `.stats` | Hộp linh hoạt, ba thẻ cách nhau 1rem, hết chỗ thì thẻ xuống dòng; mỗi thẻ có kích thước cơ sở 10rem và nhận phần chỗ thừa của dòng, nên các thẻ cùng hàng rộng bằng nhau; không đổi `align-items` khỏi mặc định |
| `.ticket-box` | Hộp linh hoạt cao 14rem, các mục xếp thành cột; tiêu đề sát mép trên, nút sát mép dưới của vùng nội dung; nút không giãn ngang |

Viết `flex: 1 1 10rem` hay ba dòng `flex-grow`, `flex-shrink`, `flex-basis` đều được.

Tệp phát: `N4.zip` (link sẽ gắn trên LMS).

**Đầu vào.** `starter/index.html`, `starter/css/style.css`.

**Đầu ra.** Tệp `css/style.css` đã sửa và `tra_loi.md` ghi bề rộng, chiều cao của ba thẻ ở 390 px và 1280 px, và giải thích ngắn vì sao hai thẻ cùng hàng cao bằng nhau mà không phải đặt `height`. Đối chiếu: ở 390 px hai thẻ đầu cùng một hàng, mỗi thẻ rộng 171 px và cao 109.2 px, thẻ thứ ba xuống dòng, rộng 358 px và cao 86.8 px; ở 1280 px ba thẻ cùng một hàng, mỗi thẻ rộng 405.3 px và cao 86.8 px.

**Tự kiểm.** Trong thư mục `N4`, chạy `python kiem_tra.py`.
