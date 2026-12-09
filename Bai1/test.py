SAMPLE_BILLS = [45000, 120000, 59000, 35000, 210000, 65000]

count = 1
def total_points(bills):
    """Tổng điểm: mỗi hóa đơn được (số tiền // 10000) điểm. Đệ quy, không vòng lặp."""
    global count
    if len(bills) == 0:
        return 0

    print(f"{count}. {bills[0]}đ")
    count = count + 1
    score = bills[0] // 10000
    return score + total_points(bills[1:])

print(total_points(SAMPLE_BILLS))
print()

def count_big(bills, threshold):
    """Số hóa đơn có số tiền >= threshold. Đệ quy, không vòng lặp."""
    if bills[0] <= threshold:
        return 0
    return 1 + count_big(bills[1:], threshold)

print(count_big(SAMPLE_BILLS, 40000))