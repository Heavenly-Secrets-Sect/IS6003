"""Sinh sơ đồ BPMN có HAI pool đều thấy quy trình bên trong. Dùng lại ký hiệu của bpmn_gen.py.

Chạy: python3 tools/bpmn_two_pools.py   (ghi đè sơ đồ trong report/sec-1/)
"""
import os
from xml.sax.saxutils import escape, quoteattr as q

import bpmn_gen as g

g.EVENTS['start-timer'] = ('startEvent', 'timer')
g.OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'report', 'sec-1')
GAP = 80


class TwoPools(g.Diagram):
    """pools = [(tên pool, [(tên lane, số hàng), ...]), ...]; hàng được đánh số liên tục từ trên xuống."""

    def __init__(self, fid, title, pools, cols):
        size = [(name, sum(k for _, k in lanes)) for name, lanes in pools]
        super().__init__(fid, title, '', size, cols)
        self.split = size[0][1]
        (y0, h0), (y1, h1) = self.laneb
        self.laneb = [(y0, h0), (y1 + GAP, h1)]
        self.h += GAP
        self.sub, row = [], 0               # (pool, tên lane, hàng đầu, số hàng, y, cao)
        for i, (_, lanes) in enumerate(pools):
            for name, k in lanes:
                self.sub.append((i, name, row, k, self.top + row * g.RH + i * GAP, k * g.RH))
                row += k
        self.note = ''                      # chú thích phiên bản ở góc trên trái
        self.side = {}                      # nhãn đặt lệch sang bên khi trên/dưới có mũi tên

    def node(self, i, t, name, row, col, on=None):
        super().node(i, t, name, row, col, on)
        if row >= self.split:
            self.nodes[i]['y'] += GAP

    def label_box(self, n):
        if n['id'] in self.side:
            dx, dy = self.side[n['id']]
            return (n['x'] + dx, n['y'] + dy, 80 if n['id'] == 'C1' else 70, 28)
        return super().label_box(n)

    def msg(self, a, b, label):
        A, B = self.nodes[a], self.nodes[b]
        x, down = A['x'] + A['w'] / 2, A['y'] < B['y']
        assert abs(x - B['x'] - B['w'] / 2) < 1, 'hai đầu thông điệp phải cùng cột'
        self.msgs.append(dict(id=f'Msg_{a}_{b}', a=a, b=b, label=label,
                              pts=[(x, A['y'] + (A['h'] if down else 0)), (x, B['y'] + (0 if down else B['h']))]))

    def back(self, a, b, label, row):
        """Mũi tên quay lui: xuống giữa hàng `row`, sang trái, rồi lên đáy nút b."""
        A, B = self.nodes[a], self.nodes[b]
        xa, xb, y = A['x'] + A['w'] / 2, B['x'] + B['w'] / 2, self.top + (row + 0.5) * g.RH
        self.flows.append(dict(id=f'Flow_{a}_{b}', a=a, b=b, label=label, out='bottom', default=False,
                               pts=[(xa, A['y'] + A['h']), (xa, y), (xb, y), (xb, B['y'] + B['h'])]))

    def mbox(self, m):
        return (m['pts'][0][0] + 7, self.laneb[1][0] - GAP / 2 - 14, 90, 28)

    def svg(self):
        base = g.Diagram.svg
        msgs, lanes, self.msgs, self.lanes = self.msgs, self.lanes, [], []
        s = base(self).replace(                 # bỏ khung pool đơn, thay bằng hai pool
            f'<rect x="{g.X0}" y="{self.top}" width="{self.w}" height="{self.h}" fill="#fff" stroke="#111" stroke-width="1.5"/>',
            ''.join(f'<rect x="{g.X0}" y="{y}" width="{self.w}" height="{h}" fill="#fff" stroke="#111" stroke-width="1.5"/>'
                    f'<rect x="{g.X0}" y="{y}" width="32" height="{h}" fill="#eef2ff" stroke="#111" stroke-width="1.5"/>'
                    f'<g transform="rotate(-90 {g.X0+16} {y+h/2})">{g.text(g.X0+16, y+h/2, name, 13, 60, bold=True)}</g>'
                    for (name, _), (y, h) in zip(lanes, self.laneb))
            + ''.join(f'<rect x="{g.X0+32}" y="{y}" width="{self.w-32}" height="{h}" fill="none" stroke="#111"/>'
                      f'<rect x="{g.X0+32}" y="{y}" width="28" height="{h}" fill="#f8fafc" stroke="#111"/>'
                      f'<g transform="rotate(-90 {g.X0+46} {y+h/2})">{g.text(g.X0+46, y+h/2, name, 12, 16)}</g>'
                      for _, name, _, _, y, h in self.sub))
        self.msgs, self.lanes = msgs, lanes
        extra = []
        for m in msgs:
            (x, y1), (_, y2) = m['pts']
            b = self.mbox(m)
            extra.append(f'<polyline points="{x},{y1} {x},{y2}" fill="none" stroke="#b45309" stroke-width="1.5" stroke-dasharray="7 5" marker-start="url(#c)" marker-end="url(#o)"/>'
                         + g.text(b[0], b[1] + 14, m['label'], 11, 16, 'start', color='#b45309'))
        if self.note:
            extra.append(f'<path d="M{g.X0+8},3 h-8 v22 h8" fill="none" stroke="#111" stroke-width="1.5"/>'
                         + g.text(g.X0 + 10, 14, self.note, 13, 60, 'start', bold=True))
        return s.replace('</svg>', '\n'.join(extra) + '\n</svg>')

    def xml(self):
        B = lambda x, y, w, h: f'<dc:Bounds x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}"/>'
        o = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<bpmn:definitions xmlns:bpmn="http://www.omg.org/spec/BPMN/20100524/MODEL" xmlns:bpmndi="http://www.omg.org/spec/BPMN/20100524/DI" '
             'xmlns:dc="http://www.omg.org/spec/DD/20100524/DC" xmlns:di="http://www.omg.org/spec/DD/20100524/DI" '
             'xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" id="Defs" targetNamespace="http://bpmn.io/schema/bpmn">',
             '<bpmn:collaboration id="Collab">']
        o += [f'<bpmn:participant id="Pool_{i}" name={q(name)} processRef="Process_{i}"/>' for i, (name, _) in enumerate(self.lanes)]
        o += [f'<bpmn:messageFlow id="{m["id"]}" name={q(m["label"])} sourceRef="{m["a"]}" targetRef="{m["b"]}"/>' for m in self.msgs]
        if self.note:
            o.append(f'<bpmn:textAnnotation id="Note"><bpmn:text>{escape(self.note)}</bpmn:text></bpmn:textAnnotation>')
        o.append('</bpmn:collaboration>')
        for i, (name, _) in enumerate(self.lanes):
            mine = [n for n in self.nodes.values() if (n['row'] >= self.split) == bool(i)]
            ids = {n['id'] for n in mine}
            o.append(f'<bpmn:process id="Process_{i}" name={q(self.title + " - " + name)} isExecutable="false">')
            o.append(f'<bpmn:laneSet id="Lanes_{i}">')
            for j, (pool, lane, r0, k, _, _) in enumerate(self.sub):
                if pool == i:
                    o.append(f'<bpmn:lane id="Lane_{j}" name={q(lane)}>' + ''.join(
                        f'<bpmn:flowNodeRef>{n["id"]}</bpmn:flowNodeRef>' for n in mine if r0 <= n['row'] < r0 + k) + '</bpmn:lane>')
            o.append('</bpmn:laneSet>')
            for n in mine:
                t = n['t']
                io = ''.join(f'<bpmn:incoming>{f["id"]}</bpmn:incoming>' for f in self.flows if f['b'] == n['id'])
                io += ''.join(f'<bpmn:outgoing>{f["id"]}</bpmn:outgoing>' for f in self.flows if f['a'] == n['id'])
                if g.kind(t) == 'event':
                    tag, d = g.EVENTS[t]
                    io += f'<bpmn:{d}EventDefinition id="Def_{n["id"]}"/>' if d else ''
                else:
                    tag = g.GWS.get(t) or g.TASKS[t]
                o.append(f'<bpmn:{tag} id="{n["id"]}" name={q(n["name"])}>{io}</bpmn:{tag}>')
            for f in self.flows:
                assert (f['a'] in ids) == (f['b'] in ids), 'luồng tuần tự không được vượt pool'
                if f['a'] in ids:
                    o.append(f'<bpmn:sequenceFlow id="{f["id"]}"' + (f' name={q(f["label"])}' if f['label'] else '') + f' sourceRef="{f["a"]}" targetRef="{f["b"]}"/>')
            o.append('</bpmn:process>')
        o.append('<bpmndi:BPMNDiagram id="Diagram"><bpmndi:BPMNPlane id="Plane" bpmnElement="Collab">')
        o += [f'<bpmndi:BPMNShape id="Pool_{i}_di" bpmnElement="Pool_{i}" isHorizontal="true">{B(g.X0, y, self.w, h)}</bpmndi:BPMNShape>' for i, (y, h) in enumerate(self.laneb)]
        o += [f'<bpmndi:BPMNShape id="Lane_{j}_di" bpmnElement="Lane_{j}" isHorizontal="true">{B(g.X0 + 30, y, self.w - 30, h)}</bpmndi:BPMNShape>'
              for j, (_, _, _, _, y, h) in enumerate(self.sub)]
        for n in self.nodes.values():
            b = self.label_box(n)
            mk = ' isMarkerVisible="true"' if n['t'] == 'xor' else ''
            o.append(f'<bpmndi:BPMNShape id="{n["id"]}_di" bpmnElement="{n["id"]}"{mk}>{B(n["x"], n["y"], n["w"], n["h"])}' + (f'<bpmndi:BPMNLabel>{B(*b)}</bpmndi:BPMNLabel>' if b else '') + '</bpmndi:BPMNShape>')
        for f in self.flows + self.msgs:
            b = self.mbox(f) if f in self.msgs else self.flabel(f) if f['label'] else None
            o.append(f'<bpmndi:BPMNEdge id="{f["id"]}_di" bpmnElement="{f["id"]}">' + ''.join(f'<di:waypoint x="{x:g}" y="{y:g}"/>' for x, y in f['pts'])
                     + (f'<bpmndi:BPMNLabel>{B(*b)}</bpmndi:BPMNLabel>' if b else '') + '</bpmndi:BPMNEdge>')
        if self.note:
            o.append(f'<bpmndi:BPMNShape id="Note_di" bpmnElement="Note">{B(g.X0, 0, 180, 26)}</bpmndi:BPMNShape>')
        o.append('</bpmndi:BPMNPlane></bpmndi:BPMNDiagram></bpmn:definitions>')
        return '\n'.join(o) + '\n'


def daily_report():
    d = TwoPools('daily-operational-health-report-v2-swimlane', 'Daily Operational Health Report',
                 [('Release Train', [('RT Leader', 1), ('EM', 2)]),
                  ('Scrum Team', [('Team Lead', 1), ('Team Member', 5)])], 17)
    n, f = d.node, d.flow
    # Pool 1: Release Train. Hàng 0: RT Leader; hàng 1-2: EM
    n('S1', 'start-timer', 'Daily schedule', 1, 0); n('S2', 'start', 'Ad hoc request by EM', 2, 0)
    n('M1', 'xor', 'Merge', 1, 1); n('T1', 'task', 'Request workload report', 1, 2)
    n('M2', 'xor', 'Merge', 1, 9); n('C1', 'catch-msg', 'Report received', 1, 10); n('T2', 'task', 'Review report', 1, 11)
    n('T3', 'task', 'Send decision: approve or reject', 1, 12); n('G1', 'xor', 'Approved?', 1, 13)
    n('T8', 'task', 'Report to RT Leader', 1, 14); n('T9', 'task', 'Review EM report', 0, 15); n('E1', 'end', 'Reporting completed', 0, 16)
    f('S1', 'M1'); f('S2', 'M1', into='bottom'); f('M1', 'T1'); f('T1', 'M2'); f('M2', 'C1'); f('C1', 'T2'); f('T2', 'T3')
    f('T3', 'G1'); f('G1', 'T8', 'Yes'); d.back('G1', 'M2', 'No', 2); f('T8', 'T9', out='top'); f('T9', 'E1')
    # Pool 2: Scrum Team. Hàng 3: Team Lead; hàng 4-8: Team Member, luồng chính ở hàng 6
    n('S3', 'start-msg', 'Request received', 6, 2); n('A1', 'and', 'Split', 6, 3)
    for i, ten in enumerate(['Check SLA, SLO, SLI', 'Check PITR, RTO, RPO', 'Check latest changes',
                             'Check latest deployment', 'Check incident workflow, on-call, escalation policy']):
        n(f'K{i+1}', 'task', ten, 4 + i, 4)
    n('A2', 'and', 'Join', 6, 5); n('T5', 'task', 'Compile report', 6, 6); n('M3', 'xor', 'Merge', 6, 7)
    n('T4', 'task', 'Review report', 3, 8); n('G3', 'xor', 'Approved?', 3, 9)
    n('T6', 'task', 'Send report to EM', 6, 10); n('C2', 'catch-msg', 'Decision received', 6, 12)
    n('G2', 'xor', 'Approved by EM?', 6, 13); n('E2', 'end', 'Report completed', 6, 14)
    n('M4', 'xor', 'Merge', 7, 9); n('T7', 'task', 'Revise report', 7, 8)
    f('S3', 'A1')
    for i in range(5):
        o = 'top' if i < 2 else 'right' if i == 2 else 'bottom'
        f('A1', f'K{i+1}', out=o); f(f'K{i+1}', 'A2', into='left' if i == 2 else o)
    f('A2', 'T5'); f('T5', 'M3'); f('M3', 'T4', out='top'); f('T4', 'G3'); f('G3', 'T6', 'Yes'); f('G3', 'M4', 'No', 'bottom', 'top')
    f('T6', 'C2'); f('C2', 'G2'); f('G2', 'E2', 'Yes'); f('G2', 'M4', 'No', 'bottom', 'right')
    f('M4', 'T7', out='left', into='right'); f('T7', 'M3', out='left', into='bottom')
    d.note = 'Version 2: Swimlane'
    d.side = {'A1': (-42, -10), 'A2': (24, -10), 'C1': (-17, -30), 'M3': (-42, -10), 'M4': (-10, 53)}
    d.msg('T1', 'S3', 'Request'); d.msg('T6', 'C1', 'Report'); d.msg('T3', 'C2', 'Decision (reason if rejected)')
    d.save()


if __name__ == '__main__':
    os.makedirs(g.OUT, exist_ok=True)
    daily_report()
