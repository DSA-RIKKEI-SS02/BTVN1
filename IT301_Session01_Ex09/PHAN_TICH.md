# Phân Tích và Thiết Kế Giải Pháp - Bài 9: Khung Giờ Cao Điểm Đặt Hàng Shopee

## 1. Phân tích Input / Output

### 1.1. Hàm `parse_hour(text)`
* **Đầu vào:** `text` (`str` - chuỗi biểu diễn thời gian đặt hàng).
* **Đầu ra:** `int` (số nguyên từ `0` đến `23`) nếu hợp lệ, hoặc `None` nếu không hợp lệ.
* **Các trường hợp:**
  * *Trường hợp thường:* `"20:15"` $\rightarrow$ `20`.
  * *Bẫy 1 (Thừa khoảng trắng):* `" 09:05 "` $\rightarrow$ cắt khoảng trắng hai đầu còn `"09:05"` $\rightarrow$ trả về `9`.
  * *Bẫy 2 (Sai định dạng / ngoài khoảng):* `"24:10"` (giờ > 23), `"07:60"` (phút > 59), `"9:05"` (thiếu số 0 ở đầu, độ dài $\neq 5$), `"ab:cd"` (không phải số), `""` (chuỗi rỗng) $\rightarrow$ đều trả về `None` (không ném lỗi `ValueError`).

### 1.2. Hàm `count_by_hour(times)`
* **Đầu vào:** `times` (`list[str]` - danh sách các chuỗi thời gian đặt đơn trong ngày).
* **Đầu ra:** `tuple(list[int], int)` gồm danh sách có đúng 24 số nguyên (tương ứng số đơn từ giờ 0 đến 23) và số lượng dòng lỗi bị bỏ qua.
* **Các trường hợp:**
  * *Trường hợp thường & Bẫy 1, 2:* Tăng `counts[h]` lên 1 với các chuỗi hợp lệ; tăng biến đếm lỗi lên 1 với các chuỗi trả về `None`.
  * *Bẫy 5 (Danh sách rỗng / toàn lỗi):* Trả về `([0, 0, ..., 0], n)` với `n` là số dòng lỗi (`0` nếu list rỗng).

### 1.3. Hàm `peak_hour_message(times)`
* **Đầu vào:** `times` (`list[str]`).
* **Đầu ra:** `str` (chuỗi thông báo kết quả cho người bán).
* **Các trường hợp:**
  * *Trường hợp thường:* `"Giờ cao điểm: 20:00 - 20:59 (3 đơn). Bỏ qua 3 dòng lỗi."`
  * *Bẫy 3 (Hai khung giờ có số đơn bằng nhau):* Ví dụ giờ 8 và giờ 13 đều có 2 đơn $\rightarrow$ ưu tiên khung giờ sớm hơn: `"Giờ cao điểm: 08:00 - 08:59 (2 đơn). Bỏ qua 0 dòng lỗi."`
  * *Bẫy 4 (Giờ một chữ số):* Giờ 0 hoặc giờ 8 được định dạng đủ 2 chữ số (`00:00 - 00:59`, `08:00 - 08:59`).
  * *Bẫy 5 (Không có đơn hợp lệ):* `"Chưa có đơn hàng hợp lệ. Bỏ qua 2 dòng lỗi."`

---

## 2. Thiết kế giải pháp

* **Vì sao 24 ô đếm đủ để tìm giờ cao điểm mà không cần lưu từng đơn?**
  Bài toán chỉ yêu cầu thống kê *số lượng* đơn theo từng khung giờ tròn (từ `0` đến `23`), không cần truy xuất chi tiết từng đơn hàng hay phút đặt cụ thể sau khi đã phân loại. Do một ngày chỉ có cố định 24 khung giờ, ta chỉ cần một mảng `counts` kích thước 24 để cộng dồn tần suất. Điều này giúp loại bỏ hoàn toàn việc lưu trữ hàng trăm nghìn bản ghi vào bộ nhớ.

* **Trạng thái 24 ô đếm sau khi xử lý danh sách mẫu trong kịch bản chạy thử:**
  Với danh sách mẫu `["20:15", " 09:05 ", "20:47", "13:30", "24:10", "21:02", "07:60", "ab:cd", "20:00"]` (6 đơn hợp lệ, 3 dòng lỗi):
  * `counts[9] = 1` (từ `" 09:05 "`)
  * `counts[13] = 1` (từ `"13:30"`)
  * `counts[20] = 3` (từ `"20:15"`, `"20:47"`, `"20:00"`)
  * `counts[21] = 1` (từ `"21:02"`)
  * *(Các ô còn lại đều bằng `0`)*

---

## 3. Các bước kiểm tra trong `parse_hour(text)`

1. Kiểm tra kiểu dữ liệu đầu vào có phải chuỗi (`str`) không.
2. Dùng `.strip()` để loại bỏ khoảng trắng thừa ở hai đầu chuỗi.
3. Kiểm tra độ dài chuỗi sau khi strip phải đúng bằng `5` (`len(s) == 5`) và ký tự ở vị trí giữa phải là dấu hai chấm (`s[2] == ":"`).
4. Tách 2 ký tự đầu (`hour_str`) và 2 ký tự cuối (`min_str`), kiểm tra cả hai đều chỉ chứa ký tự số thông qua `.isdigit()`.
5. Ép kiểu sang số nguyên `int()` và kiểm tra khoảng hợp lệ: `0 <= hour <= 23` và `0 <= minute <= 59`.

**Vì sao phải kiểm tra độ dài, dấu `:` và `.isdigit()` trước khi gọi `int()`?**
* Nếu gọi `int()` trực tiếp trên chuỗi chứa chữ cái hoặc ký tự lạ (như `"ab:cd"`), Python sẽ ném ngoại lệ `ValueError` làm sập chương trình.
* Ngay cả khi chuỗi có ký tự số, nếu không kiểm tra độ dài và `.isdigit()`, các chuỗi có dấu âm/dương như `"-1:00"`, `"+9:05"` hay khoảng trắng ở giữa như `" 9:05"` vẫn có thể vượt qua hàm `int()` mà không báo lỗi, dẫn đến sai lệch dữ liệu nghiệp vụ.

---

## 4. Mã giả cho `peak_hour_message(times)`

```text
HÀM peak_hour_message(times):
    counts, invalid_count <- count_by_hour(times)
    max_orders <- 0
    peak_h <- -1

    // Duyệt tuần tự từ giờ sớm nhất (0) đến muộn nhất (23)
    LẶP h TỪ 0 ĐẾN 23:
        NẾU counts[h] > max_orders THÌ   // <-- Dùng dấu '>' nghiêm ngặt
            max_orders <- counts[h]
            peak_h <- h
        KẾT THÚC NẾU
    KẾT THÚC LẶP

    NẾU max_orders == 0 THÌ
        TRẢ VỀ "Chưa có đơn hàng hợp lệ. Bỏ qua " + invalid_count + " dòng lỗi."
    KẾT THÚC NẾU

    TRẢ VỀ định_dạng("Giờ cao điểm: {:02d}:00 - {:02d}:59 ({} đơn). Bỏ qua {} dòng lỗi.",
                     peak_h, peak_h, max_orders, invalid_count)
KẾT THÚC HÀM
```

* **Điểm bảo đảm chọn khung giờ sớm hơn khi bằng nhau:** Vòng lặp duyệt `h` tăng dần từ `0` đến `23` kết hợp với điều kiện so sánh nghiêm ngặt `counts[h] > max_orders`. Khi gặp một khung giờ phía sau có số đơn *bằng* `max_orders`, điều kiện `>` trả về `False` nên `peak_h` vẫn giữ nguyên khung giờ sớm hơn đã ghi nhận trước đó.

---

## 5. Mở rộng: Tìm thêm khung giờ vắng nhất (có ít nhất 1 đơn)

* **Cần thêm gì vào thiết kế?**
  Không cần tạo thêm mảng hay cấu trúc dữ liệu mới. Ngay trong vòng lặp `for h in range(24):` của hàm `peak_hour_message`, ta chỉ cần thêm 2 biến vô hướng:
  * `min_orders = float('inf')` (hoặc một số rất lớn như `10**18`)
  * `quiet_h = -1`
  * Trong vòng lặp, thêm điều kiện: `if 0 < counts[h] < min_orders:` thì cập nhật `min_orders = counts[h]` và `quiet_h = h`.
* **Độ phức tạp có thay đổi không?**
  **Không thay đổi.** Thời gian vẫn là $O(n)$ (vòng lặp 24 giờ chỉ tốn $O(1)$) và bộ nhớ phụ vẫn giữ nguyên $O(1)$ (chỉ thêm 2 biến đơn).

---

## 6. Đánh giá độ phức tạp và So sánh

### 6.1. Độ phức tạp của giải pháp 24 ô đếm (với $n$ là số dòng đầu vào)
| Hàm | Thời gian (Time Complexity) | Bộ nhớ phụ (Auxiliary Space) | Giải thích |
| :--- | :---: | :---: | :--- |
| `parse_hour(text)` | $O(1)$ | $O(1)$ | Chỉ thao tác trên chuỗi cố định 5 ký tự. |
| `count_by_hour(times)` | $O(n)$ | $O(1)$ | Duyệt qua $n$ phần tử đúng 1 lần; mảng `counts` cố định 24 phần tử. |
| `peak_hour_message(times)` | $O(n)$ | $O(1)$ | Gọi `count_by_hour` tốn $O(n)$, duyệt tìm max trên 24 ô tốn $O(1)$. |

### 6.2. So sánh với cách lưu toàn bộ giờ vào list rồi sắp xếp
* **Về thời gian:** Cách dùng 24 ô đếm chạy tuyến tính $O(n)$ (chỉ duyệt 1 lần). Trong khi đó, lưu vào list rồi sắp xếp tốn $O(n \log n)$ do chi phí của thuật toán sắp xếp (như Timsort). Với hàng trăm nghìn đơn cho nhiều gian hàng, $O(n)$ nhanh hơn đáng kể.
* **Về bộ nhớ phụ:** Cách 24 ô đếm chỉ tốn $O(1)$ (cố định đúng 24 số nguyên dù có 10 đơn hay 10 triệu đơn). Cách lưu tất cả vào list tốn $O(n)$ bộ nhớ để chứa toàn bộ dữ liệu hợp lệ, gây tốn RAM và dễ quá tải khi xử lý đồng thời nhiều gian hàng lớn.
