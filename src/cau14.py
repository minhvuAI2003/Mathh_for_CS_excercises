# Câu 14: Diện tích bao lồi của tập điểm (>= 15 điểm) bằng 3 phương pháp: Andrew, Jarvis, Graham
# Diện tích đa giác bao lồi tính bằng công thức Shoelace (Gauss).
import os
from functools import cmp_to_key

DIEM_MAC_DINH = [(2, 1), (5, -1), (9, 0), (12, 2), (14, 6), (13, 10), (10, 13), (6, 14),
                 (2, 12), (4, 13), (-1, 8), (0, 4), (4, 4), (7, 6), (9, 9), (5, 9),
                 (11, 5), (3, 8), (8, 2), (6, 11), (12, 8)]


def nhap_diem():
    s = input(f"Số điểm (>= 15, Enter = dùng {len(DIEM_MAC_DINH)} điểm mặc định): ").strip()
    if s == "":
        return DIEM_MAC_DINH
    k = max(15, int(s))
    return [tuple(float(v) for v in input(f"  Điểm {i + 1} (x y): ").split()) for i in range(k)]


def cross(o, a, b):
    """Tích có hướng OA x OB: > 0 rẽ trái, < 0 rẽ phải, = 0 thẳng hàng."""
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def kc2(a, b):
    return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2


def andrew(diem):
    """Monotone chain: sắp xếp theo (x, y), dựng chuỗi dưới và chuỗi trên. O(n log n)."""
    p = sorted(set(diem))
    duoi, tren = [], []
    for q in p:
        while len(duoi) >= 2 and cross(duoi[-2], duoi[-1], q) <= 0:
            duoi.pop()
        duoi.append(q)
    for q in reversed(p):
        while len(tren) >= 2 and cross(tren[-2], tren[-1], q) <= 0:
            tren.pop()
        tren.append(q)
    return duoi[:-1] + tren[:-1]


def jarvis(diem):
    """Gói quà: từ điểm hiện tại chọn điểm sao cho mọi điểm khác nằm bên trái. O(n·h)."""
    p = list(set(diem))
    bat_dau = min(p)
    bao, hien_tai = [], bat_dau
    while True:
        bao.append(hien_tai)
        ung_vien = p[0] if p[0] != hien_tai else p[1]
        for r in p:
            c = cross(hien_tai, ung_vien, r)
            if c < 0 or (c == 0 and kc2(hien_tai, r) > kc2(hien_tai, ung_vien)):
                ung_vien = r
        hien_tai = ung_vien
        if hien_tai == bat_dau:
            return bao


def graham(diem):
    """Chọn điểm thấp nhất làm gốc, sắp xếp theo góc cực, duyệt bằng ngăn xếp. O(n log n)."""
    p = list(set(diem))
    goc = min(p, key=lambda q: (q[1], q[0]))
    con_lai = [q for q in p if q != goc]

    def so_sanh(a, b):
        c = cross(goc, a, b)
        if c != 0:
            return -1 if c > 0 else 1
        return kc2(goc, a) - kc2(goc, b)

    con_lai.sort(key=cmp_to_key(so_sanh))
    loc = []                                # cùng góc cực thì chỉ giữ điểm xa gốc nhất
    for i, q in enumerate(con_lai):
        if i + 1 < len(con_lai) and cross(goc, q, con_lai[i + 1]) == 0:
            continue
        loc.append(q)
    ngan_xep = [goc]
    for q in loc:
        while len(ngan_xep) >= 2 and cross(ngan_xep[-2], ngan_xep[-1], q) <= 0:
            ngan_xep.pop()
        ngan_xep.append(q)
    return ngan_xep


def dien_tich_shoelace(bao):
    tong = 0
    for i in range(len(bao)):
        (x1, y1), (x2, y2) = bao[i], bao[(i + 1) % len(bao)]
        tong += x1 * y2 - x2 * y1
    return abs(tong) / 2


def chuan_hoa(bao):
    """Đưa về cùng điểm bắt đầu (nhỏ nhất) để so sánh thứ tự các đỉnh."""
    i = bao.index(min(bao))
    return bao[i:] + bao[:i]


if __name__ == "__main__":
    print("=== CÂU 14: DIỆN TÍCH BAO LỒI (Andrew, Jarvis, Graham) ===")
    diem = nhap_diem()
    b1, b2, b3 = andrew(diem), jarvis(diem), graham(diem)
    s1 = dien_tich_shoelace(b1)
    dinh = chuan_hoa(b1)
    print(f"Kết quả: bao lồi có {len(dinh)} đỉnh:")
    for i in range(0, len(dinh), 6):
        print("  " + ", ".join(str(q) for q in dinh[i:i + 6]))
    print(f"  Diện tích theo Andrew = {s1}")
    print(f"  Diện tích theo Jarvis = {dien_tich_shoelace(b2)}")
    print(f"  Diện tích theo Graham = {dien_tich_shoelace(b3)}")

    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        fig, ax = plt.subplots(figsize=(7, 6.4))
        ax.scatter(*zip(*diem), color="#888888", zorder=3, label="điểm trong tập")
        vong = chuan_hoa(b1) + [chuan_hoa(b1)[0]]
        ax.plot(*zip(*vong), color="#1f5fbf", lw=2, zorder=2, label="bao lồi")
        ax.fill(*zip(*vong), color="#1f5fbf", alpha=0.08)
        ax.scatter(*zip(*b1), color="#1f5fbf", s=60, zorder=4)
        for q in b1:
            ax.annotate(f"{q}", q, textcoords="offset points", xytext=(6, 6), fontsize=9)
        ax.set_title(f"Bao lồi của {len(diem)} điểm: {len(b1)} đỉnh, diện tích = {s1}")
        ax.set_aspect("equal")
        ax.grid(alpha=0.3)
        ax.legend(loc="lower right")
        thu_muc = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "hinh")
        os.makedirs(thu_muc, exist_ok=True)
        fig.savefig(os.path.join(thu_muc, "cau14_bao_loi.png"), dpi=130, bbox_inches="tight")
    except ImportError:
        pass
