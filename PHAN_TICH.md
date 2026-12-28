# Phân tích và thiết kế: tổng tiền theo khoảng đêm khi giá thay đổi

## 1. Input / Output

n là số đêm. Giá tính bằng nghìn đồng, số nguyên dương; đêm đánh số từ 0.

| Hàm | Đầu vào | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `build_prefix` | `prices` | List n + 1 phần tử, `prefix[i]` là tổng i giá đầu | Bảng rỗng: `[0]` |
| `range_sum` | `prefix`, `lo`, `hi` | `prefix[hi+1] - prefix[lo]` | B1: `lo > hi`, `lo < 0`, `hi ≥ n`, bảng rỗng: `None` |
| `update_price` | `prices`, `prefix`, `night`, `new_price` | Số ô `prefix` đã sửa, bằng n − night; sửa hai list tại chỗ | B3: đêm ngoài bảng, giá ≤ 0, giá không đổi: 0, không sửa gì. B4: không tạo list mới |
| `answer_requests` | `prices`, `requests` | `(danh sách kết quả, tổng số ô đã sửa)` | Loại yêu cầu lạ: `None`. B4: làm trên bản sao. B5: 200.000 câu hỏi trong 2 giây |
| `answer_requests_brute` | `prices`, `requests` | Danh sách kết quả; "set" cho 1 hoặc 0 | Như trên: khoảng sai `None`, "set" sai cho 0, loại lạ `None` |

## 2. Thiết kế update_price (các bước, lưu đồ)

- B1: Nếu `night` ngoài bảng, hoặc `new_price ≤ 0`, hoặc bằng giá cũ: trả 0.
- B2: Tính `delta = new_price - prices[night]`.
- B3: Gán `prices[night] = new_price`.
- B4: Với i từ `night + 1` đến n: `prefix[i] += delta`.
- B5: Trả `n - night`.

```mermaid
flowchart TD
    A([Bắt đầu]) --> B{Đêm hợp lệ, giá > 0 và khác giá cũ?}
    B -- Không --> C([Trả 0])
    B -- Có --> D[delta = new_price - giá cũ]
    D --> E[Gán giá mới]
    E --> F[i = night + 1]
    F --> G{i <= n?}
    G -- Có --> H[prefix i += delta; i += 1]
    H --> G
    G -- Không --> I([Trả n - night])
```

**Vì sao chỉ các ô từ `night + 1` đổi, và đổi cùng một lượng:** `prefix[i]` là tổng các giá từ đêm 0 đến đêm i − 1. Nếu i ≤ night, tổng đó không chứa đêm `night` nên giữ nguyên. Nếu i ≥ night + 1, tổng chứa đêm `night` đúng một lần, các số hạng khác không đổi, nên tổng tăng đúng `delta` (âm nếu giảm giá).

## 3. Chạy tay ("set", 3, 1300)

Giá đêm 3 đổi từ 1100 thành 1300, `delta = 200`. Ô in đậm là ô đổi.

| Ô prefix | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| Trước | 0 | 850 | 1700 | 2620 | 3720 | 4970 | 6220 | 7120 |
| Sau | 0 | 850 | 1700 | 2620 | **3920** | **5170** | **6420** | **7320** |

Sửa 7 − 3 = 4 ô.

## 4. Big-O

w là số đêm trong câu hỏi tổng.

| Thao tác | Mảng cộng dồn | Cộng trực tiếp |
|---|---|---|
| "sum" | O(1) | O(w), xấu nhất O(n) |
| "set" (tốt nhất / xấu nhất) | O(1) khi đổi đêm cuối / O(n) khi đổi đêm 0 | O(1) / O(1) |

Ngoài ra `build_prefix` tốn O(n) một lần. Trường hợp "set" không hợp lệ cũng là O(1).

## 5. Bộ dữ liệu thử

P = `[850, 850, 920, 1100, 1250, 1250, 900]`.

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| B1: `range_sum` trên P với (5,3), (−1,2), (4,7) | `None` cả ba | `None` cả ba |
| B1: bảng rỗng, (0,0) | `None` | `None` |
| B2: đổi đêm 3 thành 1300 | 4 ô, khớp `build_prefix` | 4, khớp |
| B2: đổi đêm 6 (+200) | 1 ô, khớp | 1, khớp |
| B2: đổi đêm 0 (+200) | 7 ô, khớp | 7, khớp |
| B3: (−1,500), (7,500), (2,0), (2,−100), (2,920) | 0 cả năm, không đổi gì | 0 cả năm, không đổi |
| B4: set đêm 1 = 999, sum 0–1, yêu cầu "xoa" | `([6, 1849, None], 6)`; P giữ nguyên | đúng như mong đợi |
| B5: 200.000 đêm, 200.000 câu hỏi tổng | dưới 2 giây | khoảng 0,035 giây |

## 6. Nghiên cứu mở rộng (Python 3.12.3; máy đo: Linux x86_64, Intel Xeon 2.30 GHz, 1 nhân)

20.000 đêm, 2.000 yêu cầu, lấy thời gian nhỏ nhất trong 5 lần đo. Ngoài 5 tỉ lệ đề yêu cầu, có thêm 0,1%, 0,5% và 2% để xác định điểm hòa vốn.

| Độ rộng câu hỏi | Tỉ lệ cập nhật | Cộng dồn (ms) | Cộng trực tiếp (ms) | Số ô prefix đã sửa |
|---|---|---|---|---|
| 10 đêm | 0% | 0,86 | 0,39 | 0 |
| | 0,1% | 1,43 | 0,39 | 17.099 |
| | 0,5% | 4,39 | 0,40 | 109.885 |
| | 1% | 6,89 | 0,39 | 186.046 |
| | 2% | 14,09 | 0,40 | 411.797 |
| | 10% | 63,81 | 0,38 | 1.938.481 |
| | 50% | 310,07 | 0,34 | 9.449.404 |
| | 90% | 585,65 | 0,22 | 17.778.484 |
| 1.000 đêm | 0% | 0,89 | 10,27 | 0 |
| | 0,1% | 1,67 | 10,41 | 23.314 |
| | 0,5% | 3,38 | 10,11 | 75.507 |
| | 1% | 8,16 | 10,08 | 225.080 |
| | 2% | 13,01 | 10,06 | 373.523 |
| | 10% | 62,39 | 9,19 | 1.889.770 |
| | 50% | 326,91 | 5,24 | 9.929.685 |
| | 90% | 575,12 | 1,22 | 17.369.262 |

**Điểm hòa vốn và giải thích:**

- Mỗi lần đổi giá sửa trung bình khoảng 10.000 ô (n/2), mất khoảng 0,32 ms.
- **10 đêm:** cộng trực tiếp nhanh hơn ngay từ 0%. Chỉ riêng việc dựng mảng (khoảng 0,53 ms) đã lâu hơn 2.000 lần cộng 10 số (0,39 ms). Nếu dùng lại mảng cho nhiều câu hỏi hơn thì hai cách vẫn gần ngang nhau ở phần trả lời, nên mảng cộng dồn gần như không có lợi.
- **1.000 đêm:** hòa vốn giữa 1% và 2%, nội suy khoảng 1,4% (khoảng 28 lần đổi giá trên 2.000 yêu cầu). Một lần cộng 1.000 đêm mất khoảng 5 µs, còn một lần sửa mảng mất khoảng 320 µs, tức bằng hơn 60 câu hỏi tổng.

**So với dựng lại cả mảng:**

| Trường hợp | Số ô: sửa tại chỗ / dựng lại | Thời gian đo (ms): sửa tại chỗ / dựng lại |
|---|---|---|
| Trung bình (đêm giữa) | 10.000 / 20.000 | 0,32 / 0,53 |
| Xấu nhất (đêm 0) | 20.000 / 20.000 | 0,64 / 0,53 |

Trung bình, sửa tại chỗ tiết kiệm 50% số ô và khoảng 40% thời gian. Xấu nhất không tiết kiệm ô nào, và trong phép đo này còn chậm hơn dựng lại khoảng 20%. Cả hai cách đều là O(n).

**Cấu trúc dữ liệu đã tìm hiểu (tên, ý tưởng, nguồn):** **Cây Fenwick (Binary Indexed Tree).** Mỗi ô giữ tổng của một đoạn có độ dài là lũy thừa của 2, nên cả "sum" và "set" chỉ đi qua O(log n) ô. Nguồn: https://algs4.cs.princeton.edu/code/edu/princeton/cs/algs4/FenwickTree.java.html và https://codeforces.com/blog/entry/139783

**Kết luận gửi nhóm:**

- Khách sạn giá cố định hoặc rất ít đổi, và câu hỏi tổng dài (cỡ 1.000 đêm): dùng mảng cộng dồn.
- Khách sạn giá linh hoạt (tỉ lệ đổi giá trên khoảng 1,4% với câu hỏi dài): cộng trực tiếp.
- Câu hỏi ngắn như kỳ lưu trú vài đêm đến 10 đêm: cộng trực tiếp.
- Nếu vừa đổi giá nhiều vừa hỏi khoảng dài: cân nhắc cây Fenwick.

Các ngưỡng trên đo với bảng 20.000 đêm trên một máy; bảng nhỏ hơn (ví dụ 365 đêm) sẽ có ngưỡng khác và cần đo lại.
