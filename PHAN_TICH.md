# Phân tích và thiết kế: kỳ nghỉ k đêm rẻ nhất

## 1. Input / Output

`n` là số đêm có trong bảng giá. Ngày nhận phòng tính từ 0, giá tính theo nghìn đồng.

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `window_totals` | nightly (list số nguyên), k (int) | List tổng tiền của từng kỳ k đêm | Thiếu đêm trả `[]`. k = 1 trả các giá ban đầu, k = n trả một tổng. |
| `cheapest_stay` | nightly (list số nguyên), k (int) | Tuple (ngày nhận phòng, tổng tiền) | Bằng giá lấy ngày sớm nhất, thiếu đêm trả `None`. |
| `stays_within` | nightly (list số nguyên), k và budget (int) | List ngày vừa ngân sách theo thứ tự tăng dần | Bằng ngân sách vẫn lấy. Thiếu đêm hoặc không ngày nào vừa thì trả `[]`. |
| `stay_report` | nightly (list số nguyên), k và budget (int) | List gồm hai dòng báo giá rẻ nhất và các ngày vừa ngân sách | Thiếu đêm chỉ báo một dòng. Nếu mọi kỳ đều vượt ngân sách thì dòng hai ghi `nhận ngày không có ngày nào`. |

Nếu `k <= 0` thì cả bốn hàm đều báo `ValueError("số đêm phải lớn hơn 0")`. Bảng giá rỗng cũng là trường hợp thiếu đêm khi k hợp lệ.

## 2. Quy trình bốn bước

1. Thử từng ngày nhận phòng rồi cộng lại giá k đêm liên tiếp.
2. Hai kỳ nghỉ liền nhau trùng k - 1 đêm. Ví dụ, ở từ ngày 0 đến 2 và từ ngày 1 đến 3 đều có đêm 1 và 2.
3. Giữ tổng cũ, cộng giá đêm 3 rồi trừ giá đêm 0 là ra tổng mới.
4. So từng tổng với cách cộng lại từ đầu trên bảng giá nhỏ, rồi kiểm tra ngày rẻ nhất và các ngày vừa ngân sách.

## 3. Giải thuật window_totals và lưu đồ

- B1. Nếu k <= 0 thì báo lỗi. Nếu k > n thì trả `[]`.
- B2. Cộng giá k đêm đầu, lưu tổng vào `totals` và đặt i = k.
- B3. Khi i < n, cộng `nightly[i]`, trừ `nightly[i - k]` rồi thêm tổng mới vào `totals`.
- B4. Tăng i lên 1 và quay lại B3. Khi i = n thì trả `totals`.

```mermaid
flowchart TD
    A([Bắt đầu]) --> B{"k <= 0?"}
    B -->|Có| C([Báo ValueError])
    B -->|Không| D{"k > n?"}
    D -->|Có| E([Trả danh sách rỗng])
    D -->|Không| F["Cộng k đêm đầu, lưu tổng và đặt i = k"]
    F --> G{"i < n?"}
    G -->|Không| H([Trả totals])
    G -->|Có| I["total = total + nightly[i] - nightly[i - k]"]
    I --> J["Lưu tổng mới, tăng i lên 1"]
    J --> G
```

## 4. Chạy tay k = 3

Nhận phòng ngày 0 hết 800 + 800 + 950 = 2550.

| i | Thêm nightly[i] | Bớt nightly[i - 3] | Tổng mới | Ngày nhận phòng |
|---|---|---|---|---|
| 3 | 1200 | 800 | 2950 | 1 |
| 4 | 1200 | 800 | 3350 | 2 |
| 5 | 800 | 950 | 3200 | 3 |
| 6 | 750 | 1200 | 2750 | 4 |
| 7 | 750 | 1200 | 2300 | 5 |
| 8 | 800 | 800 | 2300 | 6 |
| 9 | 950 | 750 | 2500 | 7 |
| 10 | 1300 | 750 | 3050 | 8 |
| 11 | 1300 | 800 | 3550 | 9 |
| 12 | 850 | 950 | 3450 | 10 |
| 13 | 700 | 1300 | 2850 | 11 |

Ngày 5 và 6 cùng hết 2300 nên chọn ngày 5. Nếu có 2500 thì ngày 7 cũng vừa đủ.

## 5. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| `cheapest_stay(nightly, 3)` với bảng giá mẫu | `(5, 2300)` | `(5, 2300)` |
| `stays_within(nightly, 3, 2500)` với bảng giá mẫu | `[5, 6, 7]` | `[5, 6, 7]` |
| `cheapest_stay([700], 2)` | `None` | `None` |
| `stay_report([], 2, 900)` | `["2 đêm: bảng giá chỉ có 0 đêm"]` | `["2 đêm: bảng giá chỉ có 0 đêm"]` |
| `window_totals([800], 0)` | `ValueError("số đêm phải lớn hơn 0")` | `ValueError("số đêm phải lớn hơn 0")` |
| `stays_within([800], -1, 1000)` | `ValueError("số đêm phải lớn hơn 0")` | `ValueError("số đêm phải lớn hơn 0")` |
| `window_totals([800, 700], 1)` | `[800, 700]` | `[800, 700]` |
| `window_totals([800, 700], 2)` | `[1500]` | `[1500]` |
| `cheapest_stay` với 365.000 đêm trong file test, k = 90.000 | `(0, 94455000)`, dưới 2 giây | `(0, 94455000)`, 0,033429 giây |

Ở bộ lớn, cứ 900 đêm thì các giá từ 600 đến 1499 xuất hiện mỗi giá một lần. Kỳ nào cũng đủ 100 chu kỳ nên tổng là 90.000 * (600 + 1499) / 2 = 94.455.000 và ngày 0 được chọn.

## 6. Độ phức tạp, số phép cộng

Tính lại từng kỳ mất O(n * k). Nếu cộng từ 0 thì có (n - k + 1) * k = 275.001 * 90.000 = 24.750.090.000 phép cộng.

Cửa sổ trượt mất O(n). Kỳ đầu cần 90.000 phép cộng, sau đó trượt 275.000 lần nên tổng cộng có 365.000 phép cộng và 275.000 phép trừ.
