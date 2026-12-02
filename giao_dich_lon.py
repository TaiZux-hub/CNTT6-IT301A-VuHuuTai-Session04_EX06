def largest(transactions):
    """Trả về giao dịch lớn nhất; list rỗng thì trả về None."""
    if len(transactions) == 0:
        return None

    if len(transactions) == 1:
        return transactions[0]

    # Chỉ gọi đệ quy một lần và lưu kết quả để dùng lại.
    largest_rest = largest(transactions[1:])

    if transactions[0] > largest_rest:
        return transactions[0]
    return largest_rest


if __name__ == "__main__":
    june = [150000, 2500000, 49000, 1000000, 320000]
    print("Giao dịch lớn nhất tháng 6:", largest(june))
    print("Một giao dịch:", largest([75000]))
    print("Tháng chưa có giao dịch:", largest([]))

    growing = [10000 * k for k in range(1, 31)]
    print("30 giao dịch tăng dần:", largest(growing))
    print("Số giao dịch tháng 6 không đổi:", len(june))
