"""Mô phỏng quy trình thu nhỏ để HỌC. Chỉ dùng thư viện chuẩn. Giải thích ở docs/18.

Mô phỏng sự kiện rời rạc: hồ sơ đến ngẫu nhiên, xếp hàng chờ người rảnh, làm việc, rồi đi tiếp.
Giờ làm việc được coi là liên tục (không có đêm, cuối tuần).

    python3 tools/mini_sim.py            # so sánh các kịch bản
    python3 tools/mini_sim.py --kiem     # kiểm script bằng công thức hàng đợi
"""
import heapq
import math
import random
import statistics as st
import sys
from collections import defaultdict, deque


# 1. Phân phối thời gian xử lý (phút)
def mu(tb):
    return lambda r: r.expovariate(1 / tb)


def chuan(tb, lech):
    return lambda r: max(0.0, r.gauss(tb, lech))


# 2. Mô hình: việc = (vai trò, thời gian); duong_di chọn các việc cho từng hồ sơ
VIEC = {
    'Kiểm tra yêu cầu': ('Mua hàng', chuan(10, 2)),
    'Trưởng phòng duyệt': ('Trưởng phòng', mu(8)),
    'Xin báo giá': ('Mua hàng', chuan(45, 10)),
    'Giám đốc duyệt': ('Giám đốc', mu(20)),
    'Tạo đơn mua': ('Mua hàng', chuan(10, 2)),
}
NGUOI = {'Mua hàng': 2, 'Trưởng phòng': 1, 'Giám đốc': 1}
LUONG_GIO = {'Mua hàng': 100, 'Trưởng phòng': 200, 'Giám đốc': 400}  # nghìn đồng/giờ, tự đặt


def duong_di(p_bao_gia):
    def chon(r):
        giua = ['Xin báo giá', 'Giám đốc duyệt'] if r.random() < p_bao_gia else []
        return ['Kiểm tra yêu cầu', 'Trưởng phòng duyệt'] + giua + ['Tạo đơn mua']
    return chon


# 3. Bộ mô phỏng: một lần chạy
def chay(viec, nguoi, duong, moi_gio, so_ho_so, hat_giong, bo_dau=0.1):
    r = random.Random(hat_giong)
    ranh, hang = dict(nguoi), {k: deque() for k in nguoi}
    su_kien, dem = [], 0
    ban, cho, tong = defaultdict(float), defaultdict(list), []
    xu_ly = defaultdict(float)
    bo = int(so_ho_so * bo_dau)          # bỏ giai đoạn đầu, khi hệ thống còn trống

    t = 0.0
    for i in range(so_ho_so):
        t += r.expovariate(moi_gio / 60)
        heapq.heappush(su_kien, (t, dem, 'den', (i, t, duong(r), 0)))
        dem += 1
    ket_thuc = t                         # chỉ đo mức bận đến lúc hồ sơ cuối cùng đến

    while su_kien:
        now, _, loai, hs = heapq.heappop(su_kien)
        i, den, buoc, k = hs
        if loai == 'xong':
            vt = viec[buoc[k]][0]
            ranh[vt] += 1
            can_xep = [vt]
            k += 1
            hs = (i, den, buoc, k)
            if k == len(buoc) and i >= bo:
                tong.append(now - den)
        else:
            can_xep = []
        if k < len(buoc):
            vt = viec[buoc[k]][0]
            hang[vt].append((now, hs))
            can_xep.append(vt)
        for vt in can_xep:
            while ranh[vt] and hang[vt]:
                luc_vao, h = hang[vt].popleft()
                ten = h[2][h[3]]
                d = viec[ten][1](r)
                ranh[vt] -= 1
                ban[vt] += max(0.0, min(now + d, ket_thuc) - now)
                if h[0] >= bo:
                    cho[ten].append(now - luc_vao)
                    xu_ly[vt] += d
                heapq.heappush(su_kien, (now + d, dem, 'xong', h))
                dem += 1
    return {
        'T': st.mean(tong),
        'p90': sorted(tong)[int(0.9 * len(tong))],
        'ban': {k: ban[k] / (nguoi[k] * ket_thuc) for k in nguoi},
        'cho': {k: st.mean(v) for k, v in cho.items()},
        'phi': sum(xu_ly[k] / 60 * LUONG_GIO.get(k, 0) for k in nguoi) / len(tong),
    }


# 4. Chạy lặp và lấy khoảng tin cậy 95% (30 lần, t = 2,045)
def lap(n=30, **kw):
    kq = [chay(hat_giong=s, **kw) for s in range(n)]
    T = [k['T'] for k in kq]
    tb = lambda f: st.mean(f(k) for k in kq)
    return {
        'T': st.mean(T), 'sai_so': 2.045 * st.stdev(T) / math.sqrt(n), 'p90': tb(lambda k: k['p90']),
        'ban': {v: tb(lambda k: k['ban'][v]) for v in kq[0]['ban']},
        'cho': {v: tb(lambda k: k['cho'][v]) for v in kq[0]['cho']},
        'phi': tb(lambda k: k['phi']),
    }


def so(x, le=1):
    return f'{x:.{le}f}'.replace('.', ',')


def kiem():
    print('Một bước, xử lý trung bình 12 phút. So với công thức M/M/1 và M/M/2:')
    for c, lam in ((1, 4), (2, 4), (2, 4.8)):
        k = lap(viec={'V': ('X', mu(12))}, nguoi={'X': c}, duong=lambda r: ['V'], moi_gio=lam, so_ho_so=10000)
        dung = 12 / (1 - (lam / 5 / c) ** c)
        print(f'  {c} người, {so(lam)}/giờ: mô phỏng {so(k["T"])} ± {so(k["sai_so"])} phút; công thức {so(dung)}')


KICH_BAN = [
    ('A. Hiện tại', 2.8, {}, 0.30),
    ('B. Thêm 20% yêu cầu', 2.8 * 1.2, {}, 0.30),
    ('C. B + 1 trưởng phòng', 2.8 * 1.2, {'Trưởng phòng': 2}, 0.30),
    ('D. B + 1 nhân viên mua hàng', 2.8 * 1.2, {'Mua hàng': 3}, 0.30),
    ('E. B + giảm xin báo giá còn 15%', 2.8 * 1.2, {}, 0.15),
]


def main():
    for ten, lam, them, p in KICH_BAN:
        k = lap(viec=VIEC, nguoi={**NGUOI, **them}, duong=duong_di(p), moi_gio=lam, so_ho_so=3000)
        print(f'{ten}: {so(k["T"])} ± {so(k["sai_so"])} phút; 90% xong trong {so(k["p90"], 0)} phút; '
              f'nhân công {so(k["phi"], 0)} nghìn đồng/hồ sơ')
        print('   mức bận: ' + ', '.join(f'{v} {x:.0%}' for v, x in k['ban'].items()))
        print('   chờ (phút): ' + ', '.join(f'{v} {so(x)}' for v, x in k['cho'].items()))


if __name__ == '__main__':
    kiem() if '--kiem' in sys.argv else main()
