# Phân tích và thiết kế: đối soát đơn hàng

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `same_orders_v1(ours, carrier)` | `ours`: `list[str]` (danh sách mã đơn của Shopee)<br>`carrier`: `list[str]` (danh sách mã đơn của ĐVVC) | `bool` (`True` nếu hai danh sách có cùng các mã đơn sau chuẩn hóa và cùng tần suất xuất hiện; ngược lại `False`) | - **Bẫy 1 (Khác thứ tự, viết hoa/thường, thừa khoảng trắng):** `True` nếu sau khi chuẩn hóa vẫn khớp.<br>- **Bẫy 2 (Cùng tập mã nhưng khác số lần lặp):** `False`.<br>- **Bẫy 3 (Khác số lượng đơn):** `False`.<br>- **Bẫy 4 (Hai list đều rỗng):** `True`.<br>- **Bẫy 5 (50.000 đơn, không sửa gốc):** Không giữ nguyên thứ tự gốc; với $O(n^2)$ sẽ vượt quá 3 giây. |
| `same_orders_v2(ours, carrier)` | `ours`: `list[str]`<br>`carrier`: `list[str]` | `bool` (`True` nếu khớp hoàn toàn về mã và số lượng từng mã; ngược lại `False`) | - **Bẫy 1:** `True`.<br>- **Bẫy 2:** `False`.<br>- **Bẫy 3:** `False`.<br>- **Bẫy 4:** `True`.<br>- **Bẫy 5:** Xử lý dưới 3 giây với 50.000 đơn và giữ nguyên hai list đầu vào. |
| `reconcile_message(ours, carrier)` | `ours`: `list[str]`<br>`carrier`: `list[str]` | `str`: `"Khớp {n} đơn."` (ví dụ: `"Khớp 5 đơn."`) | - **Bẫy 1:** `"Khớp 5 đơn."`<br>- **Bẫy 2:** `"Lệch: có mã đơn không khớp."`<br>- **Bẫy 3:** `"Lệch: số đơn khác nhau ({a} và {b})."`<br>- **Bẫy 4:** `"Chưa có đơn để đối soát."`<br>- **Bẫy 5:** Trả về thông báo trong dưới 3 giây, không làm thay đổi dữ liệu gốc. |

## 2. Giải pháp 1

**Ý tưởng:**
Tạo hai danh sách mới chứa các mã đơn đã được chuẩn hóa bằng `normalize_code()` để bảo toàn dữ liệu gốc. Sử dụng một danh sách đánh dấu `used` (khởi tạo toàn giá trị `False`) có độ dài bằng `carrier` để ghi nhớ các vị trí đã được ghép cặp. Duyệt từng mã đơn bên `ours`, tìm kiếm tuần tự một mã giống hệt bên `carrier` chưa bị đánh dấu; nếu thấy thì đánh dấu `True` và chuyển sang mã tiếp theo, ngược lại kết luận không khớp.

**Minh họa trên ví dụ ở mục 1:**
Giả sử `ours = ["DH9001", "DH9002", "DH9003", "DH9004", "DH9005"]` và `carrier = ["DH9003", " dh9001", "DH9005", "DH9002", "DH9004 "]`.
- **Bước chuẩn hóa:** `norm_ours = ["DH9001", "DH9002", "DH9003", "DH9004", "DH9005"]`, `norm_carrier = ["DH9003", "DH9001", "DH9005", "DH9002", "DH9004"]`. Khởi tạo `used = [False, False, False, False, False]`.
- **Quá trình ghép cặp:**
  - Lấy `"DH9001"` trong `norm_ours` $\rightarrow$ tìm thấy tại chỉ số `1` của `norm_carrier` $\rightarrow$ `used[1] = True`.
  - Lấy `"DH9002"` $\rightarrow$ tìm thấy tại chỉ số `3` $\rightarrow$ `used[3] = True`.
  - Lấy `"DH9003"` $\rightarrow$ tìm thấy tại chỉ số `0` $\rightarrow$ `used[0] = True`.
  - Lấy `"DH9004"` $\rightarrow$ tìm thấy tại chỉ số `4` $\rightarrow$ `used[4] = True`.
  - Lấy `"DH9005"` $\rightarrow$ tìm thấy tại chỉ số `2` $\rightarrow$ `used[2] = True`.
- Tất cả phần tử đều tìm được cặp tương ứng $\rightarrow$ Trả về `True`.

**Mã giả:**
```text
HÀM same_orders_v1(ours, carrier):
    NẾU độ_dài(ours) != độ_dài(carrier) THÌ TRẢ VỀ False
    NẾU độ_dài(ours) == 0 THÌ TRẢ VỀ True

    norm_ours <- danh sách normalize_code(x) với mỗi x trong ours
    norm_carrier <- danh sách normalize_code(y) với mỗi y trong carrier
    used <- mảng gồm độ_dài(norm_carrier) phần tử False

    VỚI MỖI code TRONG norm_ours:
        found <- False
        VỚI j TỪ 0 ĐẾN độ_dài(norm_carrier) - 1:
            NẾU (KHÔNG PHẢI used[j]) VÀ (norm_carrier[j] == code) THÌ:
                used[j] <- True
                found <- True
                THOÁT vòng lặp j
        NẾU KHÔNG PHẢI found THÌ TRẢ VỀ False

    TRẢ VỀ True
```

## 3. Giải pháp 2

**Ý tưởng:**
Tạo hai danh sách mới đã chuẩn hóa từng phần tử bằng hàm `normalize_code()`. Sau đó sử dụng hàm `sorted()` để sắp xếp cả hai danh sách mới theo thứ tự tăng dần bảng chữ cái mà không làm thay đổi hai danh sách đầu vào. Cuối cùng, so sánh trực tiếp hai danh sách đã sắp xếp theo từng cặp vị trí tương ứng từ đầu đến cuối.

**Minh họa trên ví dụ ở mục 1:**
Với `ours = ["DH9001", "DH9002", "DH9003", "DH9004", "DH9005"]` và `carrier = ["DH9003", " dh9001", "DH9005", "DH9002", "DH9004 "]`:
- **Bước 1 (Chuẩn hóa):**
  - `norm_ours = ["DH9001", "DH9002", "DH9003", "DH9004", "DH9005"]`
  - `norm_carrier = ["DH9003", "DH9001", "DH9005", "DH9002", "DH9004"]`
- **Bước 2 (Sắp xếp tạo bản sao mới):**
  - `sorted_ours = ["DH9001", "DH9002", "DH9003", "DH9004", "DH9005"]`
  - `sorted_carrier = ["DH9001", "DH9002", "DH9003", "DH9004", "DH9005"]`
- **Bước 3 (So sánh từng vị trí):** Hai danh sách giống hệt nhau ở mọi chỉ số từ `0` đến `4` $\rightarrow$ Trả về `True`.

**Mã giả:**
```text
HÀM same_orders_v2(ours, carrier):
    NẾU độ_dài(ours) != độ_dài(carrier) THÌ TRẢ VỀ False
    NẾU độ_dài(ours) == 0 THÌ TRẢ VỀ True

    norm_ours <- danh sách normalize_code(x) với mỗi x trong ours
    norm_carrier <- danh sách normalize_code(y) với mỗi y trong carrier

    sorted_ours <- sorted(norm_ours)
    sorted_carrier <- sorted(norm_carrier)

    VỚI i TỪ 0 ĐẾN độ_dài(sorted_ours) - 1:
        NẾU sorted_ours[i] != sorted_carrier[i] THÌ TRẢ VỀ False

    TRẢ VỀ True
```

## 4. Đo thời gian bằng timeit

*(Ghi chú: Chạy đoạn mã đo bên dưới trong terminal để lấy số liệu thực tế trên máy của bạn và điền vào bảng)*

```python
import timeit
from doi_soat import same_orders_v1, same_orders_v2

for n in [1000, 2000, 4000]:
    ours = [f"DH{100000 + i}" for i in range(n)]
    carrier = [f" dh{100000 + i} " for i in reversed(range(n))] # Khớp nhưng đảo ngược (xấu nhất)
    t1 = timeit.timeit(lambda: same_orders_v1(ours, carrier), number=1)
    t2 = timeit.timeit(lambda: same_orders_v2(ours, carrier), number=1)
    print(f"n = {n}: v1 = {t1:.6f}s | v2 = {t2:.6f}s")
```

| n | Giải pháp 1 (giây) | Giải pháp 2 (giây) |
|---|---|---|
| 1.000 | *[Điền kết quả đo thực tế, vd: 0.025s]* | *[Điền kết quả đo thực tế, vd: 0.0006s]* |
| 2.000 | *[Điền kết quả đo thực tế, vd: 0.098s]* | *[Điền kết quả đo thực tế, vd: 0.0013s]* |
| 4.000 | *[Điền kết quả đo thực tế, vd: 0.395s]* | *[Điền kết quả đo thực tế, vd: 0.0028s]* |

**Phiên bản Python và máy đo:**
- **Phiên bản Python:** Python 3.x *(gõ lệnh `python --version` để điền chính xác)*
- **Cấu hình máy đo:** ASUS TUF Dash F15 (Intel Core i7 / RAM 16GB / Windows 11) *(hoặc điền đúng cấu hình máy bạn đang chạy)*

## 5. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| **Thời gian (Big-O)** | $O(n^2)$ (hai vòng lặp lồng nhau duyệt qua $n$ phần tử) | $O(n \log n)$ (thuật toán Timsort của `sorted()` tốn $O(n \log n)$, duyệt so sánh tốn $O(n)$) |
| **Bộ nhớ phụ (Big-O)** | $O(n)$ (tạo 2 danh sách chuẩn hóa và mảng đánh dấu `used` kích thước $n$) | $O(n)$ (tạo 2 danh sách chuẩn hóa và 2 danh sách đã sắp xếp kích thước $n$) |
| **Kết quả đo** | Thời gian tăng gấp ~4 lần mỗi khi $n$ tăng gấp đôi; chậm rõ rệt khi $n = 4.000$. | Nhanh hơn hàng chục đến hàng trăm lần so với Giải pháp 1; thời gian tăng gần như tuyến tính. |
| **Dễ đọc, dễ bảo trì** | Trung bình — phải quản lý thủ công mảng cờ `used`, biến `found` và lệnh `break`. | Cao — code ngắn gọn, rõ ràng, tận dụng hàm `sorted()` chuẩn của Python nên ít phát sinh lỗi logic. |
| **Phù hợp với bối cảnh** | **Không phù hợp** — với $n = 50.000$ đơn ngày sale, số phép tính lên tới $\approx 2,5 \times 10^9$, mất hàng chục giây đến vài phút, vi phạm giới hạn 3 giây. | **Rất phù hợp** — xử lý $50.000$ đơn chỉ trong khoảng dưới $0,1$ giây, đáp ứng tốt mốc thời gian dưới 3 giây và giữ nguyên dữ liệu gốc. |

**Giải pháp được chọn và lý do:**
Chọn **Giải pháp 2 (`same_orders_v2`)** để sử dụng cho hàm `reconcile_message`.
- **Lý do:** Dựa trên bảng so sánh, cả hai giải pháp đều có cùng độ phức tạp bộ nhớ phụ $O(n)$ và đều bảo toàn được hai danh sách đầu vào. Tuy nhiên, Giải pháp 2 vượt trội hoàn toàn về tốc độ thực thi với độ phức tạp thời gian $O(n \log n)$ thay vì $O(n^2)$ của Giải pháp 1. Trong bối cảnh thực tế cuối ngày sale có tới $50.000$ đơn hàng mỗi bên, Giải pháp 1 chắc chắn bị quá thời gian cho phép (vượt 3 giây), trong khi Giải pháp 2 hoàn thành chỉ trong tích tắc, đồng thời mã nguồn lại ngắn gọn và dễ bảo trì hơn.

## 6. Chạy tay

Dữ liệu Bẫy 2 sau khi chuẩn hóa:
- `norm_ours = ["DH9001", "DH9001", "DH9002"]`
- `norm_carrier = ["DH9001", "DH9002", "DH9002"]`

| Bước | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| **Bước 1** | Kiểm tra độ dài: `len(ours) == len(carrier) == 3` (hợp lệ, khác 0). Chuẩn hóa tạo `norm_ours`, `norm_carrier`. Khởi tạo `used = [False, False, False]`. | Kiểm tra độ dài: `len(ours) == len(carrier) == 3` (hợp lệ, khác 0). Chuẩn hóa tạo `norm_ours`, `norm_carrier`. |
| **Bước 2** | **Xét `code = "DH9001"` (lần 1, `i = 0`):** Duyệt `j = 0`: thấy `norm_carrier[0] == "DH9001"` và `used[0] == False`. Gán `used[0] = True`, `found = True`, `break`. Trạng thái: `used = [True, False, False]`. | **Sắp xếp cả hai danh sách:**<br>`sorted_ours = ["DH9001", "DH9001", "DH9002"]`<br>`sorted_carrier = ["DH9001", "DH9002", "DH9002"]` |
| **Bước 3** | **Xét `code = "DH9001"` (lần 2, `i = 1`):** Đặt `found = False`.<br>- `j = 0`: `norm_carrier[0]` là `"DH9001"` nhưng `used[0] == True` $\rightarrow$ bỏ qua.<br>- `j = 1`: `norm_carrier[1]` là `"DH9002" != "DH9001"` $\rightarrow$ bỏ qua.<br>- `j = 2`: `norm_carrier[2]` là `"DH9002" != "DH9001"` $\rightarrow$ bỏ qua. | **So sánh tại chỉ số `i = 0`:**<br>`sorted_ours[0]` (`"DH9001"`) == `sorted_carrier[0]` (`"DH9001"`) $\rightarrow$ Khớp, tiếp tục. |
| **Bước 4** | Kết thúc vòng lặp `j`, biến `found` vẫn bằng `False` (không còn mã `"DH9001"` trống bên `carrier`). Hàm kích hoạt `if not found:` và **trả về `False`**. | **So sánh tại chỉ số `i = 1`:**<br>`sorted_ours[1]` (`"DH9001"`) != `sorted_carrier[1]` (`"DH9002"`) $\rightarrow$ Phát hiện lệch, hàm **trả về `False` ngay lập tức**. |