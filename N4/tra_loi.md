# Trả lời bài N4

## 1. Bề rộng và chiều cao của ba thẻ `.stat-card`

Với `font-size` gốc mặc định `16 px` (`1rem = 16 px`), vùng nội dung của `main` (đã trừ `padding: 1rem` mỗi bên) có bề rộng `358 px` ở màn hình `390 px` và `1248 px` ở màn hình `1280 px`.

### Ở chiều rộng khung nhìn 390 px

| Thẻ | Hàng | Bề rộng | Chiều cao | Ghi chú |
|---|---:|---:|---:|---|
| Thẻ 1 (`126` / `loài cá nước ngọt`) | Hàng 1 | 171 px | 109.2 px | Nhãn nằm trên 1 dòng nhưng giãn cao bằng Thẻ 2 |
| Thẻ 2 (`2` / `lần cho cá ăn mỗi ngày`) | Hàng 1 | 171 px | 109.2 px | Nhãn xuống 2 dòng nên quyết định chiều cao hàng 1 |
| Thẻ 3 (`1` / `bể chạm tay`) | Hàng 2 | 358 px | 86.8 px | Xuống dòng riêng và nhận toàn bộ chỗ trống còn lại |

- Bề rộng trên hàng 1: vì `3 × 160 + 2 × 16 = 512 px > 358 px` nên chỉ xếp được 2 thẻ trên hàng đầu; mỗi thẻ nhận `(358 - 16) / 2 = 171 px`. Thẻ thứ ba xuống hàng hai và giãn hết `358 px` nhờ `flex-grow: 1`.
- Chiều cao: mỗi thẻ có viền trên dưới `2 px`, đệm trên dưới `24 px` (`0.75rem × 2`), `.stat-number` cao `38.4 px` (`32 px × 1.2`), mỗi dòng `.stat-label` cao `22.4 px` (`14 px × 1.6`). Do đó 1 dòng nhãn cao `86.8 px`, 2 dòng nhãn cao `109.2 px`.

### Ở chiều rộng khung nhìn 1280 px

| Thẻ | Hàng | Bề rộng | Chiều cao | Ghi chú |
|---|---:|---:|---:|---|
| Thẻ 1 (`126` / `loài cá nước ngọt`) | Hàng 1 | 405.3 px | 86.8 px | Cả ba thẻ cùng một hàng, nhãn 1 dòng |
| Thẻ 2 (`2` / `lần cho cá ăn mỗi ngày`) | Hàng 1 | 405.3 px | 86.8 px | Cả ba thẻ cùng một hàng, nhãn 1 dòng |
| Thẻ 3 (`1` / `bể chạm tay`) | Hàng 1 | 405.3 px | 86.8 px | Cả ba thẻ cùng một hàng, nhãn 1 dòng |

- Bề rộng: vì `512 px <= 1248 px` nên cả ba thẻ nằm cùng một hàng; mỗi thẻ rộng `(1248 - 2 × 16) / 3 = 1216 / 3 ≈ 405.3 px`.

## 2. Vì sao hai thẻ cùng hàng cao bằng nhau mà không cần đặt `height`

Khối `.stats` sử dụng `display: flex` (hướng mặc định `flex-direction: row`), nên trục chính nằm ngang và trục phụ nằm dọc. Thuộc tính `align-items` không bị thay đổi nên giữ giá trị mặc định là `stretch` (kéo giãn theo trục phụ). Khi `.stat-card` không đặt `height` cố định, mọi thẻ trên cùng một dòng flex sẽ tự động kéo giãn chiều cao bằng với thẻ có nội dung cao nhất trong hàng đó (như Thẻ 1 tự giãn từ `86.8 px` lên `109.2 px` để bằng Thẻ 2 ở màn hình `390 px`).
