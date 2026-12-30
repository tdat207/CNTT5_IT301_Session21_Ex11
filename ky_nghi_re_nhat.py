"""Tìm kỳ nghỉ k đêm liên tiếp rẻ nhất trong bảng giá từng đêm trên iVIVU: cửa sổ trượt kích thước cố định."""


def window_totals(nightly, k):
    """Tổng giá của mọi kỳ nghỉ k đêm liên tiếp; k > số đêm trả []; k <= 0 báo ValueError("số đêm phải lớn hơn 0")."""
    if k <= 0:
        raise ValueError("số đêm phải lớn hơn 0")

    if k > len(nightly):
        return []

    total = 0
    for i in range(k):
        total += nightly[i]

    totals = [total]

    for i in range(k, len(nightly)):
        # Thêm đêm mới và bỏ đêm đầu của kỳ trước.
        total += nightly[i]
        total -= nightly[i - k]
        totals.append(total)

    return totals


def cheapest_stay(nightly, k):
    """Trả (ngày nhận phòng, tổng giá) của kỳ nghỉ k đêm rẻ nhất, bằng giá thì lấy ngày sớm nhất; không có kỳ nào thì None."""
    totals = window_totals(nightly, k)

    if not totals:
        return None

    best_day = 0
    for day in range(1, len(totals)):
        # Chỉ đổi khi rẻ hơn để giữ ngày sớm nhất nếu bằng giá.
        if totals[day] < totals[best_day]:
            best_day = day

    return best_day, totals[best_day]


def stays_within(nightly, k, budget):
    """List ngày nhận phòng (tăng dần) của các kỳ nghỉ k đêm có tổng giá không vượt budget."""
    totals = window_totals(nightly, k)
    days = []

    for day in range(len(totals)):
        if totals[day] <= budget:
            days.append(day)

    return days


def stay_report(nightly, k, budget):
    """Hai dòng báo cáo cho khách; bảng giá không đủ k đêm thì trả một dòng thông báo."""
    best = cheapest_stay(nightly, k)

    if best is None:
        return [f"{k} đêm: bảng giá chỉ có {len(nightly)} đêm"]

    best_day, total = best
    days = stays_within(nightly, k, budget)
    day_text = "không có ngày nào"

    if days:
        day_numbers = []
        for day in days:
            day_numbers.append(str(day))

        day_text = ", ".join(day_numbers)

    lines = []
    lines.append(f"{k} đêm rẻ nhất: nhận ngày {best_day}, tổng {total}")
    lines.append(f"Vừa ngân sách {budget}: nhận ngày {day_text}")

    return lines


if __name__ == "__main__":
    nightly = [800, 800, 950, 1200, 1200, 800, 750, 750, 800, 950, 1300, 1300, 850, 700]
    for k, budget in [(3, 2500), (3, 2000), (14, 14000), (15, 9999)]:
        for line in stay_report(nightly, k, budget):
            print(line)
    try:
        stay_report(nightly, 0, 1000)
    except ValueError as error:
        print("Lỗi:", error)
