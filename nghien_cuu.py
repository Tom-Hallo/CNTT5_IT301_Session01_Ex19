"""So sánh hiệu năng duplicate_codes giữa cách sắp xếp bản sao và collections.Counter."""
import random
import timeit
from collections import Counter
from cskh import duplicate_codes


def duplicate_codes_counter(orders):
    """Tìm mã đơn xuất hiện từ 2 lần trở lên bằng collections.Counter và sắp xếp tăng dần."""
    counts = Counter(order["code"].strip().upper() for order in orders)
    return sorted(code for code, freq in counts.items() if freq >= 2)


def duplicate_codes_counter_unsorted(orders):
    """Tìm mã đơn xuất hiện từ 2 lần trở lên bằng Counter mà không gọi sorted()."""
    counts = Counter(order["code"].strip().upper() for order in orders)
    return [code for code, freq in counts.items() if freq >= 2]


def build_sample_orders(n=200000):
    rng = random.Random(42)
    codes = [f"DH{rng.randint(100000, 290000)}" for _ in range(n)]
    return [{"code": c, "buyer": "user.test", "status": "Đang giao"} for c in codes]


if __name__ == "__main__":
    sample_orders = build_sample_orders(200000)
    assert duplicate_codes(sample_orders) == duplicate_codes_counter(sample_orders)

    t_sort = min(timeit.repeat(lambda: duplicate_codes(sample_orders), number=3, repeat=3)) / 3
    t_counter_sorted = min(timeit.repeat(lambda: duplicate_codes_counter(sample_orders), number=3, repeat=3)) / 3
    t_counter_raw = min(timeit.repeat(lambda: duplicate_codes_counter_unsorted(sample_orders), number=3, repeat=3)) / 3

    print(f"Số lượng đơn: {len(sample_orders)}")
    print(f"1. Bản sắp xếp (cskh.duplicate_codes): {t_sort:.6f} giây")
    print(f"2. Bản Counter + sorted():             {t_counter_sorted:.6f} giây")
    print(f"3. Bản Counter không sorted():         {t_counter_raw:.6f} giây")
    print("Thứ tự kết quả Counter chưa sort có bằng tăng dần không?:",
          duplicate_codes_counter_unsorted(sample_orders) == duplicate_codes(sample_orders))
