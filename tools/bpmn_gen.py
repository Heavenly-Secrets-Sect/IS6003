"""Sinh sơ đồ BPMN 2.0 (.bpmn) và ảnh .svg từ cùng một mô tả. Chỉ dùng thư viện chuẩn.

Cần Python 3.12 trở lên. Chạy: python3 tools/bpmn_gen.py   (ghi đè các file trong diagrams/)
"""
import os
from xml.sax.saxutils import escape, quoteattr

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'diagrams')
CW, RH, X0, Y0 = 150, 112, 30, 30
SIZE = {'task': (116, 70), 'event': (36, 36), 'gw': (50, 50)}
TASKS = {'task': 'task', 'user': 'userTask', 'service': 'serviceTask', 'rule': 'businessRuleTask',
         'send': 'sendTask', 'receive': 'receiveTask', 'manual': 'manualTask', 'sub': 'subProcess'}
EVENTS = {'start': ('startEvent', None), 'start-msg': ('startEvent', 'message'),
          'end': ('endEvent', None), 'catch-msg': ('intermediateCatchEvent', 'message'),
          'catch-timer': ('intermediateCatchEvent', 'timer'), 'bound-timer': ('boundaryEvent', 'timer')}
GWS = {'xor': 'exclusiveGateway', 'and': 'parallelGateway', 'or': 'inclusiveGateway', 'ebg': 'eventBasedGateway'}


def kind(t):
    return 'gw' if t in GWS else 'event' if t in EVENTS else 'task'


def wrap(s, n):
    out = ['']
    for w in s.split():
        if out[-1] and len(out[-1]) + 1 + len(w) > n:
            out.append(w)
        else:
            out[-1] = (out[-1] + ' ' + w).strip()
    return out


def text(x, y, s, size=12, n=17, anchor='middle', bold=False, color='#111', middle=True):
    ls = wrap(s, n)
    y0 = y - (len(ls) - 1) * size * 0.6 + size * 0.35 if middle else y + size
    return ''.join(f'<text x="{x}" y="{y0 + i * size * 1.2:.1f}" font-size="{size}" text-anchor="{anchor}" '
                   f'fill="{color}"{" font-weight=\"bold\"" if bold else ""}>{escape(l)}</text>' for i, l in enumerate(ls))


def envelope(x, y, w=18, h=12, dark=False):
    f, s = ('#111', '#fff') if dark else ('#fff', '#111')
    return (f'<rect x="{x-w/2}" y="{y-h/2}" width="{w}" height="{h}" fill="{f}" stroke="#111"/>'
            f'<path d="M{x-w/2},{y-h/2} L{x},{y+1} L{x+w/2},{y-h/2}" fill="none" stroke="{s}"/>')


def clock(x, y, r=10):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="#111"/><path d="M{x},{y-r+3} V{y} H{x+r-4}" fill="none" stroke="#111"/>'


def task_icon(t, x, y):
    if t == 'user':
        return f'<circle cx="{x+13}" cy="{y+9}" r="4" fill="none" stroke="#111"/><path d="M{x+6},{y+21} q7,-13 14,0 z" fill="none" stroke="#111"/>'
    if t == 'service':
        return f'<circle cx="{x+13}" cy="{y+13}" r="6" fill="none" stroke="#111" stroke-width="3" stroke-dasharray="2.6 2.1"/><circle cx="{x+13}" cy="{y+13}" r="4" fill="#fff" stroke="#111"/>'
    if t == 'rule':
        return f'<rect x="{x+6}" y="{y+6}" width="16" height="12" fill="#fff" stroke="#111"/><path d="M{x+6},{y+10} h16 M{x+11},{y+10} v8 M{x+6},{y+14} h16" stroke="#111"/>'
    if t == 'send':
        return envelope(x + 15, y + 12, dark=True)
    if t == 'receive':
        return envelope(x + 15, y + 12)
    if t == 'manual':
        return f'<path d="M{x+6},{y+12} l5,-5 h5 M{x+11},{y+10} h11 M{x+13},{y+13} h8 M{x+13},{y+16} h6 M{x+6},{y+12} v6 h9" fill="none" stroke="#111"/>'
    if t == 'sub':
        return f'<path d="M{x+51},{y+56} h14 v14 h-14 z M{x+58},{y+58.5} v9 M{x+53.5},{y+63} h9" fill="none" stroke="#111"/>'
    return ''


def shape(t, x, y, name='', interrupting=True):
    """Vẽ một ký hiệu, (x, y) là góc trên trái."""
    k = kind(t)
    w, h = SIZE[k]
    cx, cy = x + w / 2, y + h / 2
    if k == 'task':
        return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#fff" stroke="#111" stroke-width="1.6"/>'
                + task_icon(t, x, y) + text(cx, cy + (6 if t not in ('task', 'sub') else -4 if t == 'sub' else 0), name, 12, 17))
    if k == 'gw':
        s = f'<path d="M{cx},{y} L{x+w},{cy} L{cx},{y+h} L{x},{cy} z" fill="#fff" stroke="#111" stroke-width="1.6"/>'
        s += {'xor': f'<path d="M{cx-8},{cy-8} l16,16 M{cx+8},{cy-8} l-16,16" stroke="#111" stroke-width="3"/>',
              'and': f'<path d="M{cx-11},{cy} h22 M{cx},{cy-11} v22" stroke="#111" stroke-width="3"/>',
              'or': f'<circle cx="{cx}" cy="{cy}" r="10" fill="none" stroke="#111" stroke-width="3"/>',
              'ebg': f'<circle cx="{cx}" cy="{cy}" r="13" fill="none" stroke="#111"/><circle cx="{cx}" cy="{cy}" r="10.5" fill="none" stroke="#111"/>'
                     f'<path d="M{cx},{cy-6.5} l6.2,4.5 l-2.4,7.2 h-7.6 l-2.4,-7.2 z" fill="none" stroke="#111"/>'}[t]
        return s
    d = '' if interrupting else ' stroke-dasharray="4 3"'
    s = f'<circle cx="{cx}" cy="{cy}" r="18" fill="#fff" stroke="#111" stroke-width="{4 if t == "end" else 1.5}"{d}/>'
    if t.startswith(('catch', 'bound')):
        s += f'<circle cx="{cx}" cy="{cy}" r="14.5" fill="none" stroke="#111"{d}/>'
    if t.endswith('msg'):
        s += envelope(cx, cy)
    if t.endswith('timer'):
        s += clock(cx, cy)
    return s


class Diagram:
    def __init__(self, fid, title, pool, lanes, cols, partner=None):
        self.fid, self.title, self.pool, self.lanes, self.cols, self.partner = fid, title, pool, lanes, cols, partner
        self.nodes, self.flows, self.msgs = {}, [], []
        self.top = Y0 + (100 if partner else 0)
        self.w = 60 + cols * CW
        self.rowy, self.laneb, r = [], [], 0
        for name, rows in lanes:
            self.laneb.append((self.top + r * RH, rows * RH))
            r += rows
        self.rows, self.h = r, r * RH

    def node(self, i, t, name, row, col, on=None):
        w, h = SIZE[kind(t)]
        if on:
            a = self.nodes[on]
            x, y = a['x'] + a['w'] - 30, a['y'] + a['h'] - h / 2
        else:
            x, y = X0 + 60 + col * CW + (CW - w) / 2, self.top + row * RH + (RH - h) / 2
        self.nodes[i] = dict(id=i, t=t, name=name, row=row, col=col, x=x, y=y, w=w, h=h, on=on)

    def flow(self, a, b, label='', out='right', into='left', default=False):
        A, B = self.nodes[a], self.nodes[b]

        def port(n, s):
            return {'right': (n['x'] + n['w'], n['y'] + n['h'] / 2), 'left': (n['x'], n['y'] + n['h'] / 2),
                    'top': (n['x'] + n['w'] / 2, n['y']), 'bottom': (n['x'] + n['w'] / 2, n['y'] + n['h'])}[s]
        p, q = port(A, out), port(B, into)
        H = ('left', 'right')
        if p[0] == q[0] or p[1] == q[1]:
            pts = [p, q]
        elif out in H and into in H:
            m = (p[0] + q[0]) / 2
            pts = [p, (m, p[1]), (m, q[1]), q]
        elif out in H:
            pts = [p, (q[0], p[1]), q]
        elif into in H:
            pts = [p, (p[0], q[1]), q]
        else:
            raise ValueError((a, b))
        self.flows.append(dict(id=f'Flow_{a}_{b}', a=a, b=b, label=label, pts=pts, out=out, default=default))

    def msg(self, n, label, to_partner=True, dx=0, ly=0):
        N = self.nodes[n]
        x = N['x'] + N['w'] / 2 + dx
        p, q = (x, N['y']), (x, self.top - 40)
        self.msgs.append(dict(id=f'Msg_{n}', n=n, label=label, pts=[p, q] if to_partner else [q, p], to=to_partner, ly=ly))

    def check(self):
        """Báo lỗi nếu mũi tên đi xuyên qua một ký hiệu hoặc nút thiếu đầu vào, đầu ra."""
        for f in self.flows + self.msgs:
            ends = {f.get('a'), f.get('b'), f.get('n')}
            ends |= {n['on'] for n in self.nodes.values() if n['id'] in ends}
            for (x1, y1), (x2, y2) in zip(f['pts'], f['pts'][1:]):
                for n in self.nodes.values():
                    if n['id'] in ends or n['on'] in ends:
                        continue
                    if min(x1, x2) < n['x'] + n['w'] and max(x1, x2) > n['x'] and min(y1, y2) < n['y'] + n['h'] and max(y1, y2) > n['y']:
                        raise SystemExit(f'{self.fid}: {f["id"]} đi xuyên {n["id"]}')
        for n in self.nodes.values():
            i = sum(f['b'] == n['id'] for f in self.flows)
            o = sum(f['a'] == n['id'] for f in self.flows)
            if (not i and not n['t'].startswith(('start', 'bound'))) or (not o and n['t'] != 'end'):
                raise SystemExit(f'{self.fid}: {n["id"]} thiếu luồng')

    def label_box(self, n):
        k = kind(n['t'])
        if k == 'task' or not n['name']:
            return None
        ls = wrap(n['name'], 18)
        w, h = 120, 14 * len(ls)
        cx = n['x'] + n['w'] / 2
        busy = any(f['a'] == n['id'] and f['out'] == 'top' for f in self.flows)
        if k == 'gw' and not busy:
            return (cx - w / 2, n['y'] - h - 4, w, h)
        if n['on']:
            return (n['x'] + n['w'] + 3, n['y'] + 12, 60, h)
        return (cx - w / 2, n['y'] + n['h'] + 3, w, h)

    def flabel(self, f):
        (x1, y1), (x2, y2) = f['pts'][:2]
        if y1 == y2:
            return (x1 + 4, y1 - 17, 7 * len(f['label']) + 4, 14)
        return (x1 + (12 if f['default'] else 5), y1 + (4 if y2 > y1 else -20), 7 * len(f['label']) + 4, 14)

    def svg(self):
        W, H = self.w + 2 * X0, self.top + self.h + 30
        s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Arial, Helvetica, sans-serif" role="img">'
             f'<title>{escape(self.title)}</title><defs>'
             '<marker id="a" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="9" markerHeight="9" orient="auto"><path d="M0,1 L10,5 L0,9 z"/></marker>'
             '<marker id="o" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="10" markerHeight="10" orient="auto"><path d="M1,1 L9,5 L1,9 z" fill="#fff" stroke="#111"/></marker>'
             '<marker id="c" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="8" markerHeight="8"><circle cx="5" cy="5" r="3.5" fill="#fff" stroke="#111"/></marker>'
             f'</defs><rect width="{W}" height="{H}" fill="#fff"/>']
        if self.partner:
            s.append(f'<rect x="{X0}" y="{Y0}" width="{self.w}" height="60" fill="#f3f4f6" stroke="#111" stroke-width="1.5"/>' + text(X0 + self.w / 2, Y0 + 30, self.partner, 14, 60, bold=True))
        s.append(f'<rect x="{X0}" y="{self.top}" width="{self.w}" height="{self.h}" fill="#fff" stroke="#111" stroke-width="1.5"/>')
        cy = self.top + self.h / 2
        s.append(f'<g transform="rotate(-90 {X0+15} {cy})">' + text(X0 + 15, cy, self.pool, 13, 60, bold=True) + '</g>')
        for (name, _), (y, h) in zip(self.lanes, self.laneb):
            s.append(f'<rect x="{X0+30}" y="{y}" width="{self.w-30}" height="{h}" fill="none" stroke="#111"/><rect x="{X0+30}" y="{y}" width="30" height="{h}" fill="#eef2ff" stroke="#111"/>')
            s.append(f'<g transform="rotate(-90 {X0+45} {y+h/2})">' + text(X0 + 45, y + h / 2, name, 12, 16) + '</g>')
        for f in self.flows:
            p = ' '.join(f'{x},{y}' for x, y in f['pts'])
            s.append(f'<polyline points="{p}" fill="none" stroke="#111" stroke-width="1.5" marker-end="url(#a)"/>')
            if f['default']:
                (x, y), (x2, _) = f['pts'][:2]
                s.append(f'<path d="M{x+8},{y-6} l6,12" stroke="#111" stroke-width="1.5"/>' if x != x2 else f'<path d="M{x-6},{y+8} l12,6" stroke="#111" stroke-width="1.5"/>')
        for n in self.nodes.values():
            s.append(shape(n['t'], n['x'], n['y'], n['name'], n['t'] != 'bound-timer'))
            b = self.label_box(n)
            if b:
                s.append(text(b[0] + (b[2] / 2 if not n['on'] else 0), b[1], n['name'], 11, 18, 'middle' if not n['on'] else 'start', middle=False))
        for m in self.msgs:
            p = ' '.join(f'{x},{y}' for x, y in m['pts'])
            s.append(f'<polyline points="{p}" fill="none" stroke="#111" stroke-width="1.3" stroke-dasharray="7 5" marker-start="url(#c)" marker-end="url(#o)"/>')
            x = m['pts'][0][0]
            s.append(text(x + 6, self.top - 22, m['label'], 11, 16, 'start'))
        for f in self.flows:
            if f['label']:
                b = self.flabel(f)
                s.append(text(b[0], b[1], f['label'], 11, 30, 'start', color='#1d4ed8', middle=False))
        return '\n'.join(s) + '\n</svg>\n'

    def xml(self):
        q = quoteattr
        B = lambda x, y, w, h: f'<dc:Bounds x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}"/>'
        o = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<bpmn:definitions xmlns:bpmn="http://www.omg.org/spec/BPMN/20100524/MODEL" xmlns:bpmndi="http://www.omg.org/spec/BPMN/20100524/DI" '
             'xmlns:dc="http://www.omg.org/spec/DD/20100524/DC" xmlns:di="http://www.omg.org/spec/DD/20100524/DI" '
             'xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" id="Defs" targetNamespace="http://bpmn.io/schema/bpmn">',
             '<bpmn:collaboration id="Collab">', f'<bpmn:participant id="Pool" name={q(self.pool)} processRef="Process"/>']
        if self.partner:
            o.append(f'<bpmn:participant id="Partner" name={q(self.partner)}/>')
        for m in self.msgs:
            a, b = (m['n'], 'Partner') if m['to'] else ('Partner', m['n'])
            o.append(f'<bpmn:messageFlow id="{m["id"]}" name={q(m["label"])} sourceRef="{a}" targetRef="{b}"/>')
        o += ['</bpmn:collaboration>', f'<bpmn:process id="Process" name={q(self.title)} isExecutable="false">', '<bpmn:laneSet id="Lanes">']
        r = 0
        for i, (name, rows) in enumerate(self.lanes):
            o.append(f'<bpmn:lane id="Lane_{i}" name={q(name)}>' + ''.join(f'<bpmn:flowNodeRef>{n["id"]}</bpmn:flowNodeRef>' for n in self.nodes.values() if r <= n['row'] < r + rows) + '</bpmn:lane>')
            r += rows
        o.append('</bpmn:laneSet>')
        for n in self.nodes.values():
            io = ''.join(f'<bpmn:incoming>{f["id"]}</bpmn:incoming>' for f in self.flows if f['b'] == n['id'])
            io += ''.join(f'<bpmn:outgoing>{f["id"]}</bpmn:outgoing>' for f in self.flows if f['a'] == n['id'])
            at, t = '', n['t']
            if kind(t) == 'event':
                tag, d = EVENTS[t]
                if d == 'message':
                    io += f'<bpmn:messageEventDefinition id="Def_{n["id"]}"/>'
                if d == 'timer':
                    io += f'<bpmn:timerEventDefinition id="Def_{n["id"]}"/>'
                if n['on']:
                    at = f' attachedToRef="{n["on"]}" cancelActivity="false"'
            elif kind(t) == 'gw':
                tag = GWS[t]
                at = ''.join(f' default="{f["id"]}"' for f in self.flows if f['a'] == n['id'] and f['default'])
            else:
                tag = TASKS[t]
            o.append(f'<bpmn:{tag} id="{n["id"]}" name={q(n["name"])}{at}>{io}</bpmn:{tag}>')
        for f in self.flows:
            o.append(f'<bpmn:sequenceFlow id="{f["id"]}"' + (f' name={q(f["label"])}' if f['label'] else '') + f' sourceRef="{f["a"]}" targetRef="{f["b"]}"/>')
        o += ['</bpmn:process>', '<bpmndi:BPMNDiagram id="Diagram"><bpmndi:BPMNPlane id="Plane" bpmnElement="Collab">',
              f'<bpmndi:BPMNShape id="Pool_di" bpmnElement="Pool" isHorizontal="true">{B(X0, self.top, self.w, self.h)}</bpmndi:BPMNShape>']
        if self.partner:
            o.append(f'<bpmndi:BPMNShape id="Partner_di" bpmnElement="Partner" isHorizontal="true">{B(X0, Y0, self.w, 60)}</bpmndi:BPMNShape>')
        for i, (y, h) in enumerate(self.laneb):
            o.append(f'<bpmndi:BPMNShape id="Lane_{i}_di" bpmnElement="Lane_{i}" isHorizontal="true">{B(X0+30, y, self.w-30, h)}</bpmndi:BPMNShape>')
        for n in self.nodes.values():
            b = self.label_box(n)
            mk = ' isMarkerVisible="true"' if n['t'] == 'xor' else ' isExpanded="false"' if n['t'] == 'sub' else ''
            o.append(f'<bpmndi:BPMNShape id="{n["id"]}_di" bpmnElement="{n["id"]}"{mk}>{B(n["x"], n["y"], n["w"], n["h"])}' + (f'<bpmndi:BPMNLabel>{B(*b)}</bpmndi:BPMNLabel>' if b else '') + '</bpmndi:BPMNShape>')
        for f in self.flows + self.msgs:
            pts = ''.join(f'<di:waypoint x="{x:g}" y="{y:g}"/>' for x, y in f['pts'])
            b = self.flabel(f) if 'a' in f and f['label'] else (f['pts'][0][0] + 6, self.top - 24, 80, 14) if 'n' in f else None
            o.append(f'<bpmndi:BPMNEdge id="{f["id"]}_di" bpmnElement="{f["id"]}">{pts}' + (f'<bpmndi:BPMNLabel>{B(*b)}</bpmndi:BPMNLabel>' if b else '') + '</bpmndi:BPMNEdge>')
        o.append('</bpmndi:BPMNPlane></bpmndi:BPMNDiagram></bpmn:definitions>')
        return '\n'.join(o) + '\n'

    def save(self):
        self.check()
        for ext, body in (('svg', self.svg()), ('bpmn', self.xml())):
            with open(os.path.join(OUT, f'{self.fid}.{ext}'), 'w', encoding='utf-8') as fh:
                fh.write(body)
        print(self.fid, len(self.nodes), 'nút', len(self.flows), 'luồng')


def as_is():
    d = Diagram('01-duyet-mua-hang-as-is', 'Duyệt mua hàng: hiện trạng', 'Công ty (hiện trạng)',
                [('Người yêu cầu', 1), ('Trưởng phòng', 1), ('Kế toán', 1), ('Mua hàng', 1), ('Giám đốc', 1)], 11)
    n, f = d.node, d.flow
    n('S', 'start', 'Có nhu cầu mua', 0, 0); n('T1', 'user', 'Lập yêu cầu mua', 0, 1)
    n('T2', 'user', 'Duyệt yêu cầu', 1, 2); n('G1', 'xor', 'Đồng ý?', 1, 3); n('E1', 'end', 'Yêu cầu bị từ chối', 1, 4)
    n('T3', 'manual', 'Kiểm tra ngân sách', 2, 4); n('G2', 'xor', 'Đủ ngân sách?', 2, 5); n('E2', 'end', 'Thiếu ngân sách', 2, 6)
    n('T4', 'manual', 'Xin ba báo giá', 3, 6); n('T5', 'user', 'Duyệt mua', 4, 7); n('G3', 'xor', 'Đồng ý?', 4, 8); n('E3', 'end', 'Giám đốc từ chối', 4, 9)
    n('T6', 'user', 'Tạo và gửi đơn mua', 3, 9); n('E4', 'end', 'Đã gửi đơn mua', 3, 10)
    f('S', 'T1'); f('T1', 'T2', out='bottom'); f('T2', 'G1'); f('G1', 'E1', 'Không'); f('G1', 'T3', 'Có', 'bottom')
    f('T3', 'G2'); f('G2', 'E2', 'Không'); f('G2', 'T4', 'Có', 'bottom'); f('T4', 'T5', out='bottom'); f('T5', 'G3')
    f('G3', 'E3', 'Không'); f('G3', 'T6', 'Có', 'top'); f('T6', 'E4')
    d.save()


def to_be():
    d = Diagram('02-duyet-mua-hang-to-be', 'Duyệt mua hàng: phân luồng và tự động hóa', 'Công ty (đề xuất)',
                [('Người yêu cầu', 1), ('Hệ thống ERP', 1), ('Trưởng phòng', 2), ('Mua hàng', 1), ('Giám đốc', 1)], 13)
    n, f = d.node, d.flow
    n('S', 'start', 'Có nhu cầu mua', 0, 0); n('T1', 'user', 'Chọn hàng, lập yêu cầu', 0, 1)
    n('T2', 'service', 'Kiểm tra ngân sách', 1, 2); n('G1', 'xor', 'Đủ ngân sách?', 1, 3); n('E1', 'end', 'Thiếu ngân sách', 1, 4)
    n('T3', 'user', 'Duyệt yêu cầu', 2, 4); n('B1', 'bound-timer', 'Quá 8 giờ', 2, 4, on='T3')
    n('T3b', 'service', 'Gửi nhắc việc', 3, 5); n('E5', 'end', 'Đã nhắc', 3, 6)
    n('G2', 'xor', 'Đồng ý?', 2, 5); n('E2', 'end', 'Yêu cầu bị từ chối', 2, 6)
    n('T4', 'rule', 'Xác định luồng duyệt', 1, 6); n('G3', 'xor', 'Luồng nào?', 1, 7)
    n('T5', 'user', 'Xin ba báo giá', 4, 8); n('T6', 'user', 'Duyệt mua', 5, 9); n('G4', 'xor', 'Đồng ý?', 5, 10); n('E3', 'end', 'Giám đốc từ chối', 5, 11)
    n('G5', 'xor', '', 1, 10); n('T7', 'service', 'Tạo và gửi đơn mua', 1, 11); n('E4', 'end', 'Đã gửi đơn mua', 1, 12)
    f('S', 'T1'); f('T1', 'T2', out='bottom'); f('T2', 'G1'); f('G1', 'E1', 'Không'); f('G1', 'T3', 'Có', 'bottom')
    f('T3', 'G2'); f('B1', 'T3b', out='bottom'); f('T3b', 'E5'); f('G2', 'E2', 'Không'); f('G2', 'T4', 'Có', 'top')
    f('T4', 'G3'); f('G3', 'G5', 'Nhanh'); f('G3', 'T5', 'Thường', 'bottom', default=True); f('T5', 'T6', out='bottom'); f('T6', 'G4')
    f('G4', 'E3', 'Không'); f('G4', 'G5', 'Có', 'top', 'bottom'); f('G5', 'T7'); f('T7', 'E4')
    d.save()


def p2p():
    d = Diagram('03-mua-hang-den-thanh-toan', 'Mua hàng đến thanh toán (P2P)', 'Doanh nghiệp',
                [('Mua hàng', 1), ('Kho', 1), ('Kế toán', 1)], 15, partner='Nhà cung cấp')
    n, f = d.node, d.flow
    n('S', 'start', 'Yêu cầu mua đã duyệt', 0, 0); n('T1', 'send', 'Gửi đơn mua', 0, 1); n('G1', 'and', '', 1, 2)
    n('C1', 'catch-msg', 'Hàng đến', 1, 3); n('T2', 'user', 'Kiểm và nhập kho', 1, 4)
    n('C2', 'catch-msg', 'Hóa đơn đến', 2, 5); n('T3', 'user', 'Ghi nhận hóa đơn', 2, 6); n('G2', 'and', '', 2, 7)
    n('T4', 'rule', 'Đối chiếu ba bên', 2, 8); n('G3', 'xor', 'Khớp?', 2, 9); n('T5', 'user', 'Xử lý chênh lệch', 0, 10)
    n('G4', 'xor', 'Chấp nhận được?', 0, 11); n('E1', 'end', 'Trả hàng, hủy hóa đơn', 0, 12); n('G5', 'xor', '', 2, 11)
    n('C3', 'catch-timer', 'Đến hạn trả', 2, 12); n('T6', 'send', 'Thanh toán', 2, 13); n('E2', 'end', 'Đã thanh toán', 2, 14)
    f('S', 'T1'); f('T1', 'G1', into='top'); f('G1', 'C1'); f('G1', 'C2', out='bottom'); f('C1', 'T2'); f('T2', 'G2', into='top')
    f('C2', 'T3'); f('T3', 'G2'); f('G2', 'T4'); f('T4', 'G3'); f('G3', 'G5', 'Có'); f('G3', 'T5', 'Không', 'top'); f('T5', 'G4')
    f('G4', 'E1', 'Không'); f('G4', 'G5', 'Có', 'bottom', 'top'); f('G5', 'C3'); f('C3', 'T6'); f('T6', 'E2')
    d.msg('T1', 'Đơn mua'); d.msg('C1', 'Hàng', False); d.msg('C2', 'Hóa đơn', False); d.msg('T5', 'Đề nghị điều chỉnh'); d.msg('T6', 'Tiền')
    d.save()


def o2c():
    d = Diagram('04-ban-hang-den-thu-tien', 'Bán hàng đến thu tiền (O2C)', 'Doanh nghiệp',
                [('Bán hàng', 3), ('Kho', 1), ('Kế toán', 1)], 12, partner='Khách hàng')
    n, f = d.node, d.flow
    n('S', 'start-msg', 'Nhận đơn hàng', 0, 0); n('T1', 'service', 'Kiểm tra tín dụng và tồn', 0, 1); n('G1', 'xor', 'Đáp ứng được?', 0, 2)
    n('T2', 'send', 'Đề xuất ngày giao, đặt cọc', 1, 3); n('G2', 'ebg', '', 1, 4); n('C1', 'catch-msg', 'Khách đồng ý', 1, 5)
    n('C2', 'catch-timer', 'Sau 3 ngày', 2, 5); n('E1', 'end', 'Hủy đơn', 2, 6); n('G3', 'xor', '', 0, 6)
    n('T3', 'user', 'Soạn và giao hàng', 3, 7); n('T4', 'send', 'Lập, gửi hóa đơn', 4, 8); n('C3', 'catch-msg', 'Nhận tiền', 4, 9)
    n('T5', 'user', 'Ghi giảm công nợ', 4, 10); n('E2', 'end', 'Đã thu tiền', 4, 11)
    f('S', 'T1'); f('T1', 'G1'); f('G1', 'G3', 'Có'); f('G1', 'T2', 'Không', 'bottom'); f('T2', 'G2'); f('G2', 'C1'); f('G2', 'C2', out='bottom')
    f('C1', 'G3', into='bottom'); f('C2', 'E1'); f('G3', 'T3', into='top'); f('T3', 'T4', into='top'); f('T4', 'C3'); f('C3', 'T5'); f('T5', 'E2')
    d.msg('S', 'Đơn hàng', False); d.msg('T2', 'Đề xuất'); d.msg('C1', 'Đồng ý', False); d.msg('T3', 'Hàng', dx=36); d.msg('T4', 'Hóa đơn', dx=36); d.msg('C3', 'Tiền', False)
    d.save()


def notation():
    G = [('Sự kiện', [('start', 'Bắt đầu', 'Viền mảnh, một vòng'), ('start-msg', 'Bắt đầu khi có thông điệp', 'Ví dụ: nhận đơn hàng'),
                      ('catch-msg', 'Chờ thông điệp', 'Viền đôi, ở giữa luồng'), ('catch-timer', 'Chờ thời gian', 'Ví dụ: đến hạn trả'),
                      ('bound-timer', 'Hẹn giờ gắn trên cạnh', 'Nét đứt: việc chính vẫn tiếp tục'), ('end', 'Kết thúc', 'Viền đậm')]),
         ('Hoạt động', [('user', 'Việc trên phần mềm', 'User task'), ('manual', 'Việc làm tay', 'Manual task'), ('service', 'Hệ thống tự chạy', 'Service task'),
                        ('rule', 'Áp quy tắc', 'Business rule task'), ('send', 'Gửi thông điệp', 'Send task'), ('sub', 'Quy trình con', 'Sub-process, thu gọn')]),
         ('Cổng rẽ nhánh', [('xor', 'XOR: loại trừ', 'Đúng một nhánh'), ('and', 'AND: song song', 'Mọi nhánh; khi gộp thì chờ đủ'),
                            ('or', 'OR: bao hàm', 'Một hoặc nhiều nhánh'), ('ebg', 'Theo sự kiện', 'Sự kiện nào đến trước thì đi')])]
    s, y = [], 20
    for title, items in G:
        s.append(text(30, y, title, 17, 60, 'start', True, '#1e3a8a', False)); y += 36
        for i, (t, a, b) in enumerate(items):
            x, yy = 30 + (i % 3) * 330, y + (i // 3) * 92
            w, h = SIZE[kind(t)]
            s.append(shape(t, x + (116 - w) / 2, yy + (74 - h) / 2, 'Tên việc' if kind(t) == 'task' else '', t != 'bound-timer'))
            s.append(text(x + 128, yy + 27, a, 13, 26, 'start', True) + text(x + 128, yy + 52, b, 12, 33, 'start', color='#444'))
        y += -(-len(items) // 3) * 92 + 14
    s.append(text(30, y, 'Đường nối, dữ liệu, phạm vi', 17, 60, 'start', True, '#1e3a8a', False)); y += 36
    rows = [('<path d="M{x},{y} h100" stroke="#111" stroke-width="1.5" marker-end="url(#a)"/>', 'Luồng tuần tự', 'Trong cùng một pool'),
            ('<path d="M{x},{y} h100" stroke="#111" stroke-width="1.3" stroke-dasharray="7 5" marker-start="url(#c)" marker-end="url(#o)"/>', 'Luồng thông điệp', 'Giữa hai pool'),
            ('<path d="M{x},{y} h100" stroke="#111" stroke-width="1.5" stroke-dasharray="2 4"/>', 'Liên kết', 'Nối dữ liệu, chú thích'),
            ('<path d="M{x},{y} h100" stroke="#111" stroke-width="1.5" marker-end="url(#a)"/><path d="M{x5},{y5} l6,12" stroke="#111" stroke-width="1.5"/>', 'Luồng mặc định', 'Đi khi điều kiện khác đều sai'),
            ('<path d="M{x1},{y1} h26 l10,10 v36 h-36 z m26,0 v10 h10" fill="#fff" stroke="#111" stroke-width="1.5"/>', 'Đối tượng dữ liệu', 'Ví dụ: phiếu yêu cầu'),
            ('<path d="M{x1},{y1} v38 a20,7 0 0 0 40,0 v-38 a20,7 0 0 0 -40,0 a20,7 0 0 0 40,0" fill="#fff" stroke="#111" stroke-width="1.5"/>', 'Kho dữ liệu', 'Ví dụ: cơ sở dữ liệu ERP'),
            ('<rect x="{x}" y="{y2}" width="112" height="50" fill="#fff" stroke="#111"/><path d="M{x3},{y2} v50" stroke="#111"/>', 'Pool', 'Một tổ chức độc lập'),
            ('<rect x="{x}" y="{y2}" width="112" height="50" fill="#fff" stroke="#111"/><path d="M{x3},{y2} v50 M{x3},{y} h94" stroke="#111"/>', 'Lane', 'Vai trò trong pool'),
            ('<path d="M{x4},{y2} h-12 v50 h12" fill="none" stroke="#111" stroke-width="1.5"/>', 'Chú thích', 'Không ảnh hưởng luồng')]
    for i, (p, a, b) in enumerate(rows):
        x, yy = 30 + (i % 3) * 330, y + (i // 3) * 76
        s.append(p.format(x=x, y=yy + 32, x1=x + 36, y1=yy + 10, y2=yy + 7, x3=x + 18, x4=x + 50, x5=x + 10, y5=yy + 26))
        s.append(text(x + 128, yy + 22, a, 13, 26, 'start', True) + text(x + 128, yy + 42, b, 12, 33, 'start', color='#444'))
    H = y + 3 * 76 + 10
    head = Diagram('x', 'Bảng ký hiệu BPMN', '', [('', 1)], 1).svg().split('</defs>')[0].split('<defs>')[1]
    with open(os.path.join(OUT, '00-ky-hieu-bpmn.svg'), 'w', encoding='utf-8') as fh:
        fh.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1030 {H}" width="1030" height="{H}" font-family="Arial, Helvetica, sans-serif" role="img"><title>Bảng ký hiệu BPMN</title><defs>{head}</defs><rect width="1030" height="{H}" fill="#fff"/>' + '\n'.join(s) + '</svg>\n')


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    as_is(); to_be(); p2p(); o2c(); notation()
