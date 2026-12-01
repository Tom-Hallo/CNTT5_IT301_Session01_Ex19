# Phân tích và thiết kế: công cụ tra cứu đơn hàng CSKH

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `find_order(orders, code)` | `orders`: `list[dict]`, `code`: `str` | `tuple[int, int]`: `(vị trí tính từ 1, số đơn đã xét)` khi tìm thấy đơn có mã khớp | - **Bẫy 1** (gõ chữ thường, dư khoảng trắng): chuẩn hóa `code` trước khi so nên vẫn trả về `(vị trí, số đơn đã xét)`.<br>- **Bẫy 3** (không tìm thấy hoặc `orders` rỗng): `(None, len(orders))`. |
| `count_status(orders, status)` | `orders`: `list[dict]`, `status`: `str` | `int`: số lượng đơn có trường `"status"` khớp `status` (không phân biệt hoa thường) | - **Bẫy 1** (`"  dem   đang giao "`): gom khoảng trắng và hạ chữ thường trước khi so, trả về đúng số lượng.<br>- **Bẫy 3** (không có đơn nào khớp): `0`. |
| `orders_of(orders, buyer)` | `orders`: `list[dict]`, `buyer`: `str` | `list[str]`: danh sách mã đơn của `buyer` theo đúng thứ tự xuất hiện trong `orders` | - **Bẫy 1** (`"An.Nguyen"`): chuẩn hóa chữ thường nên vẫn tìm đủ đơn.<br>- **Bẫy 3** (khách chưa có đơn): `[]`. |
| `duplicate_codes(orders)` | `orders`: `list[dict]` | `list[str]`: các mã đơn xuất hiện $\ge 2$ lần, mỗi mã chỉ xuất hiện một lần, sắp xếp tăng dần | - **Bẫy 3** (không có mã trùng hoặc `len(orders) < 2`): `[]`.<br>- **Bẫy 4** (mã lặp 3 lần trở lên): chỉ ghi 1 lần duy nhất.<br>- **Bẫy 5** (200.000 đơn): chạy dưới 3 giây và giữ nguyên `orders`. |
| `handle(orders, line)` | `orders`: `list[dict]`, `line`: `str` | `str`: chuỗi thông báo một dòng định dạng đúng theo bảng nghiệp vụ cho 4 lệnh `TIM`, `DEM`, `KHACH`, `TRUNG` | - **Bẫy 1**: chấp nhận lệnh viết thường, dư nhiều khoảng trắng ở đầu/giữa/cuối.<br>- **Bẫy 2**: dòng rỗng -> `"Chưa nhập lệnh."`; lệnh lạ -> `"Lệnh không hợp lệ: <LỆNH>"`; thiếu tham số -> `"Thiếu thông tin. Cú pháp: <LỆNH> <tham số>"`.<br>- **Bẫy 3**: thông báo không tìm thấy / chưa có đơn / không có mã đơn trùng tương ứng. |

## 2. Cách làm và trường hợp tốt nhất, xấu nhất của từng hàm tra cứu

### 2.1. `find_order(orders, code)`
- **Cách làm**: Chuẩn hóa mã cần tìm (`strip().upper()`), duyệt tuần tự từng phần tử trong `orders` với chỉ số bắt đầu từ `1`. Tăng biến đếm số đơn đã xét ở mỗi bước; hễ gặp đơn có mã trùng thì trả về `(idx, checked)` ngay lập tức (dừng sớm). Nếu duyệt hết danh sách mà không gặp thì trả về `(None, checked)`.
- **Trường hợp tốt nhất**: Đơn cần tìm nằm ngay ở vị trí đầu tiên (`orders[0]`). Hàm chỉ xét đúng 1 đơn và dừng ngay -> độ phức tạp $O(1)$.
- **Trường hợp xấu nhất**: Đơn cần tìm nằm ở cuối danh sách hoặc không tồn tại trong `orders`. Hàm phải duyệt qua toàn bộ $n$ đơn -> độ phức tạp $O(n)$.

### 2.2. `count_status(orders, status)`
- **Cách làm**: Chuẩn hóa chuỗi trạng thái đầu vào (bỏ khoảng trắng thừa, gộp nhiều dấu cách liên tiếp thành 1 dấu cách và chuyển thành chữ thường). Duyệt qua toàn bộ `orders`, chuẩn hóa `order["status"]` tương tự và tăng biến đếm mỗi khi hai chuỗi bằng nhau.
- **Trường hợp tốt nhất / xấu nhất**: Vì phải đếm tổng số đơn thỏa điều kiện trên toàn bộ dữ liệu trong ngày nên mọi trường hợp đều phải duyệt đủ $n$ phần tử -> độ phức tạp luôn là $O(n)$.

### 2.3. `orders_of(orders, buyer)`
- **Cách làm**: Chuẩn hóa tên tài khoản khách (`strip().lower()`). Duyệt tuần tự `orders` từ đầu đến cuối; nếu `order["buyer"]` sau khi chuẩn hóa khớp với `target_buyer` thì thêm `order["code"]` vào list kết quả để bảo toàn thứ tự xuất hiện.
- **Trường hợp tốt nhất / xấu nhất**: Tương tự `count_status`, luôn phải duyệt qua toàn bộ $n$ đơn để không bỏ sót đơn nào của khách -> độ phức tạp luôn là $O(n)$.

### 2.4. `duplicate_codes(orders)`
- **Cách làm**: Trích xuất toàn bộ mã đơn đã chuẩn hóa sang một danh sách mới rồi sắp xếp tăng dần bằng `sorted()`. Sau đó duyệt một vòng qua danh sách đã sắp xếp từ chỉ số `1` đến `n - 1`: nếu phần tử hiện tại bằng phần tử đứng ngay trước nó (`sorted_codes[i] == sorted_codes[i - 1]`) và chưa được thêm vào cuối danh sách kết quả (`not duplicates or duplicates[-1] != sorted_codes[i]`) thì thêm vào `duplicates`.

## 3. Phân tích và lựa chọn giải pháp cho `duplicate_codes`

### 3.1. So sánh hai cách làm với 200.000 đơn
- **Cách 1 — So sánh từng cặp (hai vòng lặp lồng nhau)**:
  - Với mỗi đơn tại vị trí `i`, duyệt các đơn từ `i + 1` đến `n - 1` để xem mã có lặp lại không, sau đó kiểm tra tiếp xem mã đó đã có trong list kết quả chưa rồi mới sắp xếp.
  - Độ phức tạp thời gian là $O(n^2)$. Với $n = 200.000$, số phép so sánh lên tới khoảng $\frac{200.000 \times 199.999}{2} \approx 2 \times 10^{10}$ phép tính — trong Python thuần sẽ mất vài phút đến hàng chục phút, chắc chắn vượt quá giới hạn 3 giây trong lúc khách chờ máy.
- **Cách 2 — Sắp xếp bản sao và quét tuyến tính một lần**:
  - Trích xuất các mã sang list mới và dùng `sorted()` (thuật toán Timsort, độ phức tạp $O(n \log n)$), sau đó quét tuyến tính $O(n)$ để nhặt các mã đứng cạnh nhau giống nhau.
  - Với $n = 200.000$, $n \log_2 n \approx 200.000 \times 18 \approx 3,6 \times 10^6$ phép tính, chạy thực tế chỉ mất khoảng **0,25 giây** (nhanh hơn ngưỡng 3 giây hơn 10 lần), đồng thời không làm thay đổi danh sách `orders` gốc và không dùng đến `set`/`dict`.

### 3.2. Mã giả của `duplicate_codes`
```text
HÀM duplicate_codes(orders):
    NẾU độ_dài(orders) < 2:
        TRẢ VỀ []

    sorted_codes <- sắp_xếp_tăng_dần([chuẩn_hóa(đơn["code"]) với mỗi đơn trong orders])
    duplicates <- []

    VỚI i TỪ 1 ĐẾN độ_dài(sorted_codes) - 1:
        NẾU sorted_codes[i] == sorted_codes[i - 1]:
            # Chỉ thêm nếu duplicates đang rỗng hoặc phần tử cuối cùng chưa phải là mã này
            NẾU duplicates rỗng HOẶC duplicates[cuối] != sorted_codes[i]:
                thêm sorted_codes[i] vào duplicates

    TRẢ VỀ duplicates
```
- **Điểm bảo đảm mỗi mã chỉ ghi một lần**: Vì `sorted_codes` đã được sắp xếp tăng dần nên mọi bản sao của cùng một mã (dù xuất hiện 2, 3 hay 10 lần) đều nằm liền kề thành một cụm liên tiếp. Khi gặp cặp liền kề bằng nhau đầu tiên, mã được thêm vào cuối `duplicates`; ở các lần lặp tiếp theo của cùng cụm mã đó, điều kiện `duplicates[-1] != sorted_codes[i]` sẽ sai nên mã không bao giờ bị ghi trùng lần thứ hai.

## 4. Độ phức tạp thuật toán

| Hàm | Thời gian (Big-O) | Bộ nhớ phụ (Big-O) | Ghi chú |
|---|---|---|---|
| `find_order(orders, code)` | $O(n)$ (Tốt nhất: $O(1)$) | $O(1)$ | Chỉ dùng biến đếm và chuỗi mã chuẩn hóa |
| `count_status(orders, status)` | $O(n)$ | $O(1)$ | Duyệt một lượt, không tạo cấu trúc dữ liệu phụ kích thước $n$ |
| `orders_of(orders, buyer)` | $O(n)$ | $O(k)$ (xấu nhất $O(n)$) | $k$ là số đơn của khách hàng `buyer` |
| `duplicate_codes(orders)` | $O(n \log n)$ | $O(n)$ | Tạo bản sao danh sách mã độ dài $n$ để sắp xếp bằng Timsort |

## 5. Nghiên cứu mở rộng: `dict` và `collections.Counter`

### 5.1. Vì sao tra một khóa trong `dict` không phải duyệt cả danh sách?
- Trong Python, `dict` và `collections.Counter` (lớp con của `dict`) được cài đặt dựa trên **bảng băm (Hash Table)**.
- Khi lưu một cặp `key: value`, Python dùng hàm băm `hash(key)` để biến khóa (ví dụ chuỗi `"DH1002"`) thành một số nguyên, sau đó ánh xạ trực tiếp số nguyên này thành chỉ số ô nhớ (bucket) trong mảng nội bộ của `dict`.
- Nhờ vậy, khi cần kiểm tra khóa đã tồn tại hay lấy số lần xuất hiện của một mã đơn, Python tính thẳng địa chỉ ô nhớ từ `hash(key)` và truy xuất ngay trong thời gian trung bình $O(1)$ thay vì phải đi so sánh tuần tự từ đầu danh sách như `list` ($O(n)$).

### 5.2. Thực nghiệm so sánh bằng `timeit` với 200.000 đơn (`nghien_cuu.py`)

Chạy tệp `nghien_cuu.py` trên tập dữ liệu ngẫu nhiên 200.000 đơn (Python 3.10.16, Linux x86_64):

| Phương pháp | Thời gian chạy 200.000 đơn (giây) | Ghi chú |
|---|---|---|
| Bản sắp xếp (`cskh.duplicate_codes`) | 0.248961 | Độ phức tạp $O(n \log n)$, tự động có thứ tự tăng dần |
| Bản `Counter` + `sorted()` | 0.166140 | Đếm $O(n)$ bằng bảng băm + sắp xếp $k$ mã trùng $O(k \log k)$ |
| Bản `Counter` chưa gọi `sorted()` | 0.155691 | Chỉ đếm và lọc $O(n)$ nhưng thứ tự đầu ra không tăng dần |

- **Kết quả có giữ được thứ tự tăng dần không? Phải làm thêm gì?**
  - Không. Từ Python 3.7 trở đi, `dict` và `Counter` bảo toàn **thứ tự chèn (insertion order)** — tức là mã nào xuất hiện trước trong `orders` thì nằm trước trong `Counter` — chứ không tự sắp xếp theo thứ tự bảng chữ cái/tăng dần.
  - Để đáp ứng đúng yêu cầu đề bài (trả về danh sách mã trùng xếp tăng dần), sau khi lọc ra các khóa có tần suất `>= 2` từ `Counter`, bắt buộc phải gọi thêm hàm `sorted(...)` lên danh sách kết quả.

### 5.3. Nguồn tham khảo
- Tài liệu chính thức Python 3 — *Built-in Types (`dict`)* và *`collections.Counter`*: https://docs.python.org/3/library/collections.html#collections.Counter
- Python Wiki — *TimeComplexity (Hash Table / `dict` average $O(1)$ lookup)*: https://wiki.python.org/moin/TimeComplexity
