# Phân tích và thiết kế: báo cáo cuối ca The Coffee House

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Ghi đơn mới | Số thứ tự món và số ly, nhập dạng chuỗi. | Thêm đơn vào cuối sổ, tự sinh mã và in xác nhận. Ví dụ `Đã ghi TCH0007: 2 ly Trà đào cam sả.` | Món sai in `Lỗi: Món phải là số từ 1 đến 5`. Số ly sai in `Lỗi: Số ly phải là số nguyên từ 1 đến 20`. |
| 2. Báo cáo cuối ca | Sổ đơn và `top = 3`. | In tổng số ly, số món, món bán chạy nhất và tối đa 3 mã đơn mới nhất. | Sổ rỗng in `Ca này chưa có đơn nào.` Hai món bằng số ly thì lấy món xuất hiện trước. |
| 3. Tra cứu đơn | Mã đơn dạng chuỗi. | In mã, số ly và tên món. Ví dụ `TCH0003: 3 ly Cà phê sữa đá.` | Chấp nhận chữ thường và khoảng trắng ở hai đầu. Mã không có trong sổ thì in `Không tìm thấy đơn.` |
| 4. Đo tốc độ | Sổ giả lập ở ba mốc 5000, 10000, 20000. | In thời gian bản cũ và bản mới theo ms, kèm tỉ lệ với dòng trước. | Dòng đầu chưa có tỉ lệ. |
| 5. Thoát | Lựa chọn `5`. | In `Đã chốt ca. Hẹn gặp lại!` | Nếu chọn sai menu chính, in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi hiện lại menu. |

**Luồng chương trình**

1. Tạo sổ mẫu một lần bằng `make_orders()`.
2. Hiện menu và đọc lựa chọn. Gọi chức năng tương ứng rồi quay lại menu.
3. Ghi đơn hợp lệ vào sổ hiện tại để báo cáo và tra cứu thấy đơn mới. Chọn 5 thì kết thúc.

## 2. Các đoạn của report_slow

Gọi `n` là số đơn, `d` là số món khác nhau và `k = min(n, top)`.

| Đoạn | Việc làm | Thao tác list | Số bước theo n, d | Big-O | Đo ở 20.000 đơn |
|---|---|---|---|---|---:|
| 1 | Tìm các món khác nhau theo thứ tự xuất hiện. | Dùng `not in` rồi nối `drinks + [tên món]`. | Tối đa `n × d` lần so sánh và `d(d + 1)/2` lượt ghi phần tử vào các danh sách mới. | `O(nd + d²)` | 2,624 ms |
| 2 | Tính tổng ly của từng món rồi chọn món bán nhiều nhất. | Duyệt cả sổ một lần cho mỗi món. | `d × n` lượt xét đơn. | `O(nd)` | 11,534 ms |
| 3 | Cộng tổng số ly. | Duyệt sổ một lượt. | `n` phép cộng. | `O(n)` | 0,374 ms |
| 4 | Lấy các đơn gần nhất. | `insert(0, ...)` cho mỗi mã rồi dùng `pop()` ở cuối. | `n(n - 1)/2` lượt dời phần tử và `n - k` lần xóa cuối. | `O(n²)` | 36,223 ms |

Các số trên là trung vị của 5 lần đo riêng từng đoạn trên sổ giả lập 20.000 đơn, 30 món. Đoạn 4 chậm nhất. Mỗi lần chèn vào đầu danh sách phải dời toàn bộ phần tử đang có, dù báo cáo chỉ cần 3 mã cuối.

## 3. Thiết kế report_fast

1. Duyệt sổ một lần để cộng tổng ly và tổng của từng món. Hai danh sách song song lưu tên món và số ly. Món mới được thêm bằng `append()`, còn món đã có thì cộng vào vị trí tìm được bằng `index()`.
2. Duyệt các món theo thứ tự xuất hiện. Chỉ thay món bán chạy khi số ly mới lớn hơn số ly cao nhất, nên nếu bằng nhau thì giữ món xuất hiện trước.
3. Duyệt sổ từ cuối bằng `reversed()`, thêm mã bằng `append()` và dừng khi đủ `top`. Với `top = 0`, danh sách mã rỗng. Nếu `top` lớn hơn số đơn thì lấy toàn bộ mã, mới nhất trước.
4. Trả về tổng ly, số món, món bán chạy, số ly của món đó và danh sách mã. Sổ rỗng trả về `(0, 0, None, 0, [])`.

Ví dụ, sổ mẫu có 11 ly và 4 món. Trà đào cam sả bán 4 ly. Duyệt từ cuối sổ lấy được `TCH0006, TCH0005, TCH0004`.

## 4. Big-O và số đo

| Bản | Big-O thời gian | Bộ nhớ phụ tính cả danh sách mã trả về |
|---|---|---|
| `report_slow` | `O(n²)` vì đoạn lấy đơn gần nhất chèn vào đầu `n` lần, với `d ≤ n`. | `O(n + d)` vì dựng danh sách chứa cả `n` mã trước khi cắt bớt. |
| `report_fast` | `O(nd + d + k)`. Với 30 món cố định trong sổ giả lập, thời gian tăng theo `O(n)`. | `O(d + k)` cho tổng theo món và các mã cần trả về. |

| n | Bản cũ (ms) | Bản mới (ms) |
|---|---|---|
| 5.000 | 6,1 | 0,9 |
| 10.000 | 16,5 (x2,7) | 1,8 (x2,0) |
| 20.000 | 50,7 (x3,1) | 3,5 (x2,0) |

## Nghiên cứu mở rộng

`perf_counter()` là đồng hồ có độ phân giải cao để đo khoảng thời gian. Đọc đồng hồ ngay trước và ngay sau khi chạy hàm, rồi lấy hiệu hai giá trị. Tạo sổ trước khi đo để thời gian chỉ phản ánh việc lập báo cáo. [Tài liệu Python về perf_counter](https://docs.python.org/3.14/library/time.html#time.perf_counter)

`timeit.repeat(repeat=5, number=10)` chạy 5 nhóm, mỗi nhóm gọi hàm 10 lần. Chia thời gian của mỗi nhóm cho 10 để so sánh theo từng lần chạy. [Tài liệu Python về timeit.repeat](https://docs.python.org/3.14/library/timeit.html#timeit.Timer.repeat)

Chạy `nghien_cuu.py` trên cùng một sổ giả lập 50.000 đơn cho kết quả sau.

| Cách đo | Nhỏ nhất (ms) | Lớn nhất (ms) | Trung vị (ms) |
|---|---|---|---|
| 20 lần `perf_counter` | 8,738 | 8,951 | 8,839 |
| 5 nhóm `timeit.repeat` | 8,867 | 9,590 | 8,952 |

