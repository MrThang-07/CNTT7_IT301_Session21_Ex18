"""Đo mảng cộng dồn so với cộng trực tiếp khi có cả câu hỏi tổng và yêu cầu đổi giá."""
import platform
import random
from timeit import repeat

from gia_thay_doi import answer_requests, answer_requests_brute, build_prefix, update_price

NIGHTS, REQUESTS = 20_000, 2_000


def make_requests(rng, ratio, width):
    """Đúng ratio * REQUESTS yêu cầu "set" (đêm, giá ngẫu nhiên), còn lại là "sum" rộng width đêm."""
    sets = round(REQUESTS * ratio)
    kinds = ["set"] * sets + ["sum"] * (REQUESTS - sets)
    rng.shuffle(kinds)
    requests = []
    for kind in kinds:
        if kind == "set":
            requests.append(("set", rng.randrange(NIGHTS), rng.randint(10, 60) * 50))
        else:
            lo = rng.randrange(NIGHTS - width + 1)
            requests.append(("sum", lo, lo + width - 1))
    return requests


def best_ms(task, number=1):
    """Thời gian nhỏ nhất qua 5 lần đo, tính bằng mili giây cho một lần gọi."""
    return min(repeat(task, number=number, repeat=5)) / number * 1000


def main():
    print("Python", platform.python_version(), "|", platform.platform(), "|", platform.processor() or platform.machine())
    rng = random.Random(21)
    prices = [rng.randint(10, 60) * 50 for _ in range(NIGHTS)]

    print("\nrộng | tỉ lệ set | cộng dồn ms | trực tiếp ms | số ô đã sửa | ô TB/lần")
    for width in (10, 1000):
        for ratio in (0, 0.001, 0.005, 0.01, 0.02, 0.1, 0.5, 0.9):
            requests = make_requests(random.Random(width * 1000 + int(ratio * 1000)), ratio, width)
            results, touched = answer_requests(prices, requests)
            brute = answer_requests_brute(prices, requests)
            assert all(a == b if r[0] == "sum" else (a > 0) == (b == 1) for r, a, b in zip(requests, results, brute))
            fast = best_ms(lambda: answer_requests(prices, requests))
            slow = best_ms(lambda: answer_requests_brute(prices, requests))
            changed = sum(1 for r, a in zip(requests, results) if r[0] == "set" and a)
            average = touched / changed if changed else 0
            print(f"{width} | {ratio:.1%} | {fast:.2f} | {slow:.2f} | {touched} | {average:.0f}")

    print("\nMột lần dựng mảng (ms):", round(best_ms(lambda: build_prefix(prices), 50), 3))
    current = list(prices)
    prefix = build_prefix(current)
    for label, night in (("giữa (trung bình)", NIGHTS // 2), ("đêm 0 (xấu nhất)", 0)):
        def change(night=night):
            update_price(current, prefix, night, current[night] + 1)
        print("Sửa tại chỗ,", label, "(ms):", round(best_ms(change, 50), 3))


if __name__ == "__main__":
    main()
