"""Nghiên cứu mở rộng: Timsort và tính ổn định của sorted. Chạy: python nghien_cuu.py"""
import random
import timeit

N = 200000


def main():
    rng = random.Random(2026)
    ngau_nhien = [rng.randint(0, 10**9) for _ in range(N)]
    da_xep = sorted(ngau_nhien)
    xep_nguoc = da_xep[::-1]

    # gần như đã xếp: đổi chỗ ngẫu nhiên 1% số cặp
    gan_xep = da_xep[:]
    for _ in range(N // 100):
        i = rng.randrange(N)
        j = rng.randrange(N)
        gan_xep[i], gan_xep[j] = gan_xep[j], gan_xep[i]

    print("Dữ liệu | sorted 200.000 số (ms), lấy lần nhỏ nhất trong 5 lần")
    for ten, data in [("Ngẫu nhiên", ngau_nhien), ("Đã xếp", da_xep),
                      ("Xếp ngược", xep_nguoc), ("Đã xếp, đảo 1%", gan_xep)]:
        t = min(timeit.repeat(lambda: sorted(data), repeat=5, number=1))
        print(ten + " | " + str(round(t * 1000, 1)))

    # ví dụ về tính ổn định: An và Bình cùng 50 điểm, An đăng ký trước
    ds = [["An", 50], ["Bình", 50], ["Cường", 90]]
    on_dinh = sorted(ds, key=lambda p: -p[1])
    print("sorted:", [p[0] for p in on_dinh])

    # selection sort kiểu hoán đổi, không ổn định, để so sánh
    b = [p[:] for p in ds]
    for i in range(len(b)):
        max_i = i
        for j in range(i + 1, len(b)):
            if b[j][1] > b[max_i][1]:
                max_i = j
        b[i], b[max_i] = b[max_i], b[i]
    print("selection sort:", [p[0] for p in b])


if __name__ == "__main__":
    main()
