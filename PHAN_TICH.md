# PHAN_TICH.md – Tính giao dịch lớn nhất tháng

## 1. Vì sao `largest([])` gây `IndexError`?

Mã cũ chỉ có trường hợp cơ sở `len(transactions) == 1`. Với list rỗng, điều kiện này sai, nên hàm tiếp tục truy cập `transactions[0]` và `transactions[1:]`. List rỗng không có phần tử ở vị trí 0 nên phát sinh `IndexError`.

Cần bổ sung trường hợp cơ sở cho list rỗng:

```python
if len(transactions) == 0:
    return None
if len(transactions) == 1:
    return transactions[0]
```

Như vậy list rỗng trả về `None`, còn list một phần tử trả về chính phần tử đó.

## 2. Cây lời gọi của mã hiện tại

Mã cũ:

```python
def largest(transactions):
    if len(transactions) == 1:
        return transactions[0]
    if transactions[0] > largest(transactions[1:]):
        return transactions[0]
    return largest(transactions[1:])
```

### List tăng dần `[1, 2, 3]`

Vì phần tử đầu luôn nhỏ hơn phần tử lớn nhất của phần còn lại, điều kiện so sánh luôn sai. Mỗi lời gọi không phải cơ sở gọi `largest()` hai lần trên cùng phần còn lại.

```text
largest([1, 2, 3])
├── largest([2, 3])
│   ├── largest([3])  -> 3
│   └── largest([3])  -> 3
└── largest([2, 3])
    ├── largest([3])  -> 3
    └── largest([3])  -> 3
```

Đếm tất cả các lần vào hàm, gồm cả lời gọi lặp và lời gọi cơ sở:
- `largest([1, 2, 3])`: 1 lần
- Hai lời gọi `largest([2, 3])`: 2 lần
- Bốn lời gọi `largest([3])`: 4 lần

**Tổng cộng: 7 lời gọi.**

### List giảm dần `[3, 2, 1]`

Ở mỗi tầng, phần tử đầu lớn hơn kết quả của phần còn lại, nên điều kiện đúng và hàm không thực hiện lời gọi đệ quy thứ hai.

```text
largest([3, 2, 1])
└── largest([2, 1])
    └── largest([1])  -> 1
```

**Tổng cộng: 3 lời gọi.** List giảm dần chạy nhanh hơn vì mỗi tầng chỉ gọi đệ quy một lần.

## 3. Số lời gọi của mã hiện tại

Với list tăng dần, số lời gọi thỏa mãn:

- `T(1) = 1`
- `T(n) = 1 + 2T(n-1)` với `n > 1`

Suy ra `T(n) = 2^n - 1`.

Với list giảm dần, mỗi tầng chỉ gọi một lần:
- `T(1) = 1`
- `T(n) = 1 + T(n-1) = n`

| Độ dài list | Tăng dần – số lời gọi | Giảm dần – số lời gọi |
|---:|---:|---:|
| 10 | 1.023 | 10 |
| 15 | 32.767 | 15 |
| 20 | 1.048.575 | 20 |

Số lời gọi của list tăng dần tăng theo hàm mũ vì mỗi tầng tạo hai nhánh đệ quy. Với list giảm dần, điều kiện so sánh đúng ở từng tầng nên chỉ có một nhánh.

## 4. Sửa phần ghép để chỉ gọi đệ quy một lần

Lưu kết quả của bài toán nhỏ hơn vào biến rồi dùng lại:

```python
largest_rest = largest(transactions[1:])

if transactions[0] > largest_rest:
    return transactions[0]
return largest_rest
```

Sau khi sửa:
- List rỗng: 1 lần gọi hàm, trả về `None`.
- List không rỗng dài `n`: có `n` lần vào hàm (nếu tính cả lời gọi cơ sở với list một phần tử).
- Số lời gọi là tuyến tính, `O(n)`.
- Phần so sánh cũng thực hiện tối đa `n - 1` lần.

## 5. Chi phí tạo lát cắt `transactions[1:]`

Mỗi lời gọi với list có độ dài lớn hơn 1 tạo một list lát cắt mới, có độ dài ít hơn list hiện tại một phần tử.

Với list dài `n`, các lát cắt có độ dài:

`n-1, n-2, ..., 2, 1`

Tổng số phần tử được sao chép:

`(n-1) + (n-2) + ... + 1 = n(n-1)/2`

Vì vậy:
- Số lần gọi hàm và số lần so sánh là `O(n)`.
- Nhưng do sao chép lát cắt, tổng thời gian thực tế của cách viết này là `O(n²)`.
- Bộ nhớ phụ do các lát cắt và ngăn xếp đệ quy cũng có thể đạt `O(n²)` nếu tính tổng các list lát cắt còn tồn tại trong lúc đệ quy.

Với giới hạn chỉ vài trăm giao dịch mỗi tháng, lượng sao chép này thường vẫn ở mức có thể chấp nhận được. Quan trọng nhất là đã loại bỏ sự tăng trưởng theo hàm mũ gây treo với list tăng dần. Nếu cần tối ưu hơn cho dữ liệu rất lớn, có thể dùng hàm phụ đệ quy với chỉ số để tránh tạo lát cắt, nhưng bài này đang yêu cầu giữ khuôn `transactions[1:]`.

## 6. Bốn bộ dữ liệu kiểm thử

| Trường hợp | Dữ liệu | Kết quả mong đợi |
|---|---|---:|
| List rỗng | `[]` | `None` |
| Một phần tử | `[75000]` | `75000` |
| List tăng dần | `[10000, 20000, 30000]` | `30000` |
| Hai giao dịch bằng nhau và cùng lớn nhất | `[10000, 50000, 50000, 20000]` | `50000` |

## 7. Kết luận

Lỗi với người dùng mới xuất phát từ việc thiếu trường hợp cơ sở cho list rỗng. Tình trạng treo với list tăng dần xuất phát từ việc gọi đệ quy hai lần trên cùng phần còn lại khi điều kiện so sánh sai.

Bản sửa trả về `None` cho list rỗng, xử lý đúng list một phần tử, và chỉ gọi đệ quy một lần ở mỗi tầng. Vì vậy số lời gọi giảm từ cấp số mũ xuống tuyến tính. Cách dùng lát cắt vẫn tạo chi phí sao chép `O(n²)`, nhưng phù hợp với giới hạn vài trăm giao dịch được nêu trong đề bài.
