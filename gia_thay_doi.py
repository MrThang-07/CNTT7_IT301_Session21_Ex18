"""Trả lời câu hỏi tổng tiền theo khoảng đêm khi giá phòng còn thay đổi trên iVIVU: mảng cộng dồn và chi phí cập nhật."""


def build_prefix(prices):
    """Mảng cộng dồn có số 0 ở đầu: prefix[i] là tổng i giá đầu tiên."""
    prefix = [0]
    for price in prices:
        prefix.append(prefix[-1] + price)
    return prefix


def range_sum(prefix, lo, hi):
    """Tổng giá các đêm từ lo đến hi (tính cả hai đầu) bằng một phép trừ; khoảng không hợp lệ trả None."""
    nights = len(prefix) - 1
    if lo < 0 or hi >= nights or lo > hi:
        return None
    return prefix[hi + 1] - prefix[lo]


def update_price(prices, prefix, night, new_price):
    """Đổi giá một đêm và sửa mảng cộng dồn TẠI CHỖ từ vị trí night + 1 trở đi; trả số ô prefix đã sửa (0 nếu không hợp lệ hoặc giá không đổi)."""
    if night < 0 or night >= len(prices) or new_price <= 0 or new_price == prices[night]:
        return 0
    delta = new_price - prices[night]
    prices[night] = new_price
    for i in range(night + 1, len(prefix)):
        prefix[i] += delta
    return len(prices) - night


def answer_requests(prices, requests):
    """Xử lý lần lượt các yêu cầu ("sum", lo, hi) và ("set", night, price) trên BẢN SAO của prices; trả (danh sách kết quả, tổng số ô prefix đã sửa)."""
    current = list(prices)
    prefix = build_prefix(current)
    results, touched = [], 0
    for request in requests:
        if request[0] == "sum":
            results.append(range_sum(prefix, request[1], request[2]))
        elif request[0] == "set":
            changed = update_price(current, prefix, request[1], request[2])
            touched += changed
            results.append(changed)
        else:
            results.append(None)
    return results, touched


def answer_requests_brute(prices, requests):
    """Bản đối chiếu không dùng mảng cộng dồn: "sum" cộng trực tiếp, "set" gán thẳng (kết quả của "set" là 1 nếu đổi được, 0 nếu không); trả danh sách kết quả."""
    current = list(prices)
    results = []
    for request in requests:
        if request[0] == "sum":
            lo, hi = request[1], request[2]
            valid = 0 <= lo <= hi < len(current)
            results.append(sum(current[lo:hi + 1]) if valid else None)
        elif request[0] == "set":
            night, price = request[1], request[2]
            valid = 0 <= night < len(current) and price > 0 and price != current[night]
            if valid:
                current[night] = price
            results.append(1 if valid else 0)
        else:
            results.append(None)
    return results


if __name__ == "__main__":
    prices = [850, 850, 920, 1100, 1250, 1250, 900]
    prefix = build_prefix(prices)
    print(prefix)
    print(range_sum(prefix, 2, 4), range_sum(prefix, 0, 6), range_sum(prefix, 5, 3), range_sum(prefix, 4, 7))
    requests = [("sum", 2, 4), ("set", 3, 1300), ("sum", 2, 4), ("set", 6, 950), ("sum", 0, 6), ("set", 0, 850), ("set", 9, 500), ("sum", 6, 6)]
    print(answer_requests(prices, requests))
    print(answer_requests_brute(prices, requests))
    print(prices)
