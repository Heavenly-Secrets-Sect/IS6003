"""Engine BPMN thu nhỏ để HỌC cách một BPMS hoạt động. Không dùng cho công việc thật.

Đọc thẳng diagrams/02-duyet-mua-hang-to-be.bpmn, chạy 6 kịch bản kiểm thử ở docs/12 (mục 10.7)
và 1 kịch bản quá hạn. Chỉ dùng thư viện chuẩn.

    python3 tools/mini_bpms.py             # in kết quả từng kịch bản
    python3 tools/mini_bpms.py --log       # in nhật ký dạng CSV, dùng được cho process mining
"""
import csv
import heapq
import os
import sys
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta

NS = '{http://www.omg.org/spec/BPMN/20100524/MODEL}'
MODEL = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'diagrams', '02-duyet-mua-hang-to-be.bpmn')
HAN_MUC = 20_000_000


# 1. Kho mô hình: đọc sơ đồ
def load(path):
    proc = ET.parse(path).getroot().find(NS + 'process')
    nodes, flows, lanes = {}, [], {}
    for e in proc:
        tag = e.tag.replace(NS, '')
        if tag == 'laneSet':
            lanes = {r.text: l.get('name') for l in e for r in l.findall(NS + 'flowNodeRef')}
        elif tag == 'sequenceFlow':
            flows.append((e.get('sourceRef'), e.get('targetRef'), e.get('name')))
        else:
            nodes[e.get('id')] = {'type': tag, 'name': e.get('name'), 'on': e.get('attachedToRef')}
    return nodes, flows, lanes


# 2. Bảng quyết định: lấy dòng đầu tiên khớp
BANG = [
    (lambda d: d['ncc_moi'], 'Thường'),
    (lambda d: d['gia_tri'] + d.get('don_7_ngay', 0) <= HAN_MUC and d['gia_khung'], 'Nhanh'),
    (lambda d: True, 'Thường'),
]


def xac_dinh_luong(d):
    d['luong'] = next(kq for dk, kq in BANG if dk(d))


# 3. Việc của hệ thống và việc của người
SERVICE = {
    'T2': lambda d: d.update(du_ngan_sach=d['gia_tri'] <= d['ngan_sach']),
    'T4': xac_dinh_luong,
    'T7': lambda d: d.update(ma_don='PO-' + d['id']),
    'T3b': lambda d: d.update(so_lan_nhac=d.get('so_lan_nhac', 0) + 1),
}


def duyet_yeu_cau(d):
    if d['nguoi_duyet'] == d['nguoi_yeu_cau']:
        raise PermissionError('BR-01: không được tự duyệt yêu cầu của mình')
    d['tp_dong_y'] = d.get('tp', True)


USER = {'T3': duyet_yeu_cau, 'T6': lambda d: d.update(gd_dong_y=d.get('gd', True))}
GIO = {'T1': 0.2, 'T3': 4, 'T5': 17, 'T6': 12}  # thời gian mô phỏng của việc do người làm
HEN_GIO = {'B1': 8}
CO = {True: 'Có', False: 'Không'}
CONG = {'G1': lambda d: CO[d['du_ngan_sach']], 'G2': lambda d: CO[d['tp_dong_y']],
        'G3': lambda d: d['luong'], 'G4': lambda d: CO[d['gd_dong_y']]}


# 4. Engine: di chuyển token theo thời gian
class Engine:
    def __init__(self, path):
        self.nodes, self.flows, self.lanes = load(path)
        self.log = []

    def run(self, data, start):
        """Chạy một phiên bản quy trình, trả về (kết cục, thời điểm, dữ liệu)."""
        queue, n, ket_cuc = [], 0, None

        def push(t, node):
            nonlocal n
            heapq.heappush(queue, (t, n, node))
            n += 1

        def leave(t, node, nhan=None):
            for a, b, ten in self.flows:
                if a == node and (nhan is None or ten == nhan):
                    push(t, b)

        push(start, next(i for i, v in self.nodes.items() if v['type'] == 'startEvent'))
        while queue:
            t, _, i = heapq.heappop(queue)
            v = self.nodes[i]
            loai = v['type']
            if loai.endswith('Task'):
                gio = data.get('gio', {}).get(i, GIO.get(i, 0))
                for b, w in self.nodes.items():  # hẹn giờ gắn trên cạnh, không hủy việc chính
                    if w['on'] == i and gio > HEN_GIO[b]:
                        self._ghi(data, w['name'], self.lanes.get(b, ''), t + timedelta(hours=HEN_GIO[b]))
                        leave(t + timedelta(hours=HEN_GIO[b]), b)
                t += timedelta(hours=gio)
                try:
                    (SERVICE | USER).get(i, lambda d: None)(data)
                except PermissionError as e:
                    self._ghi(data, 'BỊ CHẶN: ' + v['name'], self.lanes[i], t)
                    return f'Bị chặn ({e})', t, data
                self._ghi(data, v['name'], self.lanes[i], t)
                leave(t, i)
            elif loai == 'exclusiveGateway':
                leave(t, i, CONG[i](data) if i in CONG else None)
            elif loai == 'endEvent':
                self._ghi(data, v['name'], self.lanes[i], t)
                if v['name'] != 'Đã nhắc':  # nhánh nhắc việc không phải kết cục chính
                    ket_cuc = (v['name'], t)
            else:
                leave(t, i)
        return ket_cuc[0], ket_cuc[1], data

    def _ghi(self, d, viec, vai_tro, t):
        self.log.append((d['id'], viec, vai_tro, t.strftime('%Y-%m-%d %H:%M')))


GOC = dict(gia_tri=5_000_000, ngan_sach=100_000_000, gia_khung=True, ncc_moi=False, nguoi_yeu_cau='An', nguoi_duyet='Bình')
KICH_BAN = [
    ('Đơn 5 triệu, đủ điều kiện nhanh', {}, 'Đã gửi đơn mua', 'Nhanh'),
    ('Nhà cung cấp mới', {'ncc_moi': True}, 'Đã gửi đơn mua', 'Thường'),
    ('Đúng 20 triệu (giá trị biên)', {'gia_tri': 20_000_000}, 'Đã gửi đơn mua', 'Nhanh'),
    ('Thiếu ngân sách', {'ngan_sach': 1_000_000}, 'Thiếu ngân sách', None),
    ('Tự duyệt yêu cầu của mình', {'nguoi_duyet': 'An'}, 'Bị chặn', None),
    ('Tách đơn: 15 triệu, 7 ngày qua đã có 15 triệu', {'gia_tri': 15_000_000, 'don_7_ngay': 15_000_000}, 'Đã gửi đơn mua', 'Thường'),
    ('Trưởng phòng duyệt sau 10 giờ', {'gio': {'T3': 10}}, 'Đã gửi đơn mua', 'Nhanh'),
]


def main():
    eng, dau, loi = Engine(MODEL), datetime(2027, 1, 4, 8), 0
    kq = []
    for k, (ten, doi, mong, luong) in enumerate(KICH_BAN, 1):
        d = GOC | doi | {'id': f'{k:03}'}
        ket, t, d = eng.run(d, dau)
        dat = ket.startswith(mong) and d.get('luong') == luong
        loi += not dat
        gio = (t - dau).total_seconds() / 3600
        kq.append(f'{"ĐẠT " if dat else "LỖI "} {k}. {ten}: {ket}; luồng={d.get("luong") or "-"}; {gio:.1f} giờ; nhắc={d.get("so_lan_nhac", 0)}')
    if '--log' in sys.argv:
        w = csv.writer(sys.stdout, lineterminator='\n')
        w.writerow(['case_id', 'activity', 'resource', 'timestamp'])
        w.writerows(sorted(eng.log, key=lambda r: (r[0], r[3])))
    else:
        print('\n'.join(kq))
    sys.exit(bool(loi))


if __name__ == '__main__':
    main()
