from statistics import median
from time import perf_counter
from timeit import repeat

from bao_cao_ca import make_big_orders, report_fast


def main():
    orders = make_big_orders(50_000)

    single_times = []
    for _ in range(20):
        start = perf_counter()
        report_fast(orders, 3)
        single_times.append((perf_counter() - start) * 1000)

    group_times = repeat(lambda: report_fast(orders, 3), repeat=5, number=10)
    group_times = [seconds * 1000 / 10 for seconds in group_times]

    print("report_fast trên 50.000 đơn (ms mỗi lần)")
    for name, times in (
        ("20 lần perf_counter", single_times),
        ("timeit.repeat (5 nhóm, mỗi nhóm 10 lần)", group_times),
    ):
        print(
            f"{name}: nhỏ nhất {min(times):.3f}, "
            f"lớn nhất {max(times):.3f}, trung vị {median(times):.3f}"
        )


if __name__ == "__main__":
    main()
