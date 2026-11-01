"""Generates SVG snippets for SPM Unit 3 (network node figures, PERT curve, Gantt)."""
import math

def node(x, y, name, dur, es, ef, ls, lf, crit=False, w=92, h=62):
    fill = "#fee2e2" if crit else "#eef4ff"
    stroke = "#dc2626" if crit else "#2563eb"
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="{fill}" stroke="{stroke}" stroke-width="1.4"/>'
    s += f'<line x1="{x}" y1="{y+20}" x2="{x+w}" y2="{y+20}" stroke="{stroke}"/><line x1="{x}" y1="{y+h-20}" x2="{x+w}" y2="{y+h-20}" stroke="{stroke}"/>'
    s += f'<line x1="{x+w/2}" y1="{y}" x2="{x+w/2}" y2="{y+20}" stroke="{stroke}"/><line x1="{x+w/2}" y1="{y+h-20}" x2="{x+w/2}" y2="{y+h}" stroke="{stroke}"/>'
    s += f'<text x="{x+w/4}" y="{y+14}">{es}</text><text x="{x+3*w/4}" y="{y+14}">{ef}</text>'
    s += f'<text x="{x+w/2}" y="{y+35}" font-weight="600">{name} ({dur})</text>'
    s += f'<text x="{x+w/4}" y="{y+h-6}">{ls}</text><text x="{x+3*w/4}" y="{y+h-6}">{lf}</text>'
    return s

def fpb():
    # activities: name -> (dur, ES, EF, LS, LF, crit, x, y)
    N = {
        'A': (3, 0, 3, 0, 3, True, 10, 84),
        'B': (4, 3, 7, 3, 7, True, 140, 20),
        'C': (2, 3, 5, 6, 8, False, 140, 150),
        'D': (5, 7, 12, 7, 12, True, 270, 20),
        'E': (4, 5, 9, 8, 12, False, 270, 150),
        'F': (3, 12, 15, 12, 15, True, 400, 84),
        'G': (2, 15, 17, 15, 17, True, 530, 84),
    }
    out = ['<svg viewBox="0 0 680 240" width="650"><g font-size="10.5" text-anchor="middle">']
    for k, (d, es, ef, ls, lf, c, x, y) in N.items():
        out.append(node(x, y, k, d, es, ef, ls, lf, c))
    out.append('</g>')
    edges = [('A', 'B', True), ('A', 'C', False), ('B', 'D', True), ('C', 'E', False), ('D', 'F', True), ('E', 'F', False), ('F', 'G', True)]
    for a, b, c in edges:
        xa, ya = N[a][6] + 92, N[a][7] + 31
        xb, yb = N[b][6], N[b][7] + 31
        col = '#dc2626' if c else '#475569'
        mk = 'arr' if c else 'ar'
        out.append(f'<line x1="{xa}" y1="{ya}" x2="{xb-2}" y2="{yb}" stroke="{col}" stroke-width="1.5" marker-end="url(#{mk})"/>')
    out.append('<g font-size="9.5" fill="#5b6474"><text x="40" y="22">ES = early start</text><text x="40" y="34">EF = early finish</text>'
               '<text x="560" y="30" text-anchor="start">LS = late start</text><text x="560" y="42" text-anchor="start">LF = late finish</text>'
               '<text x="560" y="54" text-anchor="start">red = critical path</text></g>')
    out.append('</svg>')
    return '\n'.join(out)

def pert_curve():
    mu, sd = 20.0, 2.3333
    W, H, x0, y0 = 680, 190, 40, 150
    def X(t): return x0 + (t - 12) / (28 - 12) * 600
    def Y(t):
        z = (t - mu) / sd
        return y0 - 120 * math.exp(-z * z / 2)
    pts = [(X(12 + i * 0.25), Y(12 + i * 0.25)) for i in range(0, 65)]
    curve = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)
    t = 22
    area_pts = [(X(12 + i * 0.25), Y(12 + i * 0.25)) for i in range(0, int((t - 12) / 0.25) + 1)]
    area = 'M' + f'{area_pts[0][0]:.1f},{y0} L' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in area_pts) + f' L{X(t):.1f},{y0} Z'
    s = f'<svg viewBox="0 0 {W} {H}" width="620">'
    s += f'<path d="{area}" fill="#bfdbfe" opacity="0.7"/><path d="{curve}" fill="none" stroke="#2563eb" stroke-width="2"/>'
    s += f'<line x1="{x0}" y1="{y0}" x2="{x0+600}" y2="{y0}" stroke="#475569"/>'
    s += f'<line x1="{X(20):.1f}" y1="{y0}" x2="{X(20):.1f}" y2="{y0-122}" stroke="#16a34a" stroke-dasharray="5 4"/>'
    s += f'<line x1="{X(22):.1f}" y1="{y0}" x2="{X(22):.1f}" y2="{y0-80}" stroke="#dc2626" stroke-width="1.6"/>'
    s += '<g font-size="10.5" text-anchor="middle">'
    for tt in (14, 16, 18, 20, 22, 24, 26):
        s += f'<line x1="{X(tt):.1f}" y1="{y0}" x2="{X(tt):.1f}" y2="{y0+4}" stroke="#475569"/><text x="{X(tt):.1f}" y="{y0+16}">{tt}</text>'
    s += f'<text x="{X(20):.1f}" y="22" fill="#15803d">mean T<tspan font-size="8" dy="3">E</tspan><tspan dy="-3"> = 20 weeks</tspan></text>'
    s += f'<text x="{X(22)+62:.1f}" y="{y0-82}" fill="#b91c1c" text-anchor="start">target 22 weeks</text>'
    s += f'<text x="{X(17.6):.1f}" y="{y0-14}" fill="#1e40af">P(finish ≤ 22) ≈ 0.80</text>'
    s += f'<text x="{x0+300}" y="{y0+34}" fill="#5b6474">project duration (weeks)</text>'
    s += '</g></svg>'
    return s

def gantt():
    rows = [('Requirements', 0, 3, '#2563eb'), ('Design', 2, 6, '#7c3aed'), ('Coding', 5, 11, '#d97706'), ('Testing', 9, 13, '#dc2626'), ('Deployment', 12, 14, '#16a34a')]
    x0, y0, wk, rh = 120, 30, 38, 28
    s = '<svg viewBox="0 0 680 232" width="650"><g font-size="10.5">'
    for i in range(0, 15):
        x = x0 + i * wk
        s += f'<line x1="{x}" y1="{y0-6}" x2="{x}" y2="{y0+rh*len(rows)+4}" stroke="#e2e8f0"/>'
        if i % 2 == 0 and i < 15:
            s += f'<text x="{x}" y="{y0-12}" text-anchor="middle" fill="#5b6474">W{i}</text>'
    for i, (n, a, b, c) in enumerate(rows):
        y = y0 + i * rh
        s += f'<text x="{x0-8}" y="{y+17}" text-anchor="end">{n}</text>'
        s += f'<rect x="{x0+a*wk}" y="{y+5}" width="{(b-a)*wk}" height="18" rx="3" fill="{c}" opacity="0.85"/>'
    s += f'<text x="{x0}" y="{y0+rh*len(rows)+54}" fill="#5b6474">bars show start and finish; overlaps show tasks running in parallel (Design starts before Requirements ends)</text>'
    s += '<polygon points="' + f'{x0+13*wk},{y0+rh*5+10} {x0+13*wk+7},{y0+rh*5+17} {x0+13*wk},{y0+rh*5+24} {x0+13*wk-7},{y0+rh*5+17}' + '" fill="#0f172a"/>'
    s += f'<text x="{x0+13*wk-14}" y="{y0+rh*5+21}" fill="#0f172a" text-anchor="end">milestone: release</text>'
    s += '</g></svg>'
    return s

if __name__ == '__main__':
    print(len(fpb()), len(pert_curve()), len(gantt()))
