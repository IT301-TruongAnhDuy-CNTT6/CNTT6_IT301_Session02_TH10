# Phân tích và thiết kế: bảng xếp hạng Liên Quân

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Xem top k** (`top_menu`, `top_fast`) | `k_text: str` (số nguyên dương `k > 0`), đọc `players: list[list]` | In lần lượt từng dòng `<hạng>. <tên> - <điểm> điểm` (điểm cao trước; bằng điểm ai đăng ký trước xếp trước). | - **Bẫy 1 (bằng điểm)**: `ShadowFox` (2350) xếp trước `KiraVN` (2350).<br>- **Bẫy 2 (`k > len(players)`)**: in toàn bộ danh sách; danh sách rỗng in `Danh sách người chơi đang trống.` (`top_fast([], k)` trả về `[]`).<br>- **Bẫy 5 (`k` không phải số nguyên dương)**: `Lỗi: Số người phải là số nguyên dương`. |
| **2. Cập nhật điểm sau trận** (`match_menu`, `apply_match`) | `name: str` (không phân biệt hoa thường, bỏ khoảng trắng 2 đầu), `delta_text: str` (số nguyên trong `[-100, 100]`, ví dụ `+25`, `-40`) | Cộng/trừ điểm (không âm), giữ nguyên vị trí đăng ký trong `players`, in `<tên> có <điểm_mới> điểm, hạng <h>/<n>.` | - **Bẫy 4 (trừ quá số điểm hiện có)**: điểm về `0` (ví dụ `40 - 100 -> 0`).<br>- **Bẫy 5 (tên không tồn tại)**: `Lỗi: Không có người chơi <tên>` (bảng giữ nguyên).<br>- **Bẫy 5 (điểm trận không phải số nguyên hoặc ngoài `-100..100`)**: `Lỗi: Điểm trận phải là số nguyên từ -100 đến 100` (bảng giữ nguyên). |
| **3. Tra cứu hạng** (`lookup_menu`, `find_player`, `rank_fast`) | `name: str` (không phân biệt hoa thường, bỏ khoảng trắng 2 đầu) | In `Hạng của <tên>: <h>/<n> (<điểm> điểm).` | - **Bẫy 1 (bằng điểm)**: tính cả số người có điểm bằng nhưng đứng trước trong danh sách đăng ký.<br>- **Bẫy 3**: không sắp xếp lại danh sách, không đổi `players`.<br>- **Bẫy 5 (không tìm thấy tên)**: `Không có người chơi <tên>`. |
| **4. Đo so sánh bản cũ và bản mới** (`benchmark_menu`, `benchmark`) | Không nhập thêm; chạy với `SIZES = (500, 1000, 2000)` trên `make_big_players(n)` | In bảng `n \| bản cũ (ms) \| bản mới (ms)` gồm thời gian tra hạng người cuối danh sách của `rank_slow` và `rank_fast` kèm hệ số tăng. | Chạy trên danh sách giả lập riêng nên không ảnh hưởng danh sách người chơi hiện tại. |
| **5. Thoát & Menu chính** (`main`) | `choice: str` (`"1"`..`"5"`) | Chọn `5`: in `Đã khóa bảng xếp hạng. GG!` và dừng chương trình. | - **Bẫy 5 (chọn ngoài `1`..`5`)**: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và hỏi lại (không dừng chương trình vì lỗi). |

**Luồng chương trình (`main`):**
1. Khởi tạo `players = make_players()` gồm 6 người chơi mẫu.
2. Lặp vô hạn:
   - Gọi `show_menu()` và đọc `choice = input("Chọn chức năng (1-5): ").strip()`.
   - `choice == "1"` -> gọi `top_menu(players)`.
   - `choice == "2"` -> gọi `match_menu(players)`.
   - `choice == "3"` -> gọi `lookup_menu(players)`.
   - `choice == "4"` -> gọi `benchmark_menu()`.
   - `choice == "5"` -> in `Đã khóa bảng xếp hạng. GG!` và thoát vòng lặp.
   - Ngược lại -> in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và lặp lại.

## 2. Phân tích bản cũ

| Hàm | Việc làm | Số bước theo n | Big-O |
|---|---|---|---|
| `top_slow(players, k)` | Tạo bản sao `pool = players[:]`. Lặp `m = min(k, n)` lần; mỗi lần quét toàn bộ phần còn lại của `pool` để tìm phần tử có điểm lớn nhất đầu tiên (`>`) rồi `pool.pop(best)` (tốn thêm thao tác dồn mảng). | Với `k = n`: số lần so sánh là `(n-1) + (n-2) + ... + 1 = n(n-1)/2`; tổng dịch chuyển `pop` cũng tỉ lệ `O(n^2)`. Tổng quát với `k <= n`: xấp xỉ `k * n - k^2/2` phép so sánh. | Thời gian: $O(n \cdot k)$, trường hợp `k = n` là $O(n^2)$. Không gian phụ: $O(n)$ cho `pool` và `result`. |
| `rank_slow(players, name)` | Gọi `top_slow(players, len(players))` để dựng toàn bộ bảng xếp hạng rồi duyệt tuyến tính tìm vị trí của `name`. | Bước 1 (`top_slow` với `k = n`) tốn `n(n-1)/2` phép so sánh (`~n^2 / 2`); bước 2 duyệt tối đa `n` phần tử. | Thời gian: $O(n^2)$. Không gian phụ: $O(n)$. |

**Vì sao tra hạng một người lại tốn như dựng cả bảng?**
Vì `rank_slow` gọi `top_slow(players, len(players))` để sắp xếp chọn lại toàn bộ $n$ người chơi chỉ để trả lời thứ hạng của **duy nhất 1 người**, khiến thời gian luôn là $\Theta(n^2)$ bất kể người đó đứng đầu hay cuối danh sách.

## 3. Thiết kế bản mới; bằng điểm

- **`top_fast(players, k)`:**
  - Nếu `k <= 0` hoặc `players` rỗng thì trả về `[]` (khớp hoàn toàn biên của `top_slow`).
  - Dùng `sorted(players, key=lambda player: player[1], reverse=True)` rồi cắt `[:k]`.
  - **Vì sao bằng điểm vẫn đúng thứ tự:** Thuật toán `sorted()` của Python (Timsort) đảm bảo **tính ổn định (stability)** ngay cả khi `reverse=True`: những người chơi có cùng `player[1]` (điểm bằng nhau) sẽ giữ nguyên thứ tự tương đối ban đầu trong `players` (ai đăng ký trước vẫn đứng trước).
  - Hàm không làm thay đổi `players` và không gọi bản cũ.

- **`rank_fast(players, name)`:**
  - Không sắp xếp, không gọi `top_fast` hay bản cũ.
  - Lượt 1: duyệt `players` tìm vị trí đầu tiên `target_index` khớp `name.strip().lower()` và lấy `target_score = players[target_index][1]`; nếu không thấy trả về `None`.
  - Lượt 2: duyệt một lần toàn bộ `players` để đếm `better_count` — số người chơi đứng **trước** `name` trên bảng xếp hạng, tức thỏa một trong hai điều kiện:
    1. Điểm cao hơn hẳn: `player[1] > target_score`, hoặc
    2. Bằng điểm nhưng đăng ký trước: `player[1] == target_score and index < target_index`.
  - Trả về `better_count + 1`. Kết quả khớp tuyệt đối với `rank_slow` trên mọi trường hợp bằng điểm.

## 4. Big-O và số đo

| Hàm | Bản cũ | Bản mới |
|---|---|---|
| `top` (`top_slow` vs `top_fast`) | Thời gian $O(n \cdot k)$ (tới $O(n^2)$ khi $k \approx n$), không gian $O(n)$ | Thời gian $O(n \log n)$, không gian $O(n)$ |
| `rank` (`rank_slow` vs `rank_fast`) | Thời gian $O(n^2)$, không gian $O(n)$ | Thời gian $O(n)$, không gian $O(1)$ |

Phiên bản Python, máy đo: Python `3.14.5`, Windows 11 (`Windows-11-10.0.26200-SP0`), CPU `AMD64 Family 25 Model 68 Stepping 1, AuthenticAMD` (đo qua chức năng 4 với `timeit`, `number=1`).

| n | Bản cũ (ms) | Bản mới (ms) |
|---|---|---|
| 500 | 5.7 | 0.07 |
| 1.000 | 24.0 (x4.2) | 0.14 (x1.9) |
| 2.000 | 88.7 (x3.7) | 0.28 (x2.0) |

Nhận xét số đo: Khi `n` tăng gấp đôi, bản cũ tăng xấp xỉ **4 lần** (đúng đặc trưng $O(n^2)$), còn bản mới tăng xấp xỉ **2 lần** (đúng đặc trưng $O(n)$). Với `200.000` người chơi, đo thực tế `top_fast(ps, 10)` tốn `28.88 ms` và `rank_fast(ps, ps[-1][0])` tốn `27.58 ms` (đều dưới 0,03 giây, nhanh hơn rất nhiều so với giới hạn 2 giây).

## Nghiên cứu mở rộng

Kết quả chạy `nghien_cuu.py` trên máy đo (trung bình 5 lần bằng `timeit` cho mỗi bộ 200.000 phần tử):

| Dữ liệu 200.000 số | Thời gian sorted (ms) |
|---|---|
| Ngẫu nhiên | 29.311 |
| Đã xếp | 1.305 |
| Xếp ngược | 1.466 |
| Đã xếp, đảo 1% | 3.316 |

**Tính ổn định và Timsort:**
- **Tính ổn định (stability):** Một thuật toán sắp xếp là ổn định nếu khi hai phần tử có cùng khóa so sánh, thứ tự tương đối ban đầu của chúng trong danh sách đầu vào được giữ nguyên sau khi sắp xếp.
- **Vì sao `top_fast` cần tính ổn định:** Quy tắc của Garena là *"điểm cao trước; bằng điểm thì ai đăng ký trước xếp trước"*. Danh sách `players` ban đầu lưu theo thứ tự đăng ký. Vì `sorted(..., key=lambda p: p[1], reverse=True)` dùng Timsort ổn định, `top_fast` chỉ cần khóa là điểm số mà vẫn đảm bảo hai người bằng điểm giữ nguyên thứ tự đăng ký (ai đứng trước trong `players` vẫn đứng trước trong bảng xếp hạng).
  - Minh họa thực tế từ `nghien_cuu.py`:
    - Danh sách gốc: `[['ShadowFox', 2350], ['Bông', 1980], ['KiraVN', 2350], ['Zed99', 1980]]`
    - Sau `sorted(..., reverse=True)`: `[['ShadowFox', 2350], ['KiraVN', 2350], ['Bông', 1980], ['Zed99', 1980]]` -> `ShadowFox` đứng trước `KiraVN` (cùng 2350) và `Bông` đứng trước `Zed99` (cùng 1980).
- **Vì sao Timsort chạy rất nhanh trên dữ liệu gần như đã xếp (và xếp ngược):**
  Timsort là thuật toán lai giữa **Merge Sort** và **Insertion Sort**, được thiết kế để tận dụng các đoạn đã có thứ tự tự nhiên (**natural runs**) trong dữ liệu thực tế:
  1. Ở pha đầu, Timsort quét qua danh sách để tách các **run** tăng dần liên tiếp (hoặc giảm dần chặt — khi gặp run giảm dần như dữ liệu *Xếp ngược*, nó chỉ cần đảo ngược tại chỗ để thành run tăng dần). Do đó với dữ liệu *Đã xếp* (`1.305 ms`) hoặc *Xếp ngược* (`1.466 ms`), toàn bộ 200.000 số chỉ là **1 run duy nhất**, không cần trộn hay chia nhỏ nên độ phức tạp giảm xuống $O(n)$ (nhanh hơn ~20–22 lần so với dữ liệu *Ngẫu nhiên* `29.311 ms`).
  2. Với dữ liệu *Đã xếp, đảo 1%* (`3.316 ms`), dữ liệu vẫn gồm nhiều run dài xen kẽ vài điểm bị phá thứ tự; các run ngắn được mở rộng tới độ dài tối thiểu (`minrun`) bằng Binary Insertion Sort, rồi các run kề nhau được trộn thông minh (kèm kỹ thuật *galloping* bỏ qua đoạn không giao nhau), nên vẫn nhanh hơn gần 9 lần so với dữ liệu ngẫu nhiên hoàn toàn.

Nguồn đã đọc:
1. Python Software Foundation — *Sorting HOW TO* (mục *Sort Stability and Complex Sorts*): https://docs.python.org/3/howto/sorting.html
2. Tim Peters (CPython) — *listsort.txt* (mô tả thiết kế thuật toán Timsort trong CPython): https://github.com/python/cpython/blob/main/Objects/listsort.txt
