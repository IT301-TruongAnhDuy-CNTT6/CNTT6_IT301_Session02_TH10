import platform
import random
import sys
import timeit


def measure_sorted_ms(data, number=5):
    total_seconds = timeit.timeit(lambda: sorted(data), number=number)
    return (total_seconds / number) * 1000


if __name__ == "__main__":
    size = 200000
    rng = random.Random(10)

    random_numbers = [rng.randint(0, size) for _ in range(size)]
    sorted_numbers = list(range(size))
    reversed_numbers = list(range(size, 0, -1))
    nearly_sorted_numbers = list(range(size))
    for _ in range(size // 200):
        i = rng.randrange(size)
        j = rng.randrange(size)
        nearly_sorted_numbers[i], nearly_sorted_numbers[j] = nearly_sorted_numbers[j], nearly_sorted_numbers[i]

    datasets = [
        ("Ngẫu nhiên", random_numbers),
        ("Đã xếp", sorted_numbers),
        ("Xếp ngược", reversed_numbers),
        ("Đã xếp, đảo 1%", nearly_sorted_numbers),
    ]

    print("Python:", sys.version.split()[0], "| OS:", platform.system(), platform.release(), "| CPU:", platform.processor())
    print("Dữ liệu 200.000 số | Thời gian sorted (ms)")
    for label, dataset in datasets:
        elapsed_ms = measure_sorted_ms(dataset)
        print(f"{label} | {elapsed_ms:.3f}")

    tied_players = [
        ["ShadowFox", 2350],
        ["Bông", 1980],
        ["KiraVN", 2350],
        ["Zed99", 1980],
    ]
    ranked_players = sorted(tied_players, key=lambda player: player[1], reverse=True)
    print("Minh họa tính ổn định (bằng điểm giữ nguyên thứ tự đăng ký):")
    print("Danh sách gốc:", tied_players)
    print("Sau sorted(reverse=True):", ranked_players)
