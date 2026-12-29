"""Executive Chart Designer: exhibit library.

Finished exhibit types built on the kit's primitives. Each function draws a complete,
tested exhibit to a consulting firm's published finish, so a deck picks proven forms
instead of improvising shapes. Every function returns (html, svg) to pass to K.page().

    import kit as K, exhibits as X
    h, s = X.chain(stages, zones, lanes, cols)
    K.add('p06', K.page(6, 'Value Chain', 'Sub-headline', h, s, 'Source  ...'))

Craft rules every function keeps (and every hand-built exhibit must keep too):
geometry exact to the numbers; 1 accent for the point, greys for context; thin lines;
labels on or beside their element, aligned to a grid, never overlapping; a legend at the
bottom of every exhibit that encodes meaning; nothing decorative that encodes nothing.
"""
import json
import math
import os
import kit as K


SOLID = 'background:#fff'          # a label that a thin line would cross


def radius(v, vmax, rmax):
    """Radius of a circle whose AREA is exact to v. Never add a fixed amount: a figure 4 times as large has 4 times the area."""
    return rmax * (v / vmax) ** 0.5


def _round1(v):
    k = 10 ** math.floor(math.log10(v))
    return max(m * k for m in (1, 2, 5) if m * k <= v)


def size_key(vmax, rmax, label, x, y, fmt=None):
    """2 sample circles with their figures, on 1 base line at y."""
    a, f, hh, s, cx = _round1(vmax), fmt or (lambda v: f'{v:,.4g}'), '', '', x
    for v in (a, a / 4):
        q = radius(v, vmax, rmax)
        s += K.dot(cx + q, y - q, q, 'none', stroke=K.G2, sw=1.2)
        hh += K.tx(cx + 2 * q + 6, y - 19, 60, f(v), 13, K.G1)
        cx += 2 * q + 62
    return hh + K.tx(cx, y - 19, 300, label, 13, K.G1), s


def _fmt(v, unit='€', suf='m'):
    return f"{unit}{v:,.0f}{suf}"


# ---------------------------------------------------------------- line drawings
def pylon(cx, top, h, col, w=1.6):
    """Lattice transmission pylon drawn as a line icon (no stock icon depicts one)."""
    b, t = h * 0.34, h * 0.09
    y0, y1 = top + h, top
    s = K.ln([(cx - b, y0), (cx - t, y1 + h * 0.08), (cx, y1), (cx + t, y1 + h * 0.08), (cx + b, y0)], col, w)
    for f, arm in ((0.22, 0.42), (0.42, 0.32)):
        yy = y1 + h * f
        half = b * (yy - y1) / h + t * (1 - (yy - y1) / h)
        s += K.ln([(cx - h * arm, yy), (cx + h * arm, yy)], col, w)
        for sx in (-1, 1):
            s += K.ln([(cx + sx * h * arm, yy), (cx + sx * h * arm, yy + h * 0.07)], col, w)
    for f0, f1 in ((0.42, 0.66), (0.66, 1.0)):
        ya, yb = y1 + h * f0, y1 + h * f1
        ha = t + (b - t) * f0
        hb = t + (b - t) * f1
        s += K.ln([(cx - ha, ya), (cx + hb, yb)], col, w * 0.8) + K.ln([(cx + ha, ya), (cx - hb, yb)], col, w * 0.8)
    return s


def pole(cx, top, h, col, w=1.6):
    """Distribution pole with crossarm and pole-mounted transformer."""
    s = K.ln([(cx, top), (cx, top + h)], col, w)
    s += K.ln([(cx - h * 0.32, top + h * 0.1), (cx + h * 0.32, top + h * 0.1)], col, w)
    for dx in (-0.32, 0, 0.32):
        s += K.dot(cx + h * dx, top + h * 0.1 - 3, 2.2, col)
    s += K.rect(cx + 3, top + h * 0.32, h * 0.2, h * 0.24, 'none', rx=2, stroke=col, sw=w)
    return s


# ---------------------------------------------------------------- value chain
def chain(stages, zones, lanes, cols, x0=320, x1=1236, y=196, ch=112, lane_y=350, lane_h=64, notch=24, gap=6,
          flows=(), total=None, flows_label='How the money flows back'):
    """Value chain as a chevron spine with the businesses drawn as lanes beneath it.

    stages: [dict(name, icon, tone)] in flow order; icon is a Tabler name or a function
            f(cx, top, size, colour) returning svg; tone 'reg' (accent), 'mkt' (grey) or 'end' (dark).
            The last stage is the destination: indented left edge, flat right edge, no arrow point.
    zones:  [(label, how_it_earns, first_stage, last_stage, tone)] named above the spine.
    lanes:  [dict(name, sub, span=(i, j), tone, figs=[value, ...], operator=False)]: each business
            spans every stage it does; operator=True draws a dashed bar for a body that runs assets it does not own.
    cols:   [heading, ...] for the figure columns on the right (for example 'Operating profit, €m').
    flows:  [(from_stage, to_stage, label)] money flowing back beneath the lanes.
    total:  optional dict(name, figs) row in the accent that proves the headline (for example the regulated share)."""
    if not lanes:
        raise ValueError('a value chain without figures is flow_chain()')
    n = len(stages)
    cw = (x1 - x0 - (n - 1) * gap - notch) / n
    col = {'reg': K.A, 'mkt': K.G2, 'end': K.AD}
    h = s = ''
    xs = []
    for i, st in enumerate(stages):
        x = x0 + i * (cw + gap)
        first, last = i == 0, i == n - 1
        s += K.chevron(x, y, cw, ch, col[st['tone']], notch, last=last, first=first)
        lft = x if first else x + notch
        rgt = x + cw if last else x + cw + notch * 0.5
        xs.append((x if first else x + notch * 0.6, x + cw))
        cx = (lft + rgt) / 2 + (notch * 0.25 if not first else 0)
        ic = 52
        if callable(st['icon']):
            s += st['icon'](cx, y + 14, ic, K.W)
        else:
            s += K.ti(st['icon'], cx - ic / 2, y + 14, ic, K.W, 1.6)
        h += K.tx(cx - cw / 2, y + ch - 36, cw, st['name'], 15, K.W, 400, align='center')
    for label, how, a, b, tone in zones:
        za, zb = xs[a][0], xs[b][1]
        c = K.A if tone == 'reg' else (K.AD if tone == 'end' else K.G1)
        h += K.tx(za, y - 58, zb - za, label.upper(), 13, c, 400, extra='letter-spacing:1.4px')
        h += K.tx(za, y - 38, zb - za, how, 13, K.G1)
        s += K.ln([(za, y - 12), (zb, y - 12)], c, 1.6 if tone == 'reg' else 1)
    fx = [x1 + 40 + k * 150 for k in range(len(cols))]
    for k, c in enumerate(cols):
        h += K.tx(fx[k], lane_y - 40, 140, c, 13, K.G1, 400, align='right')
        s += K.ln([(fx[k], lane_y - 12), (fx[k] + 140, lane_y - 12)], K.G3, 1)
    h += K.tx(56, lane_y - 40, 220, 'Business and how it earns', 13, K.G1, 400)
    s += K.ln([(56, lane_y - 12), (x0 - 24, lane_y - 12)], K.G3, 1)
    for r, ln_ in enumerate(lanes):
        yy = lane_y + r * lane_h
        c = K.A if ln_['tone'] == 'reg' else (K.AD if ln_['tone'] == 'end' else K.G1)
        h += K.tx(56, yy, x0 - 80, ln_['name'], 15, K.INK if not ln_.get('operator') else K.G1, 400)
        h += K.tx(56, yy + 21, x0 - 80, ln_['sub'], 13, K.G1)
        a, b = ln_['span']
        bx0, bx1 = xs[a][0] + 4, xs[b][1] - 4
        by = yy + 14
        if ln_.get('operator'):
            s += K.rect(bx0, by - 6, bx1 - bx0, 12, 'none', rx=6, stroke=K.G2, sw=1.2)
            s += K.ln([(bx0 + 8, by), (bx1 - 8, by)], K.G2, 1.2, dash='3 4')
        else:
            s += K.rect(bx0, by - 6, bx1 - bx0, 12, c, rx=6)
        for k, v in enumerate(ln_.get('figs', [])):
            h += K.tx(fx[k], yy - 2, 140, v, 24 if v else 15, c if not ln_.get('operator') else K.G1, 400, align='right')
        if r < len(lanes) - 1:
            s += K.ln([(56, yy + lane_h - 14), (fx[-1] + 140, yy + lane_h - 14)], K.G4, 1)
    ty = lane_y + len(lanes) * lane_h
    if total:
        s += K.ln([(56, ty - 10), (fx[-1] + 140, ty - 10)], K.A, 1.4)
        h += K.tx(56, ty, x0 - 80, total['name'], 15, K.A, 400)
        for k, v in enumerate(total['figs']):
            h += K.tx(fx[k], ty - 2, 140, v, 17, K.A, 400, align='right')
        ty += 44
    fy = ty + 26
    if flows:
        h += K.tx(56, fy - 12, x0 - 80, flows_label, 13, K.G1, 400)
    for k, (a, b, label) in enumerate(flows):
        yy = fy + k * 30
        xa = (xs[a][0] + xs[a][1]) / 2
        xb = (xs[b][0] + xs[b][1]) / 2
        s += K.ln([(xa, yy), (xb + 10, yy)], K.G1, 1.4, marker='ag')
        s += K.dot(xa, yy, 3.5, K.G1)
        h += K.tx(min(xa, xb) + 16, yy - 19, abs(xa - xb) - 32, label, 13, K.G1, align='center')
    return h, s


# ---------------------------------------------------------------- sources and uses
def _spread(cs, lo, hi, minsep):
    """Move label centres apart by at least minsep, keeping order, inside [lo, hi]."""
    ys = list(cs)
    for _ in range(60):
        moved = False
        for i in range(1, len(ys)):
            if ys[i] - ys[i - 1] < minsep:
                d = (minsep - (ys[i] - ys[i - 1])) / 2
                ys[i - 1] -= d
                ys[i] += d
                moved = True
        ys = [min(max(v, lo), hi) for v in ys]
        if not moved:
            break
    return ys


def sources_uses(sources, uses, x=330, y=210, h=560, cw=150, span=370, unit='€', suf='m',
                 heads=('Sources', 'Uses'), gap=None):
    """Sources and uses of cash as 2 columns of equal height, each segment to scale.

    sources, uses: [(label, value, fill)] top to bottom; fill is a colour or 'hatch' (for a draw
    on reserves or a gap the eye should land on). The totals must be equal; the function asserts it.
    gap: optional (covered, needed, text): a level line where the first source runs out, carried across to
    the uses column, and a bracket from `covered` to `needed` (both measured from the top) naming the gap."""
    ts, tu = sum(v for _, v, _ in sources), sum(v for _, v, _ in uses)
    assert abs(ts - tu) < 0.6, f'sources {ts} and uses {tu} differ'
    k = h / ts
    xl, xr = x, x + span
    h_ = s = ''
    for side, items, xc in ((0, sources, xl), (1, uses, xr)):
        top = y
        mids = []
        for lab, v, fill in items:
            hh = v * k
            if fill == 'hatch':
                s += K.rect(xc, top, cw, hh, 'url(#ha)', stroke=K.A, sw=1.2)
            else:
                s += K.rect(xc, top, cw, hh, fill)
            s += K.ln([(xc, top + hh), (xc + cw, top + hh)], K.W, 1.5)
            mids.append((top + hh / 2, hh, lab, v, fill))
            top += hh
        ys = _spread([m[0] for m in mids], y + 10, y + h - 10, 46)
        for (mid, hh, lab, v, fill), ly in zip(mids, ys):
            emph = fill in ('hatch', K.A)
            tc = K.A if emph else K.INK
            if side == 0:
                lx, lw, al = xc - 230, 200, 'right'
                ex = xc
            else:
                lx, lw, al = xc + cw + 30, 220, 'left'
                ex = xc + cw
            h_ += K.tx(lx, ly - 19, lw, f"{lab}", 13, K.G1, align=al)
            h_ += K.tx(lx, ly - 2, lw, _fmt(v, unit, suf), 17, tc, 400, align=al)
            if abs(ly - mid) > 2 or hh < 30:
                ax = lx + lw + 6 if side == 0 else lx - 6
                s += K.ln([(ax, ly + 6), (ex + (-8 if side == 0 else 8), ly + 6), (ex + (-2 if side == 0 else 2), mid)], K.G3, 1)
        h_ += K.tx(xc - 40, y - 52, cw + 80, f"{heads[side]}", 15, K.INK, 400, align='center')
        h_ += K.tx(xc - 40, y - 32, cw + 80, _fmt(ts, unit, suf), 13, K.G1, align='center')
    for yy in (y, y + h):
        s += K.ln([(xl + cw + 4, yy), (xr - 4, yy)], K.G3, 1, dash='2 4')
    if gap:
        cov, need, text = gap
        y0, y1 = y + cov * k, y + need * k
        s += K.ln([(xl + cw, y0), (xr + cw, y0)], K.A, 1.4, dash='5 4')
        bx = xr - 16
        s += K.ln([(bx + 8, y0), (bx, y0), (bx, y1), (bx + 8, y1)], K.A, 1.6)
        h_ += K.tx(xl + cw + 24, (y0 + y1) / 2 - 30, xr - xl - cw - 56, text, 15, K.A, 400, align='right')
    return h_, s


def callouts(items, x, y, w=380, gap=150):
    """Stack of large figures with a 1-line meaning each: [(figure, text, emphasis)]. No boxes."""
    h = s = ''
    for i, (fig, text, emph) in enumerate(items):
        yy = y + i * gap
        h += K.tx(x, yy, w, fig, 40, K.A if emph else K.INK, 300)
        h += K.tx(x, yy + 56, w, text, 15, K.G1)
        if i < len(items) - 1:
            s += K.ln([(x, yy + gap - 22), (x + w, yy + gap - 22)], K.G4, 1)
    return h, s


# ---------------------------------------------------------------- target clock
def target_clock(targets, start, end, now, cx=430, cy=500, r=224, label_x=760, label_w=330, top=170,
                 bottom=790):
    """2 clocks in 1: the hand shows the share of the target window used; each target is a marker on
    the rim at its own progress, so a marker behind the hand is a target falling behind time.

    targets: [dict(name, detail, p, p_hi=None)] with progress p as a fraction (p_hi for a range).
    start, end, now: years; the hand sits at (now - start) / (end - start).
    Markers on the right half are labelled in a column at label_x; markers on the left half in a column
    to the left of the dial; labels never touch, leader lines elbow to them."""
    used = (now - start) / (end - start)
    h = s = ''
    ang = lambda f: math.radians(-90 + 360 * f)
    pt = lambda f, rr: (cx + rr * math.cos(ang(f)), cy + rr * math.sin(ang(f)))
    # time used: a light sector, the hand, year ticks
    x0, y0 = pt(0, r)
    x1_, y1_ = pt(used, r)
    large = 1 if used > 0.5 else 0
    s += K.path(f'M{cx},{cy} L{x0:.1f},{y0:.1f} A{r},{r} 0 {large} 1 {x1_:.1f},{y1_:.1f} Z', fill=K.G5)
    s += f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='none' stroke='{K.G2}' stroke-width='1.4'/>"
    yrs = int(end - start)
    for k in range(yrs):
        f = k / yrs
        a, b = pt(f, r - 10), pt(f, r)
        s += K.ln([a, b], K.G2, 1.2)
        lx, ly = pt(f, r - 30)
        if abs(f - used) > 0.02:
            h += K.tx(lx - 30, ly - 9, 60, f"{int(start + k)}", 13, K.G1, align='center', chk=False)
    hx, hy = pt(used, r - 14)
    s += K.ln([(cx, cy), (hx, hy)], K.INK, 3, cap='round') + K.dot(cx, cy, 6, K.INK)
    tx_, ty_ = pt(used, r + 22)
    h += K.tx(tx_ + 6, ty_ - 8, 200, f"Hand at end {int(now)}", 15, K.INK, 400)
    h += K.tx(tx_ + 6, ty_ + 14, 200, f"{used:.0%} of the window used", 13, K.G1)
    kh, ks = K.legend([('sq', K.G5, 'Time used'), ('dot', K.A, 'Target behind time'), ('dot', K.G1, 'Target ahead of time')],
                      56, bottom + 8)
    h += kh
    s += ks
    # markers
    rm = r + 18
    right, left = [], []
    for t in targets:
        f = t['p'] if t.get('p_hi') is None else (t['p'] + t['p_hi']) / 2
        behind = (t.get('p_hi') or t['p']) < used
        c = K.A if behind else K.G1
        if t.get('p_hi') is not None:
            a0, a1 = ang(t['p']), ang(t['p_hi'])
            p0, p1 = pt(t['p'], rm), pt(t['p_hi'], rm)
            s += f"<path d='M{p0[0]:.1f},{p0[1]:.1f} A{rm},{rm} 0 0 1 {p1[0]:.1f},{p1[1]:.1f}' fill='none' stroke='{c}' stroke-width='5' stroke-linecap='round'/>"
        else:
            px, py = pt(f, rm)
            s += K.dot(px, py, 7, c)
        (right if f <= 0.5 else left).append((f, t, c))
    right.sort(key=lambda z: z[0])
    left.sort(key=lambda z: -z[0])
    for group, side in ((right, 1), (left, -1)):
        if not group:
            continue
        want = [pt(f, rm)[1] for f, _, _ in group]
        ys = _spread(want, top + 20, bottom - 20, 66)
        for (f, t, c), ly in zip(group, ys):
            px, py = pt(f, rm + 9)
            if side == 1:
                lx = label_x
                s += K.ln([(px, py), (lx - 40, ly + 10), (lx - 10, ly + 10)], K.G3, 1)
                al = 'left'
            else:
                lx = 56
                s += K.ln([(px, py), (lx + 196, ly + 10), (lx + 186, ly + 10)], K.G3, 1)
                al = 'right'
            val = f"{t['p']:.0%}" if t.get('p_hi') is None else f"{t['p']:.0%} to {t['p_hi']:.0%}"
            lw = label_w if side == 1 else 180
            h += K.tx(lx, ly - 6, lw, f"{t['name']}&nbsp;&nbsp;<span style='color:{c};font-weight:400'>{val}</span>",
                      15, K.INK, 400, align=al)
            h += K.tx(lx, ly + 15, lw, t['detail'], 13, K.G1, align=al)
    return h, s


# ---------------------------------------------------------------- shared scale helpers
def _nice(v):
    """Round a value label: 1,130 / 87.5 / 8 / 0.9; negatives carry a true minus sign."""
    a = abs(v)
    t = f"{a:,.0f}" if (a >= 100 or float(a).is_integer()) else (f"{a:,.1f}" if a >= 1 else f"{a:,.2f}")
    return ('\u2212' if v < 0 else '') + t


# ---------------------------------------------------------------- waterfall (bridge)
def waterfall(start, steps, end, x=80, y=200, w=1000, h=480, emph=(), fmt=_nice, unit=''):
    """Bridge from a start total to an end total through signed steps, every bar to scale from 0.

    start, end: (label, value); steps: [(label, delta)] in the order to read them (largest first is usual);
    emph: labels of the steps the headline is about (drawn in the accent; other steps in grey).
    The end must equal start plus the steps; the function asserts it."""
    tot = start[1] + sum(d for _, d in steps)
    assert abs(tot - end[1]) < 0.6, f'bridge does not close: {tot} against {end[1]}'
    run, lo, hi = start[1], min(0, start[1], end[1]), max(start[1], end[1])
    for _, d in steps:
        run += d
        lo, hi = min(lo, run), max(hi, run)
    k = (h - 40) / (hi - lo)
    base = y + h - (-lo) * k
    n = len(steps) + 2
    slot = w / n
    bw = slot * 0.56
    hh = s = ''
    def col(i, v0, v1, fill, label, val, delta=False):
        nonlocal hh, s
        cx = x + slot * i + slot / 2
        top, bot = base - max(v0, v1) * k, base - min(v0, v1) * k
        s_ = K.rect(cx - bw / 2, top, bw, max(bot - top, 1.5), fill)
        lab_y = top - 26 if v1 >= v0 or not delta else bot + 6
        txt = (('+' if v1 > v0 else '') if delta else '') + fmt(val) + unit
        hh += K.tx(cx - slot / 2, lab_y, slot, txt, 15, K.A if fill == K.A else K.INK, 400, align='center')
        hh += K.tx(cx - slot / 2 + 4, base + 12, slot - 8, label, 13, K.G1, align='center')
        s += s_
        return cx
    prev = col(0, 0, start[1], K.G1, start[0], start[1])
    run = start[1]
    for i, (lab, d) in enumerate(steps, start=1):
        cx = x + slot * i + slot / 2
        s += K.ln([(prev + bw / 2, base - run * k), (cx - bw / 2, base - run * k)], K.G2, 1, dash='2 3')
        col(i, run, run + d, K.A if lab in emph else K.G3, lab, d, delta=True)
        prev = cx
        run += d
    cx = x + slot * (n - 1) + slot / 2
    s += K.ln([(prev + bw / 2, base - run * k), (cx - bw / 2, base - run * k)], K.G2, 1, dash='2 3')
    col(n - 1, 0, end[1], K.G1, end[0], end[1])
    s += K.ln([(x, base), (x + w, base)], K.G2, 1.2)
    return hh, s


# ---------------------------------------------------------------- bar mekko
def bar_mekko(items, x=80, y=200, w=1000, h=440, emph=(), wlabel='', hlabel='', hfmt=lambda v: f"{v:.0%}"):
    """Columns whose width is 1 measure (for example share of revenue) and height another (margin), so
    area reads as the product (profit). items: [(label, width_value, height_value)], drawn in the given order."""
    tw = sum(a for _, a, _ in items)
    mx = max(b for _, _, b in items)
    k = (h - 30) / mx
    cx = x
    hh = s = ''
    for lab, a, b in items:
        cw = w * a / tw
        bh = b * k
        fill = K.A if lab in emph else K.G3
        s += K.rect(cx + 1, y + h - bh, cw - 2, bh, fill)
        hh += K.tx(cx, y + h - bh - 24, cw, hfmt(b), 15, K.A if lab in emph else K.INK, 400, align='center')
        if cw >= 130:
            hh += K.tx(cx + 2, y + h + 10, cw - 4, lab, 13, K.INK, 400, align='center')
            hh += K.tx(cx + 2, y + h + 30, cw - 4, f"{a / tw:.0%}", 13, K.G1, align='center')
        else:
            hh += K.tx(cx + cw / 2 - 80, y + h - bh - 46, 160, lab, 13, K.INK, 400, align='center')
            hh += K.tx(cx + 2, y + h + 10, cw - 4, f"{a / tw:.0%}", 13, K.G1, align='center')
        cx += cw
    s += K.ln([(x, y + h), (x + w, y + h)], K.G2, 1.2)
    if wlabel:
        hh += K.tx(x, y + h + 56, w, wlabel, 13, K.G1, align='center')
    if hlabel:
        hh += K.tx(x, y - 34, w, hlabel, 13, K.G1)
    return hh, s


# ---------------------------------------------------------------- reported points against a path to target
def path_to_target(points, target, x=80, y=200, w=1000, h=440, unit='', vmin=0, fmt=_nice):
    """Reported values as columns on a true time axis, the straight path from the first point to the target,
    and the gap at the latest point. Only reported years get a column; nothing is drawn between them.
    points: [(year, value)]; target: (year, value)."""
    y0, y1 = points[0][0], target[0]
    vmax = max(max(v for _, v in points), target[1])
    k = (h - 40) / (vmax - vmin)
    X = lambda yr: x + (yr - y0) / (y1 - y0) * (w - 60) + 30
    Y = lambda v: y + h - (v - vmin) * k
    hh = s = ''
    for yr in range(int(y0), int(y1) + 1):
        hh += K.tx(X(yr) - 30, y + h + 10, 60, str(yr), 13, K.G1, align='center')
    bw = min(60, (w - 60) / (y1 - y0) * 0.5)
    for yr, v in points:
        s += K.rect(X(yr) - bw / 2, Y(v), bw, Y(vmin) - Y(v), K.G2)
        hh += K.tx(X(yr) - 50, Y(v) - 26, 100, fmt(v) + unit, 15, K.INK, 400, align='center')
    s += K.ln([(X(y0), Y(points[0][1])), (X(y1), Y(target[1]))], K.A, 1.6, dash='6 4')
    s += K.dot(X(y1), Y(target[1]), 7, K.A)
    hh += K.tx(X(y1) - 120, Y(target[1]) - 30, 150, f"Target {fmt(target[1])}{unit}", 15, K.A, 400, align='right')
    ly, lv = points[-1]
    need = points[0][1] + (target[1] - points[0][1]) * (ly - y0) / (y1 - y0)
    s += K.ln([(X(ly) + bw / 2 + 6, Y(lv)), (X(ly) + bw / 2 + 6, Y(need))], K.A, 2)
    s += K.dot(X(ly), Y(need), 4.5, K.W, stroke=K.A, sw=1.6)
    gap = lv - need
    gy = min(Y(lv), Y(need)) - 64
    hh += K.tx(X(ly) + bw / 2 + 30, gy, 220,
               f"{fmt(abs(gap))}{unit} {'behind' if (gap > 0) == (target[1] < points[0][1]) else 'ahead of'} the path", 15, K.A, 400)
    hh += K.tx(X(ly) + bw / 2 + 30, gy + 22, 220, f"path value {fmt(need)}{unit} in {ly}", 13, K.G1)
    s += K.ln([(x, Y(vmin)), (x + w, Y(vmin))], K.G2, 1.2)
    return hh, s


# ---------------------------------------------------------------- small multiples
def small_multiples(rows, panels, x=80, y=210, w=1200, row_h=58, name_w=230, emph=(), fmt=lambda v: f"{v:.0%}"):
    """1 horizontal bar panel per measure, all on 1 scale, rows shared, so a reader compares across panels
    without a legend. rows: [label]; panels: [(title, [value per row])]."""
    mx = max(max(v) for _, v in panels)
    pw = (w - name_w) / len(panels)
    hh = s = ''
    for r, lab in enumerate(rows):
        yy = y + 40 + r * row_h
        hh += K.tx(x, yy + 2, name_w - 20, lab, 15, K.A if lab in emph else K.INK, 400)
    for p, (title, vals) in enumerate(panels):
        px = x + name_w + p * pw
        hh += K.tx(px, y, pw - 30, title, 15, K.INK, 400)
        s += K.ln([(px, y + 28), (px + pw - 30, y + 28)], K.G3, 1)
        for r, v in enumerate(vals):
            yy = y + 40 + r * row_h
            bl = (pw - 90) * v / mx
            s += K.rect(px, yy + 4, bl, 20, K.A if rows[r] in emph else K.G3)
            hh += K.tx(px + bl + 8, yy + 2, 70, fmt(v), 15, K.A if rows[r] in emph else K.INK, 400)
    return hh, s


# ---------------------------------------------------------------- dumbbell
def dumbbell(rows, a_lab, b_lab, x=80, y=210, w=1200, row_h=70, name_w=250, emph=(), fmt=_nice, unit=''):
    """Before and after for each row on 1 scale: hollow dot = before, solid dot = after, change at the right.
    rows: [(label, before, after)]."""
    mx = max(max(a, b) for _, a, b in rows)
    sx = w - name_w - 290
    X = lambda v: x + name_w + v / mx * sx
    hh = s = ''
    hh += K.tx(x + name_w, y, sx, f"&#9675; {a_lab}&nbsp;&nbsp;&nbsp;&#9679; {b_lab}", 13, K.G1)
    hh += K.tx(x + w - 140, y, 140, 'Change', 13, K.G1, 400, align='right')
    s += K.ln([(x, y + 28), (x + w, y + 28)], K.G3, 1)
    for r, (lab, a, b) in enumerate(rows):
        yy = y + 60 + r * row_h
        c = K.A if lab in emph else K.G1
        hh += K.tx(x, yy - 11, name_w - 20, lab, 15, K.INK, 400)
        s += K.ln([(X(a), yy), (X(b), yy)], c, 3)
        s += K.dot(X(a), yy, 7, K.W, stroke=K.G1, sw=1.6) + K.dot(X(b), yy, 8, c)
        left, right = (a, b) if a < b else (b, a)
        if X(left) - 110 < x + name_w:
            hh += K.tx(X(left) - 48, yy + 12, 96, fmt(left) + unit, 13, K.G1 if left == a else c, 400 if left == b else 300, align='center')
        else:
            hh += K.tx(X(left) - 110, yy - 10, 96, fmt(left) + unit, 13, K.G1 if left == a else c, 400 if left == b else 300, align='right')
        hh += K.tx(X(right) + 14, yy - 10, 96, fmt(right) + unit, 13, K.G1 if right == a else c, 400 if right == b else 300)
        ch = (b - a) / a if a else 0
        txt = f"{ch:+.0%}" if abs(ch) < 5 else f"{b / a:.0f} times"
        hh += K.tx(x + w - 140, yy - 12, 140, txt, 17, c, 400, align='right')
    return hh, s


# ---------------------------------------------------------------- bubble matrix with a parity line
def bubble_matrix(items, xlab, ylab, x=120, y=200, w=760, h=560, emph=(), above='', below='',
                  fmt=lambda v: f"{v:.0%}", offsets=None, xshort='x', yshort='y',
                  size_label='', size_fmt=None):
    """Each item placed by 2 shares (x, y) on equal scales, bubble area to a third measure, with the parity
    line where both shares are equal; the zones above and below it are named. items: [(label, x, y, size)].
    offsets: {label: (dx, dy, align, leader)} to place a label away from crowding; by default a label sits above
    a bubble above the line and below a bubble below it, so no label crosses the line."""
    mx = max(max(a, b) for _, a, b, _ in items) * 1.1
    X = lambda v: x + v / mx * w
    Y = lambda v: y + h - v / mx * h
    smax = max(z for *_, z in items)
    hh = s = ''
    s += K.ln([(x, y + h), (x + w, y + h)], K.G2, 1.2) + K.ln([(x, y + h), (x, y)], K.G2, 1.2)
    s += K.ln([(X(0), Y(0)), (X(mx), Y(mx))], K.G2, 1.2, dash='5 4')
    for t in (0.2, 0.4, 0.6):
        if t < mx:
            hh += K.tx(X(t) - 30, y + h + 8, 60, fmt(t), 13, K.G1, align='center')
            hh += K.tx(x - 70, Y(t) - 9, 60, fmt(t), 13, K.G1, align='right')
    hh += K.tx(x, y + h + 34, w, xlab, 13, K.G1, align='center')
    hh += K.tx(x - 70, y - 34, 400, ylab, 13, K.G1)
    if above:
        hh += K.tx(X(mx * 0.04), Y(mx * 0.9), 300, above, 15, K.G1, 400)
    if below:
        hh += K.tx(X(mx * 0.55), Y(mx * 0.05), 320, below, 15, K.G1, 400, align='right')
    if size_label:
        kh, ks = size_key(smax, 56, size_label, x, y + h + 96 + 2 * radius(_round1(smax), smax, 56) - 60, size_fmt)
        hh, s = hh + kh, s + ks
    for i, (lab, a, b, z) in enumerate(items):
        r = radius(z, smax, 56)
        c = K.A if lab in emph else K.G2
        s += K.dot(X(a), Y(b), r, c, op=0.85)
        o = (offsets or {}).get(lab)
        if o is None:
            o = (-115, -r - 50, 'center') if b >= a else (-115, r + 8, 'center')
        dx, dy = o[0], o[1]
        al = o[2] if len(o) > 2 else 'left'
        lx, ly = X(a) + dx, Y(b) + dy
        if len(o) > 3 and o[3]:
            ang_ = math.atan2(ly + 20 - Y(b), lx - X(a))
            s += K.ln([(X(a) + r * math.cos(ang_), Y(b) + r * math.sin(ang_)), (lx - 4, ly + 20)], K.G3, 1)
        hh += K.tx(lx, ly, 230, lab, 15, K.INK, 400, align=al)
        hh += K.tx(lx, ly + 21, 230, f"{fmt(a)} of {xshort}, {fmt(b)} of {yshort}", 13, K.G1, align=al)
    return hh, s


# ---------------------------------------------------------------- crafted balance
def balance(left, right, cx=560, cy=330, beam=640, unit='€', suf='m', max_tilt=10, block_w=150, scale=None, gap_note=None):
    """A balance whose beam tilts by the 2 sides' gap, carrying 1 block per side drawn to scale.

    left, right: (title, [(label, value, fill)]) stacked bottom to top on each pan.
    tilt = 4 x max_tilt x (heavier - lighter) / (heavier + lighter), capped at max_tilt degrees; the heavier side
    sits lower. Every block is drawn to 1 scale (px per unit), so the reader compares heights and the tilt
    only confirms the direction. Pans hang from hangers on vertical strings, so no line crosses a block."""
    L = sum(v for _, v, _ in left[1])
    Rr = sum(v for _, v, _ in right[1])
    tilt = max_tilt * (Rr - L) / (Rr + L) * 4
    tilt = max(-max_tilt, min(max_tilt, tilt))
    a = math.radians(tilt)
    half = beam / 2
    lx, ly = cx - half * math.cos(a), cy - half * math.sin(a)
    rx, ry = cx + half * math.cos(a), cy + half * math.sin(a)
    k = scale or 380 / max(L, Rr)
    hh = s = ''
    s += K.poly([(cx, cy + 4), (cx - 24, cy + 420), (cx + 24, cy + 420)], K.G4)
    s += K.ln([(cx - 70, cy + 420), (cx + 70, cy + 420)], K.G2, 1.6)
    s += K.ln([(lx, ly), (rx, ry)], K.INK, 3, cap='round') + K.dot(cx, cy, 6, K.INK)
    for (title, parts), (px, py), side in ((left, (lx, ly), -1), (right, (rx, ry), 1)):
        tot = sum(v for _, v, _ in parts)
        pan_y = py + 48 + tot * k
        hx0, hx1 = px - block_w / 2 - 12, px + block_w / 2 + 12
        s += K.ln([(px, py), (px, py + 26)], K.G1, 1.4) + K.ln([(hx0, py + 26), (hx1, py + 26)], K.G1, 1.4)
        s += K.ln([(hx0, py + 26), (hx0, pan_y)], K.G2, 1) + K.ln([(hx1, py + 26), (hx1, pan_y)], K.G2, 1)
        s += K.ln([(px - block_w / 2 - 14, pan_y), (px + block_w / 2 + 14, pan_y)], K.INK, 2.2, cap='round')
        top = pan_y
        mids = []
        for lab, v, fill in parts:
            bh = v * k
            top -= bh
            s += K.rect(px - block_w / 2, top, block_w, bh, fill)
            s += K.ln([(px - block_w / 2, top), (px + block_w / 2, top)], K.W, 1.5)
            mids.append((top + bh / 2, lab, v, fill))
        ys = _spread([m[0] for m in sorted(mids)], top, pan_y, 42)
        for (mid, lab, v, fill), yy in zip(sorted(mids), ys):
            if len(parts) == 1:
                break
            emph = fill == K.A
            if side == -1:
                hh += K.tx(px - block_w / 2 - 230, yy - 20, 210, lab, 13, K.G1, align='right')
                hh += K.tx(px - block_w / 2 - 230, yy - 2, 210, f"{unit}{v:,.0f}{suf}", 17, K.A if emph else K.INK, 400, align='right')
            else:
                hh += K.tx(px + block_w / 2 + 20, yy - 20, 210, lab, 13, K.G1)
                hh += K.tx(px + block_w / 2 + 20, yy - 2, 210, f"{unit}{v:,.0f}{suf}", 17, K.A if emph else K.INK, 400)
        hh += K.tx(px - 160, pan_y + 14, 320, f"{title}, {unit}{tot:,.0f}{suf}", 15, K.INK, 400, align='center')
        if gap_note and tot == max(L, Rr) and L != Rr:
            lv = min(L, Rr) * k
            gy0, gy1 = pan_y - tot * k, pan_y - lv
            s += K.ln([(px - block_w / 2 - 4, gy1), (px + block_w / 2 + 4, gy1)], K.A, 1.6, dash='5 3')
            bx = px - side * (block_w / 2 + 22)
            s += K.ln([(bx + side * 8, gy0), (bx, gy0), (bx, gy1), (bx + side * 8, gy1)], K.A, 1.6)
            tx0 = bx - 220 if side == 1 else bx + 12
            hh += K.tx(tx0, (gy0 + gy1) / 2 - 22, 208, gap_note, 15, K.A, 400, align='right' if side == 1 else 'left')
    return hh, s


# ================================================================ chart families (chart-families.md)
# Every function takes a box (x, y, w, h) in page pixels and returns (html, svg). emph names the items the
# headline is about: they take the accent, everything else is grey. Numbers are formatted by fmt (default _nice).

def _scale(d0, d1, p0, p1):
    return lambda v: p0 + (v - d0) / (d1 - d0) * (p1 - p0) if d1 != d0 else p0


def _ticks(lo, hi, n=4):
    """Round tick values (1, 2, 2.5 or 5 times a power of 10) covering lo to hi."""
    span = (hi - lo) or 1
    raw = span / n
    p10 = 10 ** math.floor(math.log10(raw))
    step = min((m * p10 for m in (1, 2, 2.5, 5, 10)), key=lambda v: abs(v - raw))
    t0 = math.ceil(lo / step) * step
    out, t = [], t0
    while t <= hi + 1e-9:
        out.append(round(t, 10))
        t += step
    return out


def _c(lab, emph, base=None):
    return K.A if lab in emph else (base or K.G3)


def _tc(lab, emph):
    return K.A if lab in emph else K.INK


# ---------------------------------------------------------------- A. comparing items
def ranked_bar(items, x=80, y=200, w=900, row_h=44, name_w=260, emph=(), fmt=_nice, unit='', sort=True):
    """1. Ranked bar: which items matter most. items: [(label, value)], sorted largest first unless sort=False."""
    it = sorted(items, key=lambda t: -t[1]) if sort else items
    mx = max(v for _, v in it)
    bw = w - name_w - 90
    h = s = ''
    for i, (lab, v) in enumerate(it):
        yy = y + i * row_h
        h += K.tx(x, yy + 2, name_w - 16, lab, 15, _tc(lab, emph), 400 if lab in emph else 300, align='right')
        L = bw * v / mx
        s += K.rect(x + name_w, yy + 4, L, row_h * 0.52, _c(lab, emph))
        h += K.tx(x + name_w + L + 8, yy + 2, 80, fmt(v) + unit, 15, _tc(lab, emph), 400)
    return h, s


def clustered_column(cats, series, x=80, y=200, w=900, h=420, emph=(), fmt=_nice, unit='', diff=None):
    """2. Clustered column: 2 or 3 series within each category. series: [(name, [values])], actual first.
    diff: optional (series_a, series_b) index pair; an arrow shows the gap where it is the message."""
    ns, nc = len(series), len(cats)
    mx = max(max(v) for _, v in series)
    slot = w / nc
    bw = slot * 0.7 / ns
    Y = _scale(0, mx, y + h, y + 30)
    tones = [K.A, K.G2, K.G4]
    hh = s = ''
    for j, c in enumerate(cats):
        x0 = x + j * slot + slot * 0.15
        for i, (nm, vals) in enumerate(series):
            v = vals[j]
            col = tones[i] if not emph else (_c(nm, emph) if i else (K.A if nm in emph else K.G2))
            s += K.rect(x0 + i * bw, Y(v), bw - 3, y + h - Y(v), col)
            hh += K.tx(x0 + i * bw, Y(v) - 22, bw - 3, fmt(v) + unit, 13, K.INK, 400 if i == 0 else 300, align='center')
        hh += K.tx(x + j * slot, y + h + 10, slot, c, 13, K.G1, align='center')
        if diff:
            a, b = diff
            va, vb = series[a][1][j], series[b][1][j]
            xa = x0 + a * bw + bw / 2 - 1.5
            xb = x0 + b * bw + bw / 2 - 1.5
            ya, yb = Y(va) - 30, Y(vb) - 30
            top = min(ya, yb) - 14
            s += K.ln([(xa, ya), (xa, top), (xb, top), (xb, yb)], K.G1, 1, marker='ag')
            d = va - vb
            hh += K.tx((xa + xb) / 2 - 50, top - 22, 100, ('+' if d > 0 else '') + fmt(d) + unit, 13, K.A, 400, align='center')
    s += K.ln([(x, y + h), (x + w, y + h)], K.G2, 1.2)
    kh, ks = K.legend([('sq', tones[i] if not emph else K.G2, nm) for i, (nm, _) in enumerate(series)], x, y + h + 40)
    return hh + kh, s + ks


def butterfly(items, left_label, right_label, x=80, y=200, w=1100, row_h=46, name_w=230, emph=(), fmt=_nice, unit='',
              net_label='Net'):
    """4. Diverging (butterfly) bar: a positive and a negative amount per item on 1 scale. items: [(label, left, right)]
    with both amounts positive; left is drawn to the left of the shared zero line. Sorted by net."""
    it = sorted(items, key=lambda t: -(t[2] - t[1]))
    mx = max(max(a, b) for _, a, b in it)
    half = (w - name_w - 120 - 160) / 2
    zx = x + name_w + 80 + half
    hh = s = ''
    hh += K.tx(zx - half, y - 30, half - 10, left_label, 13, K.G1, 400, align='right')
    hh += K.tx(zx + 10, y - 30, half, right_label, 13, K.G1, 400)
    hh += K.tx(x + w - 100, y - 30, 100, net_label, 13, K.G1, 400, align='right')
    for i, (lab, a, b) in enumerate(it):
        yy = y + i * row_h
        hh += K.tx(x, yy + 2, name_w - 16, lab, 15, _tc(lab, emph), 400 if lab in emph else 300, align='right')
        la, lb = half * a / mx, half * b / mx
        s += K.rect(zx - la, yy + 4, la, row_h * 0.52, K.G3) + K.rect(zx, yy + 4, lb, row_h * 0.52, _c(lab, emph, K.G2))
        hh += K.tx(zx - la - 78, yy + 2, 70, fmt(a) + unit, 13, K.G1, align='right')
        hh += K.tx(zx + lb + 8, yy + 2, 70, fmt(b) + unit, 13, K.INK)
        n = b - a
        hh += K.tx(x + w - 100, yy + 2, 100, ('+' if n > 0 else '') + fmt(n) + unit, 15, _tc(lab, emph), 400, align='right')
    s += K.ln([(zx, y - 6), (zx, y + len(it) * row_h)], K.G1, 1.2)
    return hh, s


def dot_plot(items, x=80, y=200, w=900, row_h=40, name_w=240, emph=(), fmt=_nice, unit='', lo=None, hi=None):
    """5. Dot plot: precise positions on 1 scale when values are close. items: [(label, value)]."""
    vs = [v for _, v in items]
    lo = min(vs) if lo is None else lo
    hi = max(vs) if hi is None else hi
    pad = (hi - lo) * 0.08 or 1
    X = _scale(lo - pad, hi + pad, x + name_w, x + w - 70)
    hh = s = ''
    for i, (lab, v) in enumerate(sorted(items, key=lambda t: -t[1])):
        yy = y + i * row_h + 12
        hh += K.tx(x, yy - 10, name_w - 16, lab, 15, _tc(lab, emph), 400 if lab in emph else 300, align='right')
        s += K.ln([(x + name_w, yy), (x + w - 70, yy)], K.G4, 1)
        s += K.dot(X(v), yy, 7, _c(lab, emph, K.G1))
        hh += K.tx(X(v) + 12, yy - 10, 70, fmt(v) + unit, 13, _tc(lab, emph), 400 if lab in emph else 300)
    return hh, s


# ---------------------------------------------------------------- B. change over time
def line(series, xlabels, x=80, y=200, w=1000, h=420, emph=(), fmt=_nice, unit='', lo=None, hi=None, base_line=None):
    """6. Line: direction and pace. series: [(name, [values or None], first_forecast_index or None)]; each line is
    labelled at its end; values from first_forecast_index on are dashed. base_line: optional (value, label)."""
    allv = [v for _, vs, _ in series for v in vs if v is not None]
    span_ = max(allv) - min(allv) or 1
    lo = (min(allv) - span_ * 0.15) if lo is None else lo
    hi = (max(allv) + span_ * 0.1) if hi is None else hi
    n = len(xlabels)
    X = lambda i: x + 40 + i * (w - 220) / (n - 1)
    Y = _scale(lo, hi, y + h, y)
    hh = s = ''
    for i, xl in enumerate(xlabels):
        hh += K.tx(X(i) - 40, y + h + 10, 80, str(xl), 13, K.G1, align='center')
    s += K.ln([(x, y + h), (X(n - 1) + 10, y + h)], K.G2, 1.2)
    if base_line:
        s += K.ln([(x, Y(base_line[0])), (X(n - 1), Y(base_line[0]))], K.G3, 1, dash='3 3')
        hh += K.tx(X(n - 1) - 300, Y(base_line[0]) + 4, 300, base_line[1], 13, K.G1, align='right')
    ends = []
    for nm, vs, fc in series:
        col = K.A if nm in emph or (not emph and len(series) == 1) else K.G2
        wdt = 2.6 if col == K.A else 1.8
        pts = [(X(i), Y(v)) for i, v in enumerate(vs) if v is not None]
        idx = [i for i, v in enumerate(vs) if v is not None]
        if fc is None:
            s += K.ln(pts, col, wdt)
        else:
            k = idx.index(fc) if fc in idx else len(pts)
            s += K.ln(pts[:k + 1], col, wdt) + K.ln(pts[k:], col, wdt, dash='6 4')
        lx, ly = pts[-1]
        s += K.dot(lx, ly, 4, col)
        ends.append((ly, nm, fmt(vs[idx[-1]]) + unit, col))
    ys = _spread([e[0] for e in sorted(ends)], y, y + h, 36)
    for (ly0, nm, val, col), ly in zip(sorted(ends), ys):
        hh += K.tx(X(n - 1) + 14, ly - 18, 170, nm, 13, col if col == K.A else K.G1, 400)
        hh += K.tx(X(n - 1) + 14, ly - 1, 170, val, 15, col if col == K.A else K.INK, 400)
    return hh, s


def indexed_growth(series, xlabels, base_label, **kw):
    """9. Indexed growth: series rebased to 100 at the first period. series: [(name, [values], forecast_index)]."""
    idx = [(nm, [None if v is None else v / vs[0] * 100 for v in vs], fc) for nm, vs, fc in series]
    kw.setdefault('fmt', lambda v: f"{v:.0f}")
    return line(idx, xlabels, base_line=(100, f"Base {base_label} = 100"), **kw)


def column_time(periods, values, x=80, y=200, w=900, h=420, emph=(), fmt=_nice, unit='', cagr=True):
    """7. Column over time: the size of each period's amount, with a growth arrow from first to last."""
    n = len(periods)
    mx = max(values)
    slot = w / n
    bw = slot * 0.58
    Y = _scale(0, mx, y + h, y + 70)
    hh = s = ''
    for i, (p, v) in enumerate(zip(periods, values)):
        cx = x + i * slot + slot / 2
        col = K.A if (p in emph or str(p) in emph) else K.G3
        s += K.rect(cx - bw / 2, Y(v), bw, y + h - Y(v), col)
        hh += K.tx(cx - slot / 2, Y(v) - 24, slot, fmt(v) + unit, 15, K.INK, 400, align='center')
        hh += K.tx(cx - slot / 2, y + h + 10, slot, str(p), 13, K.G1, align='center')
    s += K.ln([(x, y + h), (x + w, y + h)], K.G2, 1.2)
    if cagr and values[0] > 0 and n > 2:
        g = (values[-1] / values[0]) ** (1 / (n - 1)) - 1
        x0, x1 = x + slot / 2, x + (n - 0.5) * slot
        ya = y + 26
        s += K.ln([(x0, Y(values[0]) - 32), (x0, ya), (x1, ya), (x1, Y(values[-1]) - 32)], K.A, 1.4, marker='aa')
        hh += K.tx((x0 + x1) / 2 - 120, ya - 26, 240, f"{g:+.1%} a year", 15, K.A, 400, align='center',
                   extra='background:#fff')
    return hh, s


def slope(items, a_lab, b_lab, x=200, y=200, w=700, h=460, emph=(), fmt=_nice, unit=''):
    """8. Slope chart: who rose and who fell between 2 dates. items: [(label, a, b)]."""
    vs = [v for _, a, b in items for v in (a, b)]
    Y = _scale(min(vs), max(vs), y + h, y)
    xa, xb = x + 180, x + w - 180
    hh = s = ''
    hh += K.tx(xa - 60, y - 40, 120, a_lab, 13, K.G1, 400, align='center')
    hh += K.tx(xb - 60, y - 40, 120, b_lab, 13, K.G1, 400, align='center')
    L, R_ = [], []
    for lab, a, b in items:
        col = _c(lab, emph, K.G2)
        s += K.ln([(xa, Y(a)), (xb, Y(b))], col, 2.4 if lab in emph else 1.4) + K.dot(xa, Y(a), 4, col) + K.dot(xb, Y(b), 4, col)
        L.append((Y(a), f"{lab}&nbsp;&nbsp;{fmt(a)}{unit}", lab))
        R_.append((Y(b), f"{fmt(b)}{unit}&nbsp;&nbsp;{lab}", lab))
    for side, arr in ((0, sorted(L)), (1, sorted(R_))):
        ys = _spread([a[0] for a in arr], y - 10, y + h + 10, 24)
        for (yy0, t, lab), yy in zip(arr, ys):
            if side == 0:
                hh += K.tx(x, yy - 10, xa - x - 12, t, 13, _tc(lab, emph), 400 if lab in emph else 300, align='right')
            else:
                hh += K.tx(xb + 10, yy - 10, x + w - xb - 10, t, 13, _tc(lab, emph), 400 if lab in emph else 300)
    return hh, s


def small_lines(panels, xlabels, x=80, y=200, w=1400, h=440, cols=3, emph=(), fmt=_nice, unit=''):
    """10. Small multiples of series: 1 panel per unit on identical scales. panels: [(title, [values])]."""
    rows = (len(panels) + cols - 1) // cols
    pw, ph = w / cols, h / rows
    allv = [v for _, vs in panels for v in vs]
    lo, hi = min(allv + [0]), max(allv) * 1.1
    hh = s = ''
    for i, (t, vs) in enumerate(panels):
        px, py = x + (i % cols) * pw, y + (i // cols) * ph
        col = K.A if t in emph else K.G1
        hh += K.tx(px, py, pw - 40, t, 15, col if t in emph else K.INK, 400)
        X = lambda j: px + j * (pw - 110) / (len(vs) - 1)
        Y = _scale(lo, hi, py + ph - 40, py + 34)
        s += K.ln([(px, py + ph - 40), (px + pw - 100, py + ph - 40)], K.G3, 1)
        s += K.ln([(X(j), Y(v)) for j, v in enumerate(vs)], col, 2.2 if t in emph else 1.6) + K.dot(X(len(vs) - 1), Y(vs[-1]), 3.5, col)
        hh += K.tx(X(len(vs) - 1) + 8, Y(vs[-1]) - 10, 80, fmt(vs[-1]) + unit, 13, col, 400)
        hh += K.tx(px - 20, py + ph - 34, 60, str(xlabels[0]), 13, K.G1, align='center', chk=False)
        hh += K.tx(X(len(vs) - 1) - 30, py + ph - 34, 60, str(xlabels[-1]), 13, K.G1, align='center', chk=False)
    return hh, s


def stacked_area(xlabels, layers, x=80, y=200, w=1100, h=440, emph=(), fmt=_nice, unit=''):
    """11. Stacked area: how parts build a growing total; layers in a stable order, labelled at the right end.
    layers: [(name, [values])] bottom first."""
    n = len(xlabels)
    tot = [sum(l[1][i] for l in layers) for i in range(n)]
    X = lambda i: x + i * (w - 200) / (n - 1)
    Y = _scale(0, max(tot) * 1.05, y + h, y)
    hh = s = ''
    base = [0] * n
    tones = [K.G2, K.G3, K.G4, K.G5, K.G3]
    ends = []
    for li, (nm, vs) in enumerate(layers):
        top = [b + v for b, v in zip(base, vs)]
        pts = [(X(i), Y(t)) for i, t in enumerate(top)] + [(X(i), Y(b)) for i, b in reversed(list(enumerate(base)))]
        s += K.poly(pts, K.A if nm in emph else tones[li % len(tones)], K.W, 1.2)
        ends.append(((Y(top[-1]) + Y(base[-1])) / 2, nm, vs[-1]))
        base = top
    ys = _spread([e[0] for e in ends[::-1]], y, y + h, 36)
    for (m, nm, v), yy in zip(ends[::-1], ys):
        hh += K.tx(X(n - 1) + 14, yy - 18, 180, nm, 13, K.A if nm in emph else K.G1, 400)
        hh += K.tx(X(n - 1) + 14, yy - 1, 180, fmt(v) + unit, 15, K.A if nm in emph else K.INK, 400)
    for i, xl in enumerate(xlabels):
        hh += K.tx(X(i) - 40, y + h + 10, 80, str(xl), 13, K.G1, align='center')
    hh += K.tx(X(n - 1) - 120, Y(tot[-1]) - 28, 120, f"Total {fmt(tot[-1])}{unit}", 15, K.INK, 400, align='right')
    s += K.ln([(x, y + h), (X(n - 1), y + h)], K.G2, 1.2)
    return hh, s


# ---------------------------------------------------------------- C. bridges and composition
def stacked_column(cats, segments, x=80, y=200, w=1000, h=420, emph=(), fmt=_nice, unit=''):
    """13. Stacked column: the total and its make-up. segments: [(name, [values per category])] bottom first;
    totals on top, segment labels inside where they fit, the same order in every column, names at the right."""
    tot = [sum(sg[1][j] for sg in segments) for j in range(len(cats))]
    slot = (w - 190) / len(cats)
    bw = slot * 0.6
    Y = _scale(0, max(tot) * 1.04, y + h, y + 30)
    tones = [K.G1, K.G2, K.G3, K.G4]
    hh = s = ''
    for j, c in enumerate(cats):
        cx = x + j * slot + slot / 2
        base = 0
        for i, (nm, vals) in enumerate(segments):
            v = vals[j]
            col = K.A if nm in emph else tones[i % 4]
            y0, y1 = Y(base + v), Y(base)
            s += K.rect(cx - bw / 2, y0, bw, y1 - y0, col) + K.ln([(cx - bw / 2, y0), (cx + bw / 2, y0)], K.W, 1.5)
            if y1 - y0 > 22:
                tcol = K.W if col in (K.A, K.G1, K.G2) else K.INK
                hh += K.tx(cx - bw / 2, (y0 + y1) / 2 - 9, bw, fmt(v), 13, tcol, 400, align='center')
            base += v
        hh += K.tx(cx - slot / 2, Y(tot[j]) - 24, slot, fmt(tot[j]) + unit, 15, K.INK, 400, align='center')
        hh += K.tx(cx - slot / 2, y + h + 10, slot, c, 13, K.G1, align='center')
    lx = x + len(cats) * slot - slot / 2 + bw / 2 + 14
    base = 0
    for i, (nm, vals) in enumerate(segments):
        v = vals[-1]
        hh += K.tx(lx, (Y(base + v) + Y(base)) / 2 - 9, 170, nm, 13, K.A if nm in emph else K.G1, 400)
        base += v
    s += K.ln([(x, y + h), (x + len(cats) * slot, y + h)], K.G2, 1.2)
    return hh, s


def stacked_100(groups, segments, x=80, y=200, w=1100, row_h=54, name_w=220, emph=(), fmt=lambda v: f"{v:.0%}"):
    """14. 100% stacked bar: how the mix differs between groups. segments: [(name, [share per group])] in reading
    order; labels inside; the segment names once above the first bar."""
    bw = w - name_w
    tones = [K.A, K.G2, K.G3, K.G4]
    hh = s = ''
    for gi, g in enumerate(groups):
        yy = y + 40 + gi * row_h
        hh += K.tx(x, yy + 4, name_w - 16, g, 15, K.INK, 400, align='right')
        cx = x + name_w
        tot = sum(sg[1][gi] for sg in segments)
        for i, (nm, vals) in enumerate(segments):
            ww = bw * vals[gi] / tot
            col = (K.A if nm in emph else tones[i % 4]) if emph else tones[i % 4]
            s += K.rect(cx, yy, ww, row_h * 0.62, col) + K.ln([(cx + ww, yy), (cx + ww, yy + row_h * 0.62)], K.W, 2)
            if ww > 40:
                hh += K.tx(cx, yy + row_h * 0.31 - 9, ww, fmt(vals[gi] / tot), 13, K.W if col in (K.A, K.G1, K.G2) else K.INK,
                           400, align='center')
            if gi == 0:
                hh += K.tx(cx, y, max(ww, 60), nm, 13, col if col == K.A else K.G1, 400)
            cx += ww
    return hh, s


def mekko(columns, x=80, y=200, w=1100, h=440, emph=(), fmt=lambda v: f"{v:.0%}", unit='', min_label=0.06):
    """15. Mekko: size and share at once. columns: [(label, size, [(segment, share)])]; width = size, height = share;
    only blocks large enough are labelled; segment names at the right of the last column."""
    tot = sum(c[1] for c in columns)
    tones = [K.G1, K.G2, K.G3, K.G4]
    hh = s = ''
    cx = x
    W = w - 180
    for lab, size, segs in columns:
        cw = W * size / tot
        st = sum(v for _, v in segs)
        yy = y + h
        for i, (sg, v) in enumerate(segs):
            bh = h * v / st
            col = K.A if sg in emph or lab in emph else tones[i % 4]
            s += K.rect(cx, yy - bh, cw, bh, col) + K.ln([(cx, yy - bh), (cx + cw, yy - bh)], K.W, 1.5)
            if v / st >= min_label and cw > 44 and bh > 22:
                hh += K.tx(cx, yy - bh / 2 - 9, cw, fmt(v / st), 13, K.W if col in (K.A, K.G1, K.G2) else K.INK, 400, align='center')
            yy -= bh
        s += K.ln([(cx + cw, y), (cx + cw, y + h)], K.W, 2)
        if cw > 50:
            hh += K.tx(cx, y + h + 10, cw, lab, 13, K.INK, 400, align='center')
            hh += K.tx(cx, y + h + 30, cw, f"{unit}{_nice(size)}", 13, K.G1, align='center')
        cx += cw
    yy = y + h
    lc = columns[-1]
    st = sum(v for _, v in lc[2])
    for i, (sg, v) in enumerate(lc[2]):
        bh = h * v / st
        hh += K.tx(cx + 12, yy - bh / 2 - 9, 168, sg, 13, K.A if sg in emph else K.G1, 400)
        yy -= bh
    return hh, s


def waffle(count, total, x=80, y=200, cols=10, cell=26, label='', emph_label='', rest_label=''):
    """16. Dot grid (waffle): how many out of a whole, 1 dot per item filled row by row; the count printed large."""
    hh = s = ''
    for i in range(total):
        r, c = divmod(i, cols)
        s += K.dot(x + c * cell + cell / 2, y + r * cell + cell / 2, cell * 0.36, K.A if i < count else K.G4)
    rows = (total + cols - 1) // cols
    hh += K.tx(x + cols * cell + 30, y, 300, f"{count} of {total}", 40, K.A)
    hh += K.tx(x + cols * cell + 30, y + 56, 300, label, 15, K.G1)
    kh, ks = K.legend([('dot', K.A, emph_label or 'Counted'), ('dot', K.G4, rest_label or 'Others')], x, y + rows * cell + 16)
    return hh + kh, s + ks


def donut(share, label, x=80, y=200, r=120, width=34):
    """17. Donut: 1 share of a whole, the share printed in the centre, the rest in grey."""
    cx, cy = x + r, y + r
    a = math.radians(-90 + 360 * share)
    large = 1 if share > 0.5 else 0
    x1, y1 = cx + r * math.cos(a), cy + r * math.sin(a)
    rr = r - width
    x2, y2 = cx + rr * math.cos(a), cy + rr * math.sin(a)
    s = f"<circle cx='{cx}' cy='{cy}' r='{r - width / 2}' fill='none' stroke='{K.G4}' stroke-width='{width}'/>"
    s += K.path(f"M{cx},{cy - r} A{r},{r} 0 {large} 1 {x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f} A{rr},{rr} 0 {large} 0 {cx},{cy - rr} Z", fill=K.A)
    hh = K.tx(cx - r, cy - 26, 2 * r, f"{share:.0%}", 36, K.A, 300, align='center')
    hh += K.tx(cx + r + 24, cy - 20, 300, label, 15, K.INK, 400)
    return hh, s


# ---------------------------------------------------------------- D. ranges and distributions
def floating_range(items, x=80, y=200, w=1000, h=420, emph=(), fmt=_nice, unit='', point=None):
    """18. Floating range column: low to high per item; an open high gets a chevron and is footnoted.
    items: [(label, low, high, open_high)]; point: optional {label: value} drawn as a tick (for example a base case)."""
    mx = max(hgh for _, lo, hgh, _ in items)
    mn = min(0, min(lo for _, lo, _, _ in items))
    Y = _scale(mn, mx * 1.1, y + h, y)
    slot = w / len(items)
    bw = slot * 0.42
    hh = s = ''
    for i, (lab, lo, hi_, op) in enumerate(items):
        cx = x + i * slot + slot / 2
        col = _c(lab, emph, K.G2)
        s += K.rect(cx - bw / 2, Y(hi_), bw, Y(lo) - Y(hi_), col)
        if op:
            s += K.ln([(cx - 10, Y(hi_) - 6), (cx, Y(hi_) - 16), (cx + 10, Y(hi_) - 6)], col, 2)
        hh += K.tx(cx - slot / 2, Y(hi_) - (44 if op else 26), slot, fmt(hi_) + unit + ('+' if op else ''), 15, _tc(lab, emph), 400, align='center')
        hh += K.tx(cx - slot / 2, Y(lo) + 4, slot, fmt(lo) + unit, 13, K.G1, align='center')
        if point and lab in point:
            pv = point[lab]
            s += K.ln([(cx - bw / 2 - 6, Y(pv)), (cx + bw / 2 + 6, Y(pv))], K.INK, 2.2)
        hh += K.tx(cx - slot / 2, y + h + 26, slot, lab, 13, K.INK, 400, align='center')
    s += K.ln([(x, y + h + 18), (x + w, y + h + 18)], K.G3, 1)
    return hh, s


def strip(groups, x=80, y=200, w=1000, row_h=70, name_w=220, emph=(), fmt=_nice, unit='', outliers=None):
    """19. Strip: how widely results spread; 1 dot per observation, median marked, named outliers labelled.
    groups: [(label, [values])]; outliers: {group: [(value, name)]}."""
    allv = [v for _, vs in groups for v in vs]
    X = _scale(min(allv), max(allv), x + name_w, x + w - 40)
    hh = s = ''
    for i, (lab, vs) in enumerate(groups):
        yy = y + i * row_h + 20
        hh += K.tx(x, yy - 10, name_w - 16, lab, 15, _tc(lab, emph), 400, align='right')
        s += K.ln([(x + name_w, yy), (x + w - 40, yy)], K.G4, 1)
        for j, v in enumerate(sorted(vs)):
            s += K.dot(X(v), yy + ((j % 3) - 1) * 5, 5, _c(lab, emph, K.G2), op=0.75)
        med = sorted(vs)[len(vs) // 2] if len(vs) % 2 else sum(sorted(vs)[len(vs) // 2 - 1:len(vs) // 2 + 1]) / 2
        s += K.ln([(X(med), yy - 16), (X(med), yy + 16)], K.INK, 2.4)
        hh += K.tx(X(med) - 60, yy - 40, 120, f"Median {fmt(med)}{unit}", 13, K.INK, 400, align='center')
        for v, nm in (outliers or {}).get(lab, []):
            hh += K.tx(X(v) - 70, yy + 14, 140, f"{nm} {fmt(v)}{unit}", 13, K.G1, align='center')
    return hh, s


# ---------------------------------------------------------------- E. relationships
def scatter(items, xlab, ylab, x=120, y=200, w=760, h=500, emph=(), xfmt=_nice, yfmt=_nice, ref=None,
            sizes=None, size_label='', offsets=None, xr=None, yr=None):
    """20 and 21. Scatter (and bubble when sizes are given): how 2 measured quantities relate; key points labelled
    directly; ref = ('x' or 'y', value, label) for a meaningful reference line (target, average, hurdle).
    items: [(label, x, y)]; sizes: {label: value} with bubble area proportional to value and a size key."""
    xs, ys = [a for _, a, _ in items], [b for _, _, b in items]
    x0, x1 = xr or (min(0, min(xs)), max(xs) * 1.12)
    y0, y1 = yr or (min(0, min(ys)), max(ys) * 1.12)
    X, Y = _scale(x0, x1, x, x + w), _scale(y0, y1, y + h, y)
    hh = s = ''
    s += K.ln([(x, y + h), (x + w, y + h)], K.G2, 1.2) + K.ln([(x, y + h), (x, y)], K.G2, 1.2)
    hh += K.tx(x, y + h + 32, w, xlab, 13, K.G1, align='center') + K.tx(x - 60, y - 34, 400, ylab, 13, K.G1)
    for t in _ticks(x0, x1):
        if t > x0:
            hh += K.tx(X(t) - 40, y + h + 8, 80, xfmt(t), 13, K.G1, align='center', chk=False)
    for t in _ticks(y0, y1):
        if t > y0:
            hh += K.tx(x - 80, Y(t) - 9, 70, yfmt(t), 13, K.G1, align='right', chk=False)
    if ref:
        ax, v, lb = ref
        if ax == 'x':
            s += K.ln([(X(v), y), (X(v), y + h)], K.G1, 1, dash='5 4')
            hh += K.tx(X(v) + 6, y, 220, lb, 13, K.G1, 400)
        else:
            s += K.ln([(x, Y(v)), (x + w, Y(v))], K.G1, 1, dash='5 4')
            hh += K.tx(x + w - 220, Y(v) - 22, 220, lb, 13, K.G1, 400, align='right')
    smax = max(sizes.values()) if sizes else 1
    for lab, a, b in items:
        r = 7 if not sizes else radius(sizes[lab], smax, 48)
        s += K.dot(X(a), Y(b), r, _c(lab, emph, K.G2), op=0.85 if sizes else 1)
        if lab in (offsets or {}):
            dx, dy = offsets[lab]
            hh += K.tx(X(a) + dx, Y(b) + dy, 220, lab, 13, _tc(lab, emph), 400)
        elif X(a) + r + 8 + 160 > x + w + 30:
            hh += K.tx(X(a) - r - 8 - 160, Y(b) - 10, 160, lab, 13, _tc(lab, emph), 400, align='right')
        else:
            hh += K.tx(X(a) + r + 8, Y(b) - 10, 160, lab, 13, _tc(lab, emph), 400)
    if sizes:
        kh, ks = size_key(smax, 48, size_label or 'Bubble area shows the size', x, y + h + 40 + 2 * radius(_round1(smax), smax, 48))
        hh += kh
        s += ks
    return hh, s


def measured_2x2(items, xlab, ylab, xsplit, ysplit, names, **kw):
    """22. Measured 2x2: where items fall against 2 justified thresholds. names: (top_left, top_right,
    bottom_left, bottom_right) set in small capitals in the corners; no quadrant fills."""
    x, y, w, h = kw.get('x', 120), kw.get('y', 200), kw.get('w', 760), kw.get('h', 500)
    hh, s = scatter(items, xlab, ylab, **kw)
    xs, ys = [a for _, a, _ in items], [b for _, _, b in items]
    x0, x1 = kw.get('xr') or (min(0, min(xs)), max(xs) * 1.12)
    y0, y1 = kw.get('yr') or (min(0, min(ys)), max(ys) * 1.12)
    X, Y = _scale(x0, x1, x, x + w), _scale(y0, y1, y + h, y)
    s += K.ln([(X(xsplit), y), (X(xsplit), y + h)], K.G2, 1) + K.ln([(x, Y(ysplit)), (x + w, Y(ysplit))], K.G2, 1)
    st = 'letter-spacing:1.2px'
    hh += K.tx(x + 10, y + 4, 260, names[0].upper(), 13, K.G1, 400, extra=st)
    hh += K.tx(x + w - 270, y + 4, 260, names[1].upper(), 13, K.G1, 400, align='right', extra=st)
    hh += K.tx(x + 10, y + h - 26, 260, names[2].upper(), 13, K.G1, 400, extra=st)
    hh += K.tx(x + w - 270, y + h - 26, 260, names[3].upper(), 13, K.G1, 400, align='right', extra=st)
    return hh, s


# ---------------------------------------------------------------- F. economics and drivers
def cost_curve(assets, price, x=80, y=200, w=1100, h=420, emph=(), fmt=_nice, unit='', cap_label='Capacity',
               cost_label='Unit cost', label_min=0.08):
    """23. Cost curve: width = capacity, height = unit cost, sorted low to high; price as a labelled line; assets
    above the price in the accent. assets: [(label, capacity, cost)]."""
    it = sorted(assets, key=lambda t: t[2])
    tot = sum(c for _, c, _ in it)
    mx = max(max(c for *_, c in it), price[0]) * 1.1
    Y = _scale(0, mx, y + h, y)
    hh = s = ''
    cx = x
    for lab, cap, cost in it:
        cw = w * cap / tot
        col = K.A if (cost > price[0] or lab in emph) else K.G3
        s += K.rect(cx, Y(cost), cw, y + h - Y(cost), col) + K.ln([(cx + cw, Y(cost)), (cx + cw, y + h)], K.W, 1.5)
        if cap / tot >= label_min:
            near = abs(Y(cost) - Y(price[0])) < 46 and cost <= price[0]
            ly_ = Y(cost) + 8 if near else Y(cost) - 40
            hh += K.tx(cx, ly_, cw, lab, 13, K.W if (near and col == K.A) else K.INK, 400, align='center')
            hh += K.tx(cx, ly_ + 18, cw, fmt(cost) + unit, 13, K.W if (near and col == K.A) else K.G1, align='center')
        cx += cw
    s += K.ln([(x, Y(price[0])), (x + w, Y(price[0]))], K.INK, 1.6, dash='6 4')
    hh += K.tx(x + 8, Y(price[0]) - 24, 360, f"{price[1]} {fmt(price[0])}{unit}", 15, K.INK, 400)
    s += K.ln([(x, y + h), (x + w, y + h)], K.G2, 1.2)
    hh += K.tx(x, y + h + 10, w, f"{cap_label}, cumulative, sorted by {cost_label.lower()}", 13, K.G1, align='center')
    return hh, s


def driver_tree(root, x=80, y=200, w=1300, h=520, col_w=250, fmt=_nice, emph=()):
    """24. Driver tree: root on the left, straight right-angle connectors, values at every node.
    root: (label, value_text, [children]) recursively; leaves carry their value or range."""
    leaves = []
    def count(n):
        return 1 if not n[2] else sum(count(c) for c in n[2])
    depth = lambda n: 1 if not n[2] else 1 + max(depth(c) for c in n[2])
    D = depth(root)
    gap = (w - col_w) / max(D - 1, 1)
    total = count(root)
    rh = h / total
    hh = s = ''
    def place(n, lvl, top):
        nonlocal hh, s
        k = count(n)
        cy = top + k * rh / 2
        nx = x + lvl * gap
        col = K.A if n[0] in emph else K.INK
        hh += K.tx(nx, cy - 22, col_w - 30, n[0], 15, col, 400)
        hh += K.tx(nx, cy - 1, col_w - 30, n[1], 15, K.A if n[0] in emph else K.G1, 400 if n[0] in emph else 300)
        s += K.ln([(nx, cy + 22), (nx + col_w - 40, cy + 22)], K.A if n[0] in emph else K.G3, 1.2)
        if n[2]:
            t = top
            ex = nx + col_w - 40
            mid = ex + (gap - col_w + 40) / 2
            for c in n[2]:
                kc = count(c)
                ccy = t + kc * rh / 2
                s += K.ln([(ex, cy + 22), (mid, cy + 22), (mid, ccy + 22), (nx + gap, ccy + 22)], K.G2, 1.2)
                place(c, lvl + 1, t)
                t += kc * rh
    place(root, 0, y)
    return hh, s


def variance(periods, actual, budget, x=80, y=200, w=1100, h=440, fmt=_nice, unit='', higher_is_better=True,
             cumulative=True, fav='Favourable', unfav='Unfavourable'):
    """25. Variance chart: actual against budget by period, actual first; below, each period's variance in 2
    colours (favourable accent, unfavourable grey hatched), explained once in the key; cumulative variance at the end."""
    n = len(periods)
    mx = max(max(actual), max(budget))
    top_h = h * 0.6
    slot = (w - 140) / n
    bw = slot * 0.3
    Y = _scale(0, mx * 1.1, y + top_h, y)
    var = [(a - b) * (1 if higher_is_better else -1) for a, b in zip(actual, budget)]
    vm = max(abs(v) for v in var) or 1
    vy0 = y + top_h + 64 + (h - top_h - 90) / 2
    VY = lambda v: vy0 - v / vm * (h - top_h - 110) / 2
    hh = s = ''
    for i, p in enumerate(periods):
        cx = x + i * slot + slot / 2
        s += K.rect(cx - bw - 2, Y(actual[i]), bw, Y(0) - Y(actual[i]), K.G1) + K.rect(cx + 2, Y(budget[i]), bw, Y(0) - Y(budget[i]), K.G4)
        v = var[i]
        if v >= 0:
            s += K.rect(cx - bw / 2, VY(v), bw, vy0 - VY(v), K.A)
        else:
            s += K.rect(cx - bw / 2, vy0, bw, VY(v) - vy0, 'url(#hg)', stroke=K.G2, sw=1)
        hh += K.tx(cx - slot / 2, (VY(v) - 22) if v >= 0 else (VY(v) + 4), slot, ('+' if v > 0 else '') + fmt(v) + unit, 13,
                   K.A if v >= 0 else K.G1, 400, align='center')
        hh += K.tx(cx - slot / 2, Y(0) + 6, slot, str(p), 13, K.G1, align='center')
    s += K.ln([(x, Y(0)), (x + n * slot, Y(0))], K.G2, 1.2) + K.ln([(x, vy0), (x + n * slot, vy0)], K.G2, 1)
    if cumulative:
        cv = sum(var)
        hh += K.tx(x + n * slot + 20, vy0 - 40, 140, 'Cumulative', 13, K.G1, 400)
        hh += K.tx(x + n * slot + 20, vy0 - 20, 140, ('+' if cv > 0 else '') + fmt(cv) + unit, 17, K.A if cv >= 0 else K.INK, 400)
    kh, ks = K.legend([('sq', K.G1, 'Actual'), ('sq', K.G4, 'Budget'), ('sq', K.A, fav), ('hatchg', K.G2, unfav)], x, y + h + 10)
    return hh + kh, s + ks


# ---------------------------------------------------------------- G. flows and geography
def flow_columns(columns, x=80, y=200, w=1100, h=440, emph=(), fmt=_nice, unit='', bw=110):
    """26. Flow columns: where a measured volume goes, as 2 or 3 stacked columns with straight connectors between
    segments of the same name; values inside; never a curved band. columns: [(title, [(segment, value)])]; every
    column must total the same (asserted)."""
    tots = [sum(v for _, v in segs) for _, segs in columns]
    assert max(tots) - min(tots) < 0.6, f'flows do not conserve: {tots}'
    k = h / tots[0]
    gapx = (w - bw * len(columns)) / (len(columns) - 1)
    tones = [K.G1, K.G2, K.G3, K.G4, K.G2, K.G3]
    pos = []
    hh = s = ''
    for ci, (t, segs) in enumerate(columns):
        cx = x + ci * (bw + gapx)
        hh += K.tx(cx - 40, y - 34, bw + 80, t, 15, K.INK, 400, align='center')
        top = y
        p = {}
        for i, (sg, v) in enumerate(segs):
            bh = v * k
            col = K.A if sg in emph else tones[i % 6]
            s += K.rect(cx, top, bw, bh, col) + K.ln([(cx, top + bh), (cx + bw, top + bh)], K.W, 2)
            if bh > 24:
                hh += K.tx(cx, top + bh / 2 - 9, bw, fmt(v) + unit, 13, K.W if col in (K.A, K.G1, K.G2) else K.INK, 400, align='center')
            p[sg] = (cx, top, bh)
            if ci == len(columns) - 1 or ci == 0:
                lx = cx + bw + 10 if ci == len(columns) - 1 else cx - 190
                hh += K.tx(lx, top + bh / 2 - 9, 180, sg, 13, K.A if sg in emph else K.G1, 400, align='left' if ci else 'right')
            top += bh
        pos.append(p)
    for a, b in zip(pos, pos[1:]):
        for sg in a:
            if sg in b:
                ax, at, ah = a[sg]
                bx, bt, bh = b[sg]
                col = K.A if sg in emph else K.G3
                s += K.ln([(ax + bw, at), (bx, bt)], col, 1) + K.ln([(ax + bw, at + ah), (bx, bt + bh)], col, 1)
    return hh, s


def share_shift(views, x=80, y=200, w=1000, h=440, emph=(), fmt=lambda v: f"{v:.0%}", bw=130):
    """27. Share-shift columns: the same groups split differently across 2 or 3 views (100% each), with straight
    connectors between the views. views: [(title, [(group, share)])] with the same groups in the same order."""
    cols = [(t, [(g, v / sum(vv for _, vv in gs)) for g, v in gs]) for t, gs in views]
    return _shift(cols, x, y, w, h, emph, fmt, bw)


def _shift(cols, x, y, w, h, emph, fmt, bw):
    gapx = (w - bw * len(cols)) / (len(cols) - 1)
    tones = [K.A, K.G3, K.G2, K.G4]
    hh = s = ''
    prev = None
    for ci, (t, gs) in enumerate(cols):
        cx = x + ci * (bw + gapx)
        tw = bw + min(80, gapx - 16)
        hh += K.tx(cx - (tw - bw) / 2, y - 34, tw, t, 15, K.INK, 400, align='center')
        top = y
        cur = {}
        for i, (g, v) in enumerate(gs):
            bh = v * h
            col = (K.A if g in emph else K.G3) if emph else tones[i % 4]
            s += K.rect(cx, top, bw, bh, col) + K.ln([(cx, top + bh), (cx + bw, top + bh)], K.W, 2)
            if bh > 24:
                hh += K.tx(cx, top + bh / 2 - 9, bw, fmt(v), 15, K.W if col in (K.A, K.G1, K.G2) else K.INK, 400, align='center')
            cur[g] = (cx, top, bh)
            if ci == len(cols) - 1:
                hh += K.tx(cx + bw + 10, top + bh / 2 - 9, 180, g, 13, col if col == K.A else K.G1, 400)
            top += bh
        if prev:
            for g in cur:
                ax, at, ah = prev[g]
                bx, bt, bh2 = cur[g]
                s += K.ln([(ax + bw, at + ah), (bx, bt + bh2)], K.G2, 1)
        prev = cur
    return hh, s


def tile_map(tiles, x=80, y=200, tile=46, gap=4, shades=5, fmt=_nice, unit='', low='Low', high='High', priority_label='Priority'):
    """28. Tile map: where something concentrates across many small units of similar size; equal tiles in 5 shades
    of 1 grey ramp plus the accent for priority tiles; a low-to-high key. tiles: [(code, row, col, value, priority)]."""
    vs = [t[3] for t in tiles]
    lo, hi = min(vs), max(vs)
    ramp = [K.G5, K.G4, K.G3, K.G2, K.G1]
    hh = s = ''
    mr = 0
    for code, r, c, v, pr in tiles:
        k = min(shades - 1, int((v - lo) / (hi - lo + 1e-9) * shades))
        col = K.A if pr else ramp[k]
        tx_, ty_ = x + c * (tile + gap), y + r * (tile + gap)
        s += K.rect(tx_, ty_, tile, tile, col)
        hh += K.tx(tx_, ty_ + tile / 2 - 9, tile, code, 13, K.W if (pr or k >= 3) else K.INK, 400, align='center', chk=False)
        mr = max(mr, r)
    ky = y + (mr + 1) * (tile + gap) + 20
    for i, col in enumerate(ramp):
        s += K.rect(x + 60 + i * 30, ky + 2, 28, 14, col)
    hh += K.tx(x, ky, 56, low, 13, K.G1) + K.tx(x + 60 + 5 * 30 + 8, ky, 60, high, 13, K.G1)
    s += K.rect(x + 280, ky + 2, 28, 14, K.A)
    hh += K.tx(x + 314, ky, 160, priority_label, 13, K.G1)
    return hh, s


# ---------------------------------------------------------------- H. plans and timing
def gantt(activities, start, end, milestones=(), x=80, y=200, w=1300, row_h=40, name_w=300, emph=(), ticks=None):
    """29. Gantt with milestones: activity names in a left column, bars on 1 time axis, milestones as diamonds in
    their own row, no vertical lines through the chart. activities: [(name, start, end)]; dates as decimal years or
    period numbers; milestones: [(name, date)]; ticks: [(value, label)] for the axis."""
    X = _scale(start, end, x + name_w, x + w)
    hh = s = ''
    for v, lb in (ticks or [(t, str(t)) for t in range(int(start), int(end) + 1)]):
        hh += K.tx(X(v) - 40, y - 30, 80, lb, 13, K.G1, align='center')
    s += K.ln([(x + name_w, y - 6), (x + w, y - 6)], K.G3, 1)
    for i, (nm, a, b) in enumerate(activities):
        yy = y + i * row_h + 6
        hh += K.tx(x, yy, name_w - 20, nm, 15, _tc(nm, emph), 400 if nm in emph else 300)
        s += K.rect(X(a), yy + 2, max(X(b) - X(a), 3), row_h * 0.5, _c(nm, emph, K.G2))
    if milestones:
        my = y + len(activities) * row_h + 24
        hh += K.tx(x, my - 8, name_w - 20, 'Milestones', 15, K.INK, 400)
        last = -1e9
        for k_, (nm, d) in enumerate(milestones):
            mx_ = X(d)
            s += K.poly([(mx_, my - 9), (mx_ + 9, my), (mx_, my + 9), (mx_ - 9, my)], K.A)
            off = 16 if mx_ - last > 150 or k_ % 2 == 0 else 38
            hh += K.tx(mx_ - 75, my + off, 150, nm, 13, K.G1, align='center')
            last = mx_
    return hh, s


def value_build(xlabels, layers, activities, start, end, x=80, y=190, w=1300, h=560, name_w=300, emph=(), fmt=_nice, unit=''):
    """30. Value build with plan: stacked value on top, the plan's Gantt below, 1 shared time axis. xlabels must be
    the integer periods from start to end; layers as in stacked_area; activities as in gantt."""
    top_h = h * 0.55
    h1, s1 = stacked_area(xlabels, layers, x=x + name_w, y=y, w=w - name_w + 200, h=top_h, emph=emph, fmt=fmt, unit=unit)
    h2, s2 = gantt(activities, start, end, x=x, y=y + top_h + 70, w=w, name_w=name_w, emph=emph,
                   ticks=[(t, '') for t in range(int(start), int(end) + 1)])
    return h1 + h2, s1 + s2


# ---------------------------------------------------------------- I. qualitative comparison
def _harvey(cx, cy, r, level, col):
    s = f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='none' stroke='{col}' stroke-width='1.5'/>"
    if level >= 4:
        return s + K.dot(cx, cy, r, col)
    if level > 0:
        a = math.radians(-90 + 90 * level)
        x1, y1 = cx + r * math.cos(a), cy + r * math.sin(a)
        s += K.path(f"M{cx},{cy} L{cx},{cy - r} A{r},{r} 0 {1 if level > 2 else 0} 1 {x1:.1f},{y1:.1f} Z", fill=col)
    return s


def capability_matrix(rows, x=80, y=210, w=1200, row_h=54, name_w=380, levels=('None', 'Basic', 'Developing', 'Strong', 'Leading'),
                      today='Today', target='Target', gap_label='Gap', emph=()):
    """31. Capability matrix: Harvey balls (0 to 4) for today and target on a defined scale, the gap as a bar.
    rows: [(capability, today_level, target_level)]."""
    cT, cG, cB = x + name_w + 60, x + name_w + 180, x + name_w + 300
    hh = s = ''
    for t, cx in ((today, cT), (target, cG)):
        hh += K.tx(cx - 60, y - 34, 120, t, 13, K.G1, 400, align='center')
    hh += K.tx(cB, y - 34, 200, gap_label, 13, K.G1, 400)
    for i, (nm, a, b) in enumerate(rows):
        yy = y + i * row_h + 10
        big = (b - a) >= 2
        hh += K.tx(x, yy - 10, name_w, nm, 15, K.A if (nm in emph or big) else K.INK, 400)
        s += _harvey(cT, yy, 12, a, K.G1) + _harvey(cG, yy, 12, b, K.G1)
        if b > a:
            s += K.rect(cB, yy - 7, 60 * (b - a), 14, K.A if big else K.G3)
        s += K.ln([(x, yy + row_h / 2), (cB + 260, yy + row_h / 2)], K.G5, 1)
    kh = ks = ''
    for i, lv in enumerate(levels):
        ks += _harvey(x + 10 + i * 150, y + len(rows) * row_h + 30, 9, i, K.G1)
        kh += K.tx(x + 26 + i * 150, y + len(rows) * row_h + 21, 120, lv, 13, K.G1)
    return hh + kh, s + ks


def from_to(rows, x=80, y=210, w=1440, row_h=96, from_label='From', to_label='To', ev_label='Evidence'):
    """32. From-to table: what changes between the old and the new model; 'from' in grey, 'to' in the accent,
    evidence on the right, a line icon per row; no table grid. rows: [(dimension, from, to, evidence, icon)]."""
    c1, c2, c3, c4 = x + 70, x + 330, x + 760, x + 1130
    hh = s = ''
    for t, cx in ((from_label, c2), (to_label, c3), (ev_label, c4)):
        hh += K.tx(cx, y - 34, 300, t.upper(), 13, K.G1, 400, extra='letter-spacing:1.2px')
    for i, (dim, fr, to, ev, ic) in enumerate(rows):
        yy = y + i * row_h
        s += K.ti(ic, x, yy, 50, K.A)
        hh += K.tx(c1, yy + 4, 240, dim, 15, K.INK, 400)
        hh += K.tx(c2, yy + 4, 380, fr, 15, K.G1)
        s += K.ln([(c3 - 50, yy + 16), (c3 - 18, yy + 16)], K.A, 1.6, marker='aa')
        hh += K.tx(c3, yy + 4, 340, to, 15, K.A, 400)
        hh += K.tx(c4, yy + 4, 300, ev, 13, K.G1)
        if i < len(rows) - 1:
            s += K.ln([(c1, yy + row_h - 14), (x + w, yy + row_h - 14)], K.G4, 1)
    return hh, s


def micro_exhibits(items, x=80, y=200, w=700, row_h=130):
    """33. Summary micro-exhibits: the deck's headline numbers, each beside a tiny exhibit drawn to scale; no boxes.
    items: [(figure, text, kind, data)] with kind 'share' (data = share 0 to 1), 'gap' (data = (a, b)),
    'range' (data = (low, high, point)) or 'gauge' (data = share)."""
    hh = s = ''
    for i, (fig, text, kind, d) in enumerate(items):
        yy = y + i * row_h
        ex = x
        if kind == 'share':
            s += K.rect(ex, yy, 70, 70, K.G4) + K.rect(ex, yy + 70 * (1 - d), 70, 70 * d, K.A)
        elif kind == 'gap':
            a, b = d
            m = max(a, b)
            s += K.rect(ex, yy + 6, 90 * a / m, 22, K.G2) + K.rect(ex, yy + 40, 90 * b / m, 22, K.A)
        elif kind == 'range':
            lo, hi_, p = d
            s += K.ln([(ex, yy + 35), (ex + 90, yy + 35)], K.G3, 6, cap='round')
            s += K.dot(ex + 90 * (p - lo) / (hi_ - lo), yy + 35, 8, K.A)
        elif kind == 'gauge':
            s += K.rect(ex + 20, yy, 30, 70, 'none', rx=4, stroke=K.G2, sw=1.4) + K.rect(ex + 22, yy + 2 + 66 * (1 - d), 26, 66 * d, K.A)
        hh += K.tx(x + 120, yy - 6, 300, fig, 34, K.A, 300)
        hh += K.tx(x + 120, yy + 42, w - 120, text, 15, K.G1)
        if i < len(items) - 1:
            s += K.ln([(x, yy + row_h - 22), (x + w, yy + row_h - 22)], K.G4, 1)
    return hh, s


# ---------------------------------------------------------------- J. forms that passed executive review
def _vessel(kind, x, y, w, h):
    """Outline path of a container drawn from the subject: 'vial', 'hopper' or 'rect'."""
    if kind == 'vial':
        return (f"M{x + w * 0.3},{y} L{x + w * 0.3},{y + h * 0.12} L{x},{y + h * 0.22} L{x},{y + h - 8} "
                f"Q{x},{y + h} {x + 8},{y + h} L{x + w - 8},{y + h} Q{x + w},{y + h} {x + w},{y + h - 8} "
                f"L{x + w},{y + h * 0.22} L{x + w * 0.7},{y + h * 0.12} L{x + w * 0.7},{y}")
    if kind == 'hopper':
        return f"M{x},{y} L{x + w},{y} L{x + w},{y + h * 0.6} L{x + w * 0.62},{y + h} L{x + w * 0.38},{y + h} L{x},{y + h * 0.6} Z"
    return f"M{x},{y} L{x + w},{y} L{x + w},{y + h} L{x},{y + h} Z"


def fill_gauge(groups, kind='vial', x=80, y=230, w=1000, h=380, emph=(), fmt=lambda v: f"{v:.0%}", filled='Met', empty='Unmet'):
    """34. Fill gauge: how much of a need is met, group by group; 1 container per group drawn as the object the
    business handles, filled to the share (clipped to the vessel), the value at the fill line. groups: [(label, share)]."""
    slot = w / len(groups)
    cw = min(110, slot * 0.5)
    hh = s = ''
    for i, (lab, v) in enumerate(groups):
        cx = x + i * slot + (slot - cw) / 2
        d = _vessel(kind, cx, y, cw, h)
        cid = f"clip{abs(hash((lab, i))) % 10 ** 6}"
        fy = y + h * (1 - v)
        col = K.A if (lab in emph or not emph) else K.G2
        s += f"<clipPath id='{cid}'><path d='{d}'/></clipPath>"
        s += f"<rect x='{cx - 2}' y='{fy:.1f}' width='{cw + 4}' height='{h - (fy - y) + 2:.1f}' fill='{col}' clip-path='url(#{cid})'/>"
        s += K.path(d, K.G1, 1.6)
        s += K.ln([(cx - 8, fy), (cx + cw + 8, fy)], K.INK, 1.2)
        hh += K.tx(cx, fy + 6 if v > 0.15 else fy - 28, cw, fmt(v), 17, (K.W if v > 0.15 else col), 400, align='center')
        hh += K.tx(cx - (slot - cw) / 2, y + h + 12, slot, lab, 13, K.INK, 400, align='center')
    kh, ks = K.legend([('sq', K.A, filled), ('sq', K.W, empty)], x, y + h + 50)
    return hh + kh, s + ks


def arrow_plot(rows, zones, lo, hi, x=80, y=230, w=1200, row_h=56, name_w=260, emph=(), fmt=_nice, unit=''):
    """35. Arrow plot on an index axis: which way each row moved on a scale whose zones carry meaning.
    rows: [(label, start, end)]; zones: [(from, to, name)] labelled along the axis."""
    X = _scale(lo, hi, x + name_w, x + w - 60)
    hh = s = ''
    for i, (z0, z1, nm) in enumerate(zones):
        s += K.rect(X(z0), y - 40, X(z1) - X(z0), 8, [K.G4, K.G5][i % 2])
        hh += K.tx(X(z0), y - 66, X(z1) - X(z0), nm, 13, K.G1, 400, align='center')
    for i, (lab, a, b) in enumerate(rows):
        yy = y + i * row_h + 10
        col = _c(lab, emph, K.G1)
        hh += K.tx(x, yy - 10, name_w - 20, lab, 15, _tc(lab, emph), 400, align='right')
        s += K.ln([(X(a), yy), (X(b) - (6 if b > a else -6), yy)], col, 2.2, marker='aa' if lab in emph else 'ag')
        s += K.dot(X(a), yy, 4, col)
        left, right = (a, b) if a < b else (b, a)
        hh += K.tx(X(left) - 76, yy - 9, 68, fmt(left) + unit, 13, K.G1, align='right')
        hh += K.tx(X(right) + 10, yy - 9, 68, fmt(right) + unit, 13, _tc(lab, emph), 400)
    return hh, s


def zoom_bars(total, parts, focus, x=80, y=220, w=1000, h=420, fmt=_nice, unit=''):
    """36. Zoom bars: a small slice of a large total is the part that matters. total: (label, value);
    parts: [(label, value)] that make up the total, top first; focus: the label of the part magnified on the right,
    whose own split is parts of focus given as [(label, value)] in the dict form {focus: [...]}."""
    tl, tv = total
    fparts = focus[1]
    fl = focus[0]
    bw = 140
    k = h / tv
    hh = s = ''
    top = y
    fy0 = fy1 = None
    for lab, v in parts:
        bh = v * k
        col = K.A if lab == fl else K.G3
        s += K.rect(x, top, bw, bh, col) + K.ln([(x, top + bh), (x + bw, top + bh)], K.W, 1.5)
        if bh > 22:
            hh += K.tx(x + bw + 10, top + bh / 2 - 9, 220, f"{lab} {fmt(v)}{unit}", 13, K.A if lab == fl else K.G1, 400, extra=SOLID + ';width:fit-content')
        if lab == fl:
            fy0, fy1 = top, top + bh
        top += bh
    hh += K.tx(x - 30, y - 30, bw + 60, f"{tl} {fmt(tv)}{unit}", 15, K.INK, 400, align='center')
    zx = x + w - bw - 220
    fv = sum(v for _, v in fparts)
    kz = h / fv
    top = y
    for i, (lab, v) in enumerate(fparts):
        bh = v * kz
        s += K.rect(zx, top, bw, bh, [K.A, K.A2, K.A3, K.A4][i % 4]) + K.ln([(zx, top + bh), (zx + bw, top + bh)], K.W, 1.5)
        hh += K.tx(zx + bw + 12, top + bh / 2 - 10, 220, f"{lab} {fmt(v)}{unit}", 15, K.INK, 400)
        top += bh
    hh += K.tx(zx - 30, y - 30, bw + 60, f"{fl} {fmt(fv)}{unit}", 15, K.A, 400, align='center')
    s += K.ln([(x + bw, fy0), (zx, y)], K.G2, 1) + K.ln([(x + bw, fy1), (zx, y + h)], K.G2, 1)
    return hh, s


def nested_circles(values, x=80, y=200, h=440, emph=(), fmt=_nice, unit='', key=None):
    """37. Nested area circles: circle area (never radius) proportional to value, all circles sharing a bottom point,
    values beside each. values: [(label, value)] largest first."""
    it = sorted(values, key=lambda t: -t[1])
    rmax = h / 2
    vmax = it[0][1]
    cx, by = x + rmax, y + h
    tones = [K.G4, K.G3, K.G2, K.A]
    hh = s = ''
    for i, (lab, v) in enumerate(it):
        r = rmax * (v / vmax) ** 0.5
        col = K.A if lab in emph else tones[min(i, 2)]
        s += K.dot(cx, by - r, r, col, stroke=K.W, sw=2)
        ty = by - 2 * r
        s += K.ln([(cx, ty), (cx + rmax + 30, ty)], K.G3, 1)
        hh += K.tx(cx + rmax + 38, ty - 11, 190, f"{lab}&nbsp;&nbsp;<b>{fmt(v)}{unit}</b>", 15, K.A if lab in emph else K.INK, extra=SOLID + ';width:fit-content')
    return hh, s


def pareto(items, x=80, y=200, w=1100, h=420, cutoff=0.8, fmt=_nice, unit='', cut_label='80% of the total'):
    """38. Pareto with running total: ranked columns plus a cumulative line on a 0 to 100% scale; the items up to the
    cut-off in the accent. items: [(label, value)]."""
    it = sorted(items, key=lambda t: -t[1])
    tot = sum(v for _, v in it)
    n = len(it)
    slot = (w - 80) / n
    Y = _scale(0, it[0][1] * 1.1, y + h, y)
    P = _scale(0, 1, y + h, y)
    hh = s = ''
    cum = 0
    pts = []
    cut_i = None
    for i, (lab, v) in enumerate(it):
        cx = x + i * slot + slot / 2
        before = cum / tot
        cum += v
        inside = before < cutoff
        if not inside and cut_i is None:
            cut_i = i
        s += K.rect(cx - slot * 0.32, Y(v), slot * 0.64, y + h - Y(v), K.A if inside else K.G3)
        pts.append((cx, P(cum / tot)))
        hh += K.tx(cx - slot / 2, y + h + 8, slot, lab, 13, K.G1, align='center')
    s += K.ln(pts, K.INK, 1.6) + ''.join(K.dot(px, py, 3, K.INK) for px, py in pts)
    s += K.ln([(x, P(cutoff)), (x + n * slot, P(cutoff))], K.G2, 1, dash='4 4')
    k_ = cut_i or n
    hh += K.tx(x + n * slot - 380, P(cutoff) + 8, 380, f"{k_} of {n} items make {cut_label}", 15, K.A, 400, align='right')
    hh += K.tx(x + n * slot + 8, P(1) - 10, 70, '100%', 13, K.G1)
    s += K.ln([(x, y + h), (x + n * slot, y + h)], K.G2, 1.2)
    return hh, s


def projection_band(xlabels, layers, boundary, x=80, y=200, w=1100, h=420, fmt=_nice, unit='', growth=None,
                    actual_label='Actual', proj_label='Projection'):
    """39. Projection band: an actual series extended by a projection in hatched tones of the same layers, the
    boundary labelled, the growth rate on the band. layers as in stacked_area; boundary: index of the first projected period."""
    h1, s1 = stacked_area(xlabels, layers, x=x, y=y, w=w, h=h, fmt=fmt, unit=unit)
    n = len(xlabels)
    X = lambda i: x + i * (w - 200) / (n - 1)
    bx = (X(boundary - 1) + X(boundary)) / 2
    s1 += f"<rect x='{bx:.1f}' y='{y}' width='{X(n - 1) - bx:.1f}' height='{h}' fill='url(#hg)' fill-opacity='0.55'/>"
    s1 += K.ln([(bx, y - 10), (bx, y + h)], K.INK, 1.2, dash='4 3')
    h1 += K.tx(bx - 210, y - 34, 200, actual_label, 13, K.G1, 400, align='right') + K.tx(bx + 10, y - 34, 200, proj_label, 13, K.G1, 400)
    if growth:
        h1 += K.tx(bx + 20, y + 10, 300, growth, 15, K.A, 400)
    return h1, s1


def link_diagram(left, right, links, x=120, y=220, w=1000, row_h=44, left_title='Problems', right_title='Responses'):
    """40. Link diagram: how far a set of responses covers a set of problems; straight lines; a count at each end;
    unanswered items in the accent. links: [(left_index, right_index)]."""
    lx, rx = x + 300, x + w - 300
    hh = s = ''
    hh += K.tx(x, y - 40, 290, left_title.upper(), 13, K.G1, 400, align='right', extra='letter-spacing:1.2px')
    hh += K.tx(rx + 10, y - 40, 290, right_title.upper(), 13, K.G1, 400, extra='letter-spacing:1.2px')
    lc = [sum(1 for a, _ in links if a == i) for i in range(len(left))]
    rc = [sum(1 for _, b in links if b == j) for j in range(len(right))]
    ly = lambda i: y + i * row_h + 10
    ry = lambda j: y + j * row_h * (len(left) / max(len(right), 1)) + 10
    for a, b in links:
        s += K.ln([(lx, ly(a)), (rx, ry(b))], K.G3, 1.2)
    for i, t in enumerate(left):
        un = lc[i] == 0
        hh += K.tx(x, ly(i) - 10, 260, t, 15, K.A if un else K.INK, 400 if un else 300, align='right')
        hh += K.tx(x + 266, ly(i) - 10, 28, str(lc[i]), 13, K.A if un else K.G1, 400, align='right')
        s += K.dot(lx, ly(i), 4.5, K.A if un else K.G1)
    for j, t in enumerate(right):
        hh += K.tx(rx + 34, ry(j) - 10, 260, t, 15, K.INK)
        hh += K.tx(rx + 8, ry(j) - 10, 24, str(rc[j]), 13, K.G1, 400)
        s += K.dot(rx, ry(j), 4.5, K.G1)
    return hh, s


def evidence_shelf(refs, grades, x=80, y=260, w=1200, h=300, gap=3):
    """41. Evidence shelf: each reference a spine on a shelf, ordered and shaded by grade, counts per grade and a key.
    refs: [(label, grade)]; grades: [grade names] best first (the first takes the accent)."""
    order = {g: i for i, g in enumerate(grades)}
    it = sorted(refs, key=lambda r: order[r[1]])
    sw = (w - gap * len(it)) / len(it)
    tones = [K.A, K.A3, K.G3, K.G4, K.G5]
    hh = s = ''
    for i, (lab, g) in enumerate(it):
        sx = x + i * (sw + gap)
        sh = h * (0.78 + 0.22 * ((i * 37) % 10) / 10)
        s += K.rect(sx, y + h - sh, sw, sh, tones[order[g] % 5])
    s += K.rect(x - 10, y + h, w + 20, 6, K.G1)
    cx = x
    for i, g in enumerate(grades):
        c = sum(1 for _, gg in refs if gg == g)
        if not c:
            continue
        ww = c * (sw + gap)
        hh += K.tx(cx, y + h + 14, max(ww, 80), f"{g} {c}", 13, K.A if i == 0 else K.G1, 400, align='center' if ww >= 80 else 'left')
        cx += ww
    return hh, s


def unit_map(statuses, legend, x=80, y=220, cell=22, shape='wafer', cols=None):
    """42. Unit map: the status of every item at once, 1 cell per item inside a shape from the subject (a wafer
    or a plain grid); cells shaded by status; counts per status in the key. statuses: [status per item];
    legend: [(status, colour)]."""
    n = len(statuses)
    col_of = dict(legend)
    hh = s = ''
    if shape == 'wafer':
        side = int(math.ceil(math.sqrt(n * 4 / math.pi))) + 1
        R = side * cell / 2
        cx, cy = x + R, y + R
        s += f"<circle cx='{cx}' cy='{cy}' r='{R + 6}' fill='{K.G5}' stroke='{K.G2}' stroke-width='1.2'/>"
        cells = [(cx - R + c * cell, cy - R + r * cell) for r in range(side) for c in range(side)
                 if (cx - R + c * cell + cell / 2 - cx) ** 2 + (cy - R + r * cell + cell / 2 - cy) ** 2 <= (R - cell * 0.4) ** 2]
        kx, ky = x + 2 * R + 60, y + 20
    else:
        cols = cols or int(math.ceil(math.sqrt(n)))
        cells = [(x + (i % cols) * cell, y + (i // cols) * cell) for i in range(n)]
        kx, ky = x + cols * cell + 60, y + 20
    for (px, py), st in zip(cells, statuses):
        s += K.rect(px + 1, py + 1, cell - 2, cell - 2, col_of[st])
    for i, (st, c) in enumerate(legend):
        cnt = statuses.count(st)
        s += K.rect(kx, ky + i * 44 + 4, 16, 16, c)
        hh += K.tx(kx + 28, ky + i * 44, 360, f"{st}&nbsp;&nbsp;<b>{cnt}</b>", 15, K.INK)
    return hh, s


def iso_share_rays(points, shares, xlab, ylab, x=140, y=200, w=760, h=500, emph=(), fmt=_nice, offsets=None):
    """43. Iso-share rays: whether a player gained or lost share against its market; scatter of market (x) against
    player (y) with rays of constant share; a point above a ray holds a higher share. points: [(label, market, player)]."""
    xm = max(p[1] for p in points) * 1.15
    ym = max(max(p[2] for p in points) * 1.15, max(shares) * xm * 0.2)
    X, Y = _scale(0, xm, x, x + w), _scale(0, ym, y + h, y)
    hh = s = ''
    s += K.ln([(x, y + h), (x + w, y + h)], K.G2, 1.2) + K.ln([(x, y + h), (x, y)], K.G2, 1.2)
    ends = []
    for sh in shares:
        ex = min(xm, ym / sh)
        s += K.ln([(X(0), Y(0)), (X(ex), Y(ex * sh))], K.G3, 1, dash='4 4')
        ends.append((Y(ex * sh), sh, X(ex)))
    ends.sort()
    ly = _spread([e[0] for e in ends], y, y + h, 22)
    for (ey, sh, ex_), yy in zip(ends, ly):
        hh += K.tx(min(ex_ + 8, 1470), yy - 9, 74, f"{sh:.0%} share", 13, K.G1, extra=SOLID)
    for lab, m, p in points:
        col = _c(lab, emph, K.G1)
        s += K.dot(X(m), Y(p), 7, col)
        dx, dy = (offsets or {}).get(lab, (12, -10) if X(m) + 150 < x + w else (-162, -10))
        hh += K.tx(X(m) + dx, Y(p) + dy, 150, f"{lab} {p / m:.0%}", 13, _tc(lab, emph), 400, align='left' if dx > 0 else 'right', extra=SOLID + ';width:fit-content')
    hh += K.tx(x, y + h + 14, w, xlab, 13, K.G1, align='center') + K.tx(x - 60, y - 40, 300, ylab, 13, K.G1)
    return hh, s


def log_ladder(items, x=80, y=200, w=900, h=480, emph=(), fmt=_nice, unit='', note='Logarithmic scale'):
    """44. Log-scale ladder: amounts spanning several orders of magnitude as labelled rungs on 1 log axis, decades
    marked lightly, a note that the scale is logarithmic. items: [(label, value)]."""
    vs = [v for _, v in items]
    lo, hi = math.floor(math.log10(min(vs))), math.ceil(math.log10(max(vs)))
    Y = _scale(lo, hi, y + h, y)
    ax = x + 140
    hh = s = ''
    s += K.ln([(ax, y), (ax, y + h)], K.G2, 1.4)
    for d in range(lo, hi + 1):
        s += K.ln([(ax - 8, Y(d)), (ax, Y(d))], K.G2, 1)
        hh += K.tx(x, Y(d) - 9, 128, f"{unit}{_nice(10 ** d)}", 13, K.G1, align='right')
    pts = sorted(items, key=lambda t: t[1])
    ys = _spread([Y(math.log10(v)) for _, v in pts][::-1], y, y + h, 30)[::-1]
    for (lab, v), ly in zip(pts, ys):
        yy = Y(math.log10(v))
        col = _c(lab, emph, K.G1)
        s += K.ln([(ax, yy), (ax + 220, yy)], col, 2.2 if lab in emph else 1.4)
        s += K.ln([(ax + 220, yy), (ax + 250, ly + 9), (ax + 262, ly + 9)], K.G3, 1)
        hh += K.tx(ax + 270, ly, w - 420, f"{lab}&nbsp;&nbsp;<b>{unit}{fmt(v)}</b>", 15, _tc(lab, emph))
    hh += K.tx(x, y + h + 16, 400, note, 13, K.G1)
    return hh, s


# ---------------------------------------------------------------- K. forms for qualitative findings
def decision_path(questions, default, x=80, y=260, w=1440):
    """45. Decision path: 2 to 4 yes or no questions along 1 line; each yes exits to an option with its accepted
    drawback; a default end for no clear fit. questions: [(question, option, drawback)]; default: (option, note)."""
    n = len(questions)
    step = (w - 260) / n
    hh = s = ''
    s += K.ln([(x, y), (x + w - 240, y)], K.G1, 2, marker='ag')
    for i, (q, op, dr) in enumerate(questions):
        qx = x + i * step
        s += K.dot(qx + 10, y, 8, K.INK)
        hh += K.tx(qx + 26, y - 74, step - 40, q, 15, K.INK, 400)
        hh += K.tx(qx + 26, y - 22, 60, 'No', 13, K.G1)
        s += K.ln([(qx + 10, y + 10), (qx + 10, y + 90)], K.A, 2, marker='aa')
        hh += K.tx(qx + 18, y + 30, 60, 'Yes', 13, K.A, 400)
        hh += K.tx(qx - 20, y + 104, step - 30, op, 17, K.A, 400)
        hh += K.tx(qx - 20, y + 134, step - 30, dr, 13, K.G1)
    hh += K.tx(x + w - 220, y - 22, 220, default[0], 17, K.INK, 400)
    hh += K.tx(x + w - 220, y + 8, 220, default[1], 13, K.G1)
    return hh, s


def trade_off(options, x=120, y=220, w=1300, h=480, unit_h=46, decide=()):
    """46. Trade-off balance: 1 column per option, 1 block per advantage above a centre line and per drawback below
    it, labelled in the source's words; the drawback that decides the choice in the accent; counts at each end.
    options: [(name, [advantages], [drawbacks])]; decide: drawback texts to accent."""
    n = len(options)
    slot = w / n
    cy = y + h / 2
    bw = slot * 0.62
    hh = s = ''
    s += K.ln([(x, cy), (x + w, cy)], K.INK, 1.4)
    for i, (nm, adv, drw) in enumerate(options):
        cx = x + i * slot + (slot - bw) / 2
        for k, a in enumerate(adv):
            by = cy - (k + 1) * unit_h
            s += K.rect(cx, by + 2, bw, unit_h - 4, K.G4)
            hh += K.tx(cx + 8, by + unit_h / 2 - 10, bw - 16, a, 13, K.INK, align='center')
        for k, d in enumerate(drw):
            by = cy + k * unit_h
            col = K.A if d in decide else K.G2
            s += K.rect(cx, by + 2, bw, unit_h - 4, col)
            hh += K.tx(cx + 8, by + unit_h / 2 - 10, bw - 16, d, 13, K.W, 400 if d in decide else 300, align='center')
        hh += K.tx(cx, cy - (len(adv) + 1) * unit_h - 4, bw, f"{nm}", 15, K.INK, 400, align='center')
        hh += K.tx(cx, cy - (len(adv) + 1) * unit_h + 18, bw, f"{len(adv)} for, {len(drw)} against", 13, K.G1, align='center')
    return hh, s


def positioning(options, xaxis, yaxis, x=160, y=220, w=760, h=480, emph=(), levels=5, offsets=None, rule=''):
    """47. Positioning on stated dimensions: each option a labelled point on 2 dimensions the source names; axes run
    low to high with no numbers; the scoring rule in a note. options: [(name, x_level, y_level)] on 1 to levels;
    xaxis, yaxis: (name, low_word, high_word)."""
    X, Y = _scale(0.5, levels + 0.5, x, x + w), _scale(0.5, levels + 0.5, y + h, y)
    hh = s = ''
    s += K.ln([(x, y + h), (x + w, y + h)], K.G2, 1.2, marker='ag') + K.ln([(x, y + h), (x, y)], K.G2, 1.2, marker='ag')
    hh += K.tx(x, y + h + 10, 140, xaxis[1], 13, K.G1) + K.tx(x + w - 140, y + h + 10, 140, xaxis[2], 13, K.G1, align='right')
    hh += K.tx(x, y + h + 34, w, xaxis[0], 15, K.INK, 400, align='center')
    hh += K.tx(x - 150, y + h - 22, 140, yaxis[1], 13, K.G1, align='right') + K.tx(x - 150, y, 140, yaxis[2], 13, K.G1, align='right')
    hh += K.tx(x - 10, y - 40, 400, yaxis[0], 15, K.INK, 400)
    for nm, a, b in options:
        col = _c(nm, emph, K.G1)
        s += K.dot(X(a), Y(b), 9, col)
        dx, dy = (offsets or {}).get(nm, (16, -10))
        hh += K.tx(X(a) + dx, Y(b) + dy, 220, nm, 15, _tc(nm, emph), 400)
    if rule:
        hh += K.tx(x, y + h + 62, w, rule, 13, K.G1)
    return hh, s


def mark_matrix(options, factors, marks, x=80, y=230, w=1300, row_h=56, name_w=360, full='Favours', half='Partly',
                empty='Against', silent='Source silent'):
    """48. Option-by-factor mark matrix: full, half or empty marks from the source's statements, an open space where
    the source says nothing; no grid or fills; a key. marks: {(option, factor): 'full' | 'half' | 'empty'}."""
    cw = (w - name_w) / len(options)
    hh = s = ''
    for j, op in enumerate(options):
        hh += K.tx(x + name_w + j * cw, y - 36, cw, op, 15, K.INK, 400, align='center')
    lv = {'full': 4, 'half': 2, 'empty': 0}
    for i, f in enumerate(factors):
        yy = y + i * row_h + 14
        hh += K.tx(x, yy - 10, name_w - 20, f, 15, K.INK)
        for j, op in enumerate(options):
            m = marks.get((op, f))
            if m:
                s += _harvey(x + name_w + j * cw + cw / 2, yy, 11, lv[m], K.A if m == 'full' else K.G1)
        if i < len(factors) - 1:
            s += K.ln([(x, yy + row_h / 2), (x + w, yy + row_h / 2)], K.G5, 1)
    ky = y + len(factors) * row_h + 20
    hh += K.tx(x + 30, ky, 160, full, 13, K.G1) + K.tx(x + 230, ky, 160, half, 13, K.G1) + K.tx(x + 430, ky, 160, empty, 13, K.G1)
    hh += K.tx(x + 610, ky, 300, f"Blank&nbsp;&nbsp;{silent}", 13, K.G1)
    s += _harvey(x + 12, ky + 9, 8, 4, K.A) + _harvey(x + 212, ky + 9, 8, 2, K.G1) + _harvey(x + 412, ky + 9, 8, 0, K.G1)
    return hh, s


def fit_zones(zones, xaxis, yaxis, x=160, y=220, w=780, h=480, levels=5, emph=()):
    """49. Fit-zone plane: each option a shaded zone on 2 dimensions the source names; an edge drawn only where the
    source states a condition (with its page in the zone note), open where the source is silent.
    zones: [(name, x0, x1, y0, y1, closed_edges, note)] on 0 to levels; closed_edges: subset of 'lrtb'."""
    X, Y = _scale(0, levels, x, x + w), _scale(0, levels, y + h, y)
    tones = [K.A4, K.G5, K.A5, K.G4]
    hh = s = ''
    s += K.ln([(x, y + h), (x + w, y + h)], K.G2, 1.2, marker='ag') + K.ln([(x, y + h), (x, y)], K.G2, 1.2, marker='ag')
    for i, (nm, x0, x1, y0, y1, edges, note) in enumerate(zones):
        col = K.A if nm in emph else K.G1
        s += K.rect(X(x0), Y(y1), X(x1) - X(x0), Y(y0) - Y(y1), tones[i % 4], op=0.9)
        ed = {'l': [(X(x0), Y(y0)), (X(x0), Y(y1))], 'r': [(X(x1), Y(y0)), (X(x1), Y(y1))],
              't': [(X(x0), Y(y1)), (X(x1), Y(y1))], 'b': [(X(x0), Y(y0)), (X(x1), Y(y0))]}
        for e, pts in ed.items():
            s += K.ln(pts, col, 1.6) if e in edges else K.ln(pts, col, 1, dash='2 4')
        hh += K.tx(X(x0) + 10, Y(y1) + 8, X(x1) - X(x0) - 20, nm, 15, col, 400)
        hh += K.tx(X(x0) + 10, Y(y1) + 30, X(x1) - X(x0) - 20, note, 13, K.G1)
    hh += K.tx(x, y + h + 10, 140, xaxis[1], 13, K.G1) + K.tx(x + w - 140, y + h + 10, 140, xaxis[2], 13, K.G1, align='right')
    hh += K.tx(x, y + h + 34, w, xaxis[0], 15, K.INK, 400, align='center')
    hh += K.tx(x - 150, y + h - 22, 140, yaxis[1], 13, K.G1, align='right') + K.tx(x - 150, y, 140, yaxis[2], 13, K.G1, align='right')
    hh += K.tx(x - 10, y - 40, 400, yaxis[0], 15, K.INK, 400)
    kh, ks = K.legend([('line', K.G1, 'Condition stated'), ('dash', K.G1, 'Source silent')], x, y + h + 64)
    return hh + kh, s + ks


def factor_wheels(options, factors, x=80, y=260, w=1400, r=95, gain='Gain', cost='Cost', silent='Silent'):
    """50. Factor wheels: 1 wheel per option, 1 equal segment per factor; filled for a stated gain, hatched for a
    stated cost, empty where the source is silent; counts in the centre; factor names around the first wheel; a key.
    options: [(name, [mark per factor: 'gain' | 'cost' | None])]."""
    n = len(factors)
    slot = w / len(options)
    hh = s = ''
    for oi, (nm, mk) in enumerate(options):
        cx, cy = x + oi * slot + slot / 2, y + r + 40
        for i, m in enumerate(mk):
            a0, a1 = math.radians(-90 + 360 * i / n + 1.5), math.radians(-90 + 360 * (i + 1) / n - 1.5)
            ri = r * 0.55
            p = (f"M{cx + ri * math.cos(a0):.1f},{cy + ri * math.sin(a0):.1f} L{cx + r * math.cos(a0):.1f},{cy + r * math.sin(a0):.1f} "
                 f"A{r},{r} 0 0 1 {cx + r * math.cos(a1):.1f},{cy + r * math.sin(a1):.1f} L{cx + ri * math.cos(a1):.1f},{cy + ri * math.sin(a1):.1f} "
                 f"A{ri},{ri} 0 0 0 {cx + ri * math.cos(a0):.1f},{cy + ri * math.sin(a0):.1f} Z")
            fill = K.A if m == 'gain' else ('url(#hg)' if m == 'cost' else K.W)
            s += K.path(p, K.G2, 1, fill=fill)
        g, c = mk.count('gain'), mk.count('cost')
        hh += K.tx(cx - 60, cy - 20, 120, f"<span style='color:{K.A}'>{g}</span> / {c}", 22, K.INK, 400, align='center')
        hh += K.tx(cx - slot / 2 + 10, cy + r + 20, slot - 20, nm, 15, K.INK, 400, align='center')
        if oi == 0:
            for i, f in enumerate(factors):
                am = math.radians(-90 + 360 * (i + 0.5) / n)
                lx, ly = cx + (r + 16) * math.cos(am), cy + (r + 16) * math.sin(am)
                al = 'left' if math.cos(am) >= 0 else 'right'
                hh += K.tx(lx if al == 'left' else lx - 160, ly - 9, 160, f, 13, K.G1, align=al)
    kh, ks = K.legend([('sq', K.A, gain), ('hatchg', K.G2, cost), ('sq', K.G5, silent)], x, y + 2 * r + 120)
    return hh + kh, s + ks


# ---------------------------------------------------------------- M. composed exhibits for qualitative findings
def _trend(cx, cy, t, col):
    """Small trend arrow: 'up', 'down' or 'flat'."""
    d = {'up': (-8, 6, 8, -6), 'down': (-8, -6, 8, 6), 'flat': (-9, 0, 9, 0)}[t]
    return K.ln([(cx + d[0], cy + d[1]), (cx + d[2], cy + d[3])], col, 1.8, marker='ag' if col != K.A else 'aa')


def profile_matrix(groups, lenses, x=80, y=230, w=1440, row_h=40, name_w=300, emph=(), group_w=0,
                   marks=('Happening now', 'Has happened', 'Possible'), trends=('Rising', 'Easing', 'Steady')):
    """57. Profile matrix: every item of a whole (all material risks, all units, all options) in rows grouped by
    category, read across 2 to 5 lenses, each lens with its own encoding: 'bar' (a figure the source gives, a short
    bar on 1 scale per lens), 'mark' (full, half or empty from the source's statements), 'trend' (up, down or
    flat as the source reports) or 'text' (8 words at most). Blank where the source is silent.
    groups: [(group, [(item, {lens: value})])]; lenses: [dict(name, kind, w, fmt=None)] in reading order.
    The emphasised items carry the accent on their name, bar and mark; everything else is grey."""
    lx = [x + name_w]
    for ln_ in lenses[:-1]:
        lx.append(lx[-1] + ln_['w'])
    hh = s = ''
    for k, ln_ in enumerate(lenses):
        al = 'left' if ln_['kind'] in ('bar', 'text') else 'center'
        hh += K.tx(lx[k] + (0 if al == 'left' else 0), y - 44, ln_['w'] - 16, ln_['name'], 13, K.G1, 400, align=al)
    s += K.ln([(x, y - 8), (x + w, y - 8)], K.G2, 1.2)
    mx = {ln_['name']: max([abs(c.get(ln_['name']) or 0) for _, rows in groups for _, c in rows] or [1]) or 1
          for ln_ in lenses if ln_['kind'] == 'bar'}
    lv = {'full': 4, 'half': 2, 'empty': 0}
    yy = y
    for gi, (g, rows) in enumerate(groups):
        hh += K.tx(x, yy + 2, name_w - 20, g.upper(), 13, K.G1, 400, extra='letter-spacing:1.2px')
        yy += 28
        for item, cells in rows:
            em = item in emph
            hh += K.tx(x + 16, yy, name_w - 36, item, 15, K.A if em else K.INK, 400 if em else 300)
            cy = yy + 11
            for k, ln_ in enumerate(lenses):
                v = cells.get(ln_['name'])
                if v is None:
                    continue
                kind, x0 = ln_['kind'], lx[k]
                if kind == 'bar':
                    L = (ln_['w'] - 90) * abs(v) / mx[ln_['name']]
                    s += K.rect(x0, cy - 7, max(L, 2), 14, K.A if em else K.G3)
                    f = ln_.get('fmt') or _nice
                    hh += K.tx(x0 + L + 8, yy, 80, f(v), 13, K.A if em else K.G1, 400 if em else 300)
                elif kind == 'mark':
                    s += _harvey(x0 + ln_['w'] / 2 - 8, cy, 9, lv[v], K.A if em else K.G1)
                elif kind == 'trend':
                    s += _trend(x0 + ln_['w'] / 2 - 8, cy, v, K.A if em else K.G1)
                else:
                    hh += K.tx(x0, yy, ln_['w'] - 16, v, 13, K.INK if em else K.G1)
            yy += row_h
        if gi < len(groups) - 1:
            s += K.ln([(x, yy - 8), (x + w, yy - 8)], K.G4, 1)
            yy += 6
    ky = yy + 18
    kinds = [ln_['kind'] for ln_ in lenses]
    cx = x
    if 'mark' in kinds:
        for lvl, lab in zip((4, 2, 0), marks):
            s += _harvey(cx + 9, ky + 9, 8, lvl, K.G1)
            hh += K.tx(cx + 24, ky, 170, lab, 13, K.G1)
            cx += 190
    if 'trend' in kinds:
        for t, lab in zip(('up', 'down', 'flat'), trends):
            s += _trend(cx + 10, ky + 9, t, K.G1)
            hh += K.tx(cx + 26, ky, 110, lab, 13, K.G1)
            cx += 150
    hh += K.tx(cx, ky, 260, 'Blank where the source is silent', 13, K.G1)
    return hh, s


def exposure_map(items, xlab, ylab, xsplit=None, ysplit=None, names=('', '', '', ''), x=140, y=220, w=900, h=520,
                 xfmt=_nice, yfmt=_nice, xr=None, yr=None, size_label='', emph=(), offsets=None,
                 states=('Happening now', 'Possible'), benchmark_label='Past events for scale'):
    """58. Exposure map: each risk or event placed by 2 measured quantities the source gives (for example money at
    stake and the share of the business it touches, or depth and duration), bubble area to a third, filled when the
    source reports it as happening and outlined when it is only possible; grey items are benchmarks (past events)
    that give the scale. The 4 zones are named only where splits are justified, in small capitals in the corners.
    items: [(label, x, y, size, state)] with state 'now', 'possible' or 'bench'."""
    xs, ys = [a for _, a, _, _, _ in items], [b for _, _, b, _, _ in items]
    x0, x1 = xr or (min(0, min(xs)), max(xs) * 1.15)
    y0, y1 = yr or (min(0, min(ys)), max(ys) * 1.15)
    X, Y = _scale(x0, x1, x, x + w), _scale(y0, y1, y + h, y)
    smax = max(z for *_, z, _ in items) or 1
    hh = s = ''
    s += K.ln([(x, y + h), (x + w, y + h)], K.G2, 1.2) + K.ln([(x, y + h), (x, y)], K.G2, 1.2)
    hh += K.tx(x, y + h + 32, w, xlab, 13, K.G1, align='center') + K.tx(x - 60, y - 36, 500, ylab, 13, K.G1)
    for t in _ticks(x0, x1):
        if t > x0:
            hh += K.tx(X(t) - 40, y + h + 8, 80, xfmt(t), 13, K.G1, align='center', chk=False)
    for t in _ticks(y0, y1):
        if t > y0:
            hh += K.tx(x - 84, Y(t) - 9, 74, yfmt(t), 13, K.G1, align='right', chk=False)
    if xsplit is not None:
        s += K.ln([(X(xsplit), y), (X(xsplit), y + h)], K.G3, 1, dash='4 4')
    if ysplit is not None:
        s += K.ln([(x, Y(ysplit)), (x + w, Y(ysplit))], K.G3, 1, dash='4 4')
    corner = [(x + 12, y + 4, 'left'), (x + w - 312, y + 4, 'right'), (x + 12, y + h - 26, 'left'), (x + w - 312, y + h - 26, 'right')]
    for (cx, cy, al), nm in zip(corner, names):
        if nm:
            hh += K.tx(cx, cy, 300, nm.upper(), 13, K.G1, 400, align=al, extra='letter-spacing:1.2px')
    for lab, a, b, z, st in sorted(items, key=lambda t: -t[3]):
        r = radius(z, smax, 46)
        em = lab in emph
        if st == 'bench':
            s += K.dot(X(a), Y(b), r, K.G4)
            col = K.G1
        elif st == 'now':
            s += K.dot(X(a), Y(b), r, K.A if em or not emph else K.A3, op=0.9)
            col = K.A
        else:
            s += K.dot(X(a), Y(b), r, K.W, stroke=K.A, sw=2)
            col = K.A
        o = (offsets or {}).get(lab)
        if o:
            hh += K.tx(X(a) + o[0], Y(b) + o[1], 220, lab, 13, col, 400, align=o[2] if len(o) > 2 else 'left')
        elif X(a) + r + 170 > x + w:
            hh += K.tx(X(a) - r - 178, Y(b) - 10, 170, lab, 13, col, 400, align='right')
        else:
            hh += K.tx(X(a) + r + 8, Y(b) - 10, 170, lab, 13, col, 400, extra=SOLID + ';width:fit-content')
    ky = y + h + 62
    s += K.dot(x + 8, ky + 9, 7, K.A) + K.dot(x + 208, ky + 9, 7, K.W, stroke=K.A, sw=2) + K.dot(x + 378, ky + 9, 7, K.G4)
    hh += K.tx(x + 22, ky, 170, states[0], 13, K.G1) + K.tx(x + 222, ky, 140, states[1], 13, K.G1)
    hh += K.tx(x + 392, ky, 220, benchmark_label, 13, K.G1)
    if size_label:
        kh, ks = size_key(smax, 46, size_label, x + 610, ky + 30)
        hh, s = hh + kh, s + ks
    return hh, s


def spectrum_grid(poles, columns, rows, cells, x=80, y=230, w=1440, head_w=260, cell_h=None, emph=()):
    """59. Spectrum grid: the range of outcomes as 1 axis across the top (poles: (low_end, high_end)), each column a
    scenario or case placed on it, and beneath it the same rows for every column (what moves it, the early signal
    to watch, what it does to the plan, the response). Cells hold 12 words at most; the column the headline names
    carries the accent. columns: [name]; rows: [name]; cells: {(column, row): text}."""
    cw = (w - head_w) / len(columns)
    ay = y + 18
    hh = s = ''
    s += K.ln([(x + head_w, ay), (x + w, ay)], K.G3, 2)
    hh += K.tx(x, ay - 11, head_w - 20, poles[0], 13, K.G1, 400, align='right')
    hh += K.tx(x + w - 260, ay - 44, 260, poles[1], 13, K.G1, 400, align='right')
    for j, c in enumerate(columns):
        cx = x + head_w + j * cw + cw / 2
        em = c in emph
        s += K.rect(x + head_w + j * cw + 6, ay - 2.5, cw - 12, 5, K.A if em else K.G2)
        s += K.dot(cx, ay, 6, K.A if em else K.G1)
        s += K.ln([(cx, ay + 8), (cx, ay + 34)], K.A if em else K.G3, 1.4, marker='aa' if em else 'al')
        hh += K.tx(x + head_w + j * cw + 8, ay + 40, cw - 16, c, 15, K.A if em else K.INK, 400, align='center')
    ry = ay + 92
    ch = cell_h or 70
    for i, r in enumerate(rows):
        yy = ry + i * ch
        s += K.ln([(x, yy - 10), (x + w, yy - 10)], K.G4 if i else K.G2, 1)
        hh += K.tx(x, yy, head_w - 20, r, 15, K.INK, 400)
        for j, c in enumerate(columns):
            t = cells.get((c, r))
            if t:
                hh += K.tx(x + head_w + j * cw + 12, yy, cw - 24, t, 13, K.INK if c in emph else K.G1)
    return hh, s


def risk_matrix(risks, cats, x=170, y=200, cell_w=140, cell_h=96, levels=('Very low', 'Low', 'Medium', 'High', 'Very high'),
                impact_levels=None, xname='Likelihood', yname='Impact', list_x=940, list_w=600,
                heading='Risks in order of seriousness', emph=()):
    """60. Risk matrix: likelihood across, impact up, on the levels the source or the user gives. Each risk is a
    numbered dot coloured by category with its name in the cell; the list beside it gives 1 plain line per risk.
    risks: [(name, likelihood, impact, category, line)], most serious first, levels counted from 1; 10 at most and
    3 at most in a cell. cats: {category: colour}, 5 at most. emph: the names the sub-headline is about."""
    ylev = impact_levels or levels
    K.roles(*cats.values())
    nx, ny = len(levels), len(ylev)
    w, h = nx * cell_w, ny * cell_h
    tones = [K.G5, K.G4, K.G3]
    hh = s = ''
    for i in range(nx):
        for j in range(ny):
            sev = ((i + 1) / nx + (j + 1) / ny) / 2
            t = 0 if sev <= 0.5 else (1 if sev < 0.8 else 2)
            s += K.rect(x + i * cell_w + 1.5, y + h - (j + 1) * cell_h + 1.5, cell_w - 3, cell_h - 3, tones[t],
                        op=0.6 if t == 2 else 0.8)
    for i, lv in enumerate(levels):
        hh += K.tx(x + i * cell_w, y + h + 8, cell_w, lv, 13, K.G1, align='center')
    for j, lv in enumerate(ylev):
        hh += K.tx(x - 100, y + h - (j + 0.5) * cell_h - 9, 88, lv, 13, K.G1, align='right')
    hh += K.tx(x, y + h + 30, w, xname, 15, K.INK, 400, align='center')
    hh += K.tx(x, y - 30, w, yname, 15, K.INK, 400)
    cells = {}
    for k, r in enumerate(risks):
        cells.setdefault((r[1], r[2]), []).append((k + 1, r))
    for (a, b), group in cells.items():
        step = cell_h / len(group)
        for m, (num, r) in enumerate(group):
            cx = x + (a - 1) * cell_w + 20
            cy = y + h - b * cell_h + (m + 0.5) * step
            up = 17 if len(r[0]) > 16 and len(group) < 3 else 9
            s += K.dot(cx, cy, 13, cats[r[3]], stroke=K.W, sw=1.5)
            hh += K.tx(cx - 13, cy - 9, 26, str(num), 13, K.W, 400, align='center')
            hh += K.tx(cx + 18, cy - up, cell_w - 42, r[0], 13, K.INK, 400)
    a1, b1 = K.H(heading, list_x, y - 30, list_w)
    hh, s = hh + a1, s + b1
    row = min(64, (h - 10) / len(risks))
    for k, r in enumerate(risks):
        ry = y + 12 + k * row
        s += K.dot(list_x + 13, ry + 11, 13, cats[r[3]])
        hh += K.tx(list_x, ry + 2, 26, str(k + 1), 13, K.W, 400, align='center')
        hh += K.tx(list_x + 38, ry, 170, r[0], 15, K.A if r[0] in emph else K.INK, 400)
        hh += K.tx(list_x + 214, ry, list_w - 214, r[4], 15, K.INK)
    a2, b2 = K.legend([('dot', c, nm) for nm, c in cats.items()], x, y + h + 68)
    return hh + a2, s + b2


# ---------------------------------------------------------------- icons the stock set does not have
OWN = {
    'grinding-mill': '<rect x="3" y="7" width="18" height="8" rx="2"/><path d="M10 5.5v11M14 5.5v11M6.5 15l-1.5 4h4l-1.5 -4M16.5 15l-1.5 4h4l-1.5 -4M6 11h1.5M16.5 11h1.5"/>',
    'ladle': '<path d="M3.2 7.2l11.6 -4.2M4.6 6.7l3.4 7.1a1.9 1.9 0 0 0 2.4 1l4.2 -1.5a1.9 1.9 0 0 0 1.2 -2.3l-2.3 -7.5M5.9 9.4l8.6 -3.1M15 3c2.6 .3 3.6 1.8 3.6 4.4v8.6M13 21l-1.2 -5h10.4l-1.2 5z"/>',
    'metal-coil': '<circle cx="11" cy="12" r="8"/><circle cx="11" cy="12" r="5.2"/><circle cx="11" cy="12" r="2.3"/><path d="M11 20h11"/>',
}


def _home_euro(x,y,s=56,col=None,sw=1.5):
    col=col or K.INK; K._IC.append(('home-euro',s))
    k=s/24; q=lambda a,b:(x+a*k,y+b*k); f=lambda *v:' '.join(f'{c:.2f}' for c in v)
    d=[f'M{f(*q(19.5,10.5))} L{f(*q(12,3))} L{f(*q(3,12))} L{f(*q(5,12))} L{f(*q(5,19))}',
       f'M{f(*q(5,19))} A{2*k:.2f} {2*k:.2f} 0 0 0 {f(*q(7,21))} L{f(*q(11.5,21))}', f'M{f(*q(9,21))} L{f(*q(9,15))} A{2*k:.2f} {2*k:.2f} 0 0 1 {f(*q(11,13))} L{f(*q(12,13))}',
       f'M{f(*q(21.3,14.2))} A{3.9*k:.2f} {3.9*k:.2f} 0 1 0 {f(*q(21.3,20.4))}', f'M{f(*q(13.6,16.6))} L{f(*q(18.6,16.6))}', f'M{f(*q(13.6,18.2))} L{f(*q(18.6,18.2))}']
    return ''.join(f'<path d="{p}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>' for p in d)


def _turbofan(x,y,size,col):
    K._IC.append(('jet-engine',size)); k=size*1.2/24; p='M9.5 4.2l.8 -2.4h3.4l.8 2.4'
    b=''.join(f'M{12+2.1*math.cos(a):.2f} {13+2.1*math.sin(a):.2f}L{12+6.6*math.cos(a+.38):.2f} {13+6.6*math.sin(a+.38):.2f}' for a in [i*math.pi/6 for i in range(12)])
    return (f"<g transform='translate({x-size*.1:.1f},{y-size*.1:.1f}) scale({k:.4f})' fill='none' stroke='{col}' stroke-width='{1.5/k:.2f}' stroke-linecap='round' stroke-linejoin='round'>"
            f"<circle cx='12' cy='13' r='8.9'/><circle cx='12' cy='13' r='6.8'/><circle cx='12' cy='13' r='1.9'/><path d='{p}{b}'/></g>")


def icon(name, x, y, size=48, col=None):
    """Line icon by name: a stock icon, or 1 of those drawn here (grinding-mill, ladle, metal-coil, home-euro, jet-engine)."""
    c = col or K.A
    if name in OWN:
        return K.drawn(name, OWN[name], x, y, size, c)
    f = {'home-euro': _home_euro, 'jet-engine': _turbofan}.get(name)
    return f(x, y, size, c) if f else K.ti(name, x, y, size, c, 1.5)


BAL = 'text-wrap:balance'


# ---------------------------------------------------------------- N. processes, places and ideas
def flow_chain(stages, zones=(), focus=None, rows=(), back=None, x=56, y=140, w=1488, label_w=144, bottom=752, forms='What moves', way='The way back'):
    """61. Slim value chain without figures. 1 row of slim chevrons, the physical flow beneath, 2 or 3 aligned rows.
    stages: [(name, icon, what it is here, in plain words)], 4 to 7. zones: [(name, first, last)] by index.
    focus: index of the stage the headline names, the only one in the accent.
    rows: [(row name, [(heading, text) or None for each stage])]. back: (from, to, [(stage index, name, icon, text)]) for a return route."""
    n = len(stages)
    if not 4 <= n <= 7:
        raise ValueError('4 to 7 stages')
    X0, cw = x + label_w, (w - label_w) / n
    cx = [X0 + i * cw for i in range(n)]
    t0 = [c + 28 for c in cx]
    tw = cw - 48
    yc, hc, h, s = y + 38, 64, '', ''
    if focus is not None:
        s += K.rect(cx[focus] + 6, yc + hc + 6, cw - 12, bottom - yc - hc - 6, K.A5)
    for name, a, b in zones:
        xa, xb = cx[a] + (0 if a == 0 else 8), cx[b] + cw - (0 if b == n - 1 else 8)
        s += K.ln([(xa, y), (xb, y)], K.G2, 1.2)
        h += K.tx(xa, y + 7, xb - xa, name.upper(), 13, K.G1, 400, extra='letter-spacing:1.4px')
    for i, (name, ic, what, plain) in enumerate(stages):
        on = i == focus
        s += K.chevron(cx[i], yc, cw - (0 if i == n - 1 else 8), hc, K.A if on else K.G4, 16, last=i == n - 1, first=i == 0)
        s += icon(ic, t0[i], yc + 8, 48, K.W if on else K.G1)
        h += K.tc(t0[i] + 58, yc + hc / 2, cw - 28 - 58 - 18, name, 17, K.W if on else K.INK, 400)
        h += K.tx(t0[i], yc + 90, tw, what, 16, K.A if on else K.INK, 400) + K.tx(t0[i], yc + 113, tw, plain, 14, K.INK if on else K.G1)
    h += K.tc(x, yc + hc / 2, label_w - 16, 'Stage', 15, K.INK, 400) + K.tx(x, yc + 90, label_w - 16, forms, 15, K.INK, 400)
    yf, yb = yc + 194, yc + 322
    nx = [t + 9 for t in t0]
    lead = focus if focus is not None else n - 1
    for i in range(n - 1):
        hot, end = i < lead, i + 1 in (lead, n - 1)
        s += K.ln([(nx[i], yf), (nx[i + 1] - (17 if end else 8), yf)], K.A if hot else K.G2, 2.4 if hot else 1.8, marker=('aa' if hot else 'al') if end else None)
    if back:
        a, b, stops = back
        s += K.ln([(nx[a], yf), (nx[a], yb), (nx[b], yb), (nx[b], yf + 17)], K.A, 2.4, dash='7 5', marker='aa')
        h += K.tx(x, yb - 78, label_w - 16, way, 15, K.INK, 400)
        for i, name, ic, t in stops:
            s += icon(ic, t0[i], yb - 74, 48, K.G1) + K.dot(nx[i] + 15, yb, 6, K.W, stroke=K.A, sw=2)
            h += K.tx(t0[i] + 58, yb - 80, tw - 48, name, 16, K.INK, 400) + K.tx(t0[i] + 58, yb - 58, tw - 48, t, 14, K.G1)
    for i, c in enumerate(nx):
        s += K.dot(c, yf, 11, K.A) + K.dot(c, yf, 4, K.W) if i == focus else K.dot(c, yf, 6, K.W, stroke=K.A if i < lead else K.G2, sw=2)
    top = (yb if back else yf) + 46
    rh = (bottom - top) / max(len(rows), 1)
    for k, (name, cells) in enumerate(rows):
        yy = top + k * rh
        s += K.ln([(x, yy), (x + w, yy)], K.G3, 1)
        h += K.tx(x, yy + 18, label_w - 24, name, 15, K.INK, 400)
        for i, c in enumerate(cells):
            if c:
                h += K.tx(t0[i], yy + 18, tw, c[0], 16, K.A if i == focus else K.INK, 400) + K.tx(t0[i], yy + 41, tw, c[1], 14, K.INK if i == focus else K.G1)
    items = [('line', K.A, 'On the way to the stage that decides')] if 0 < lead < n - 1 else []
    items += [('dash', K.A, way)] if back else []
    items += [('sq', K.A, 'The stage that decides')] if focus is not None else []
    if items:
        a, b = K.legend(items, x, 800)
        h, s = h + a, s + b
    return h, s


def journey_map(j, x=56, y=124, w=1488):
    """62. Customer journey map. j is `journey` in work.json (see journey.md): customer, scale (name, low, high), average,
    steps (name, stage, phase, channel, score, grade, note, loss) and moments (step, importance, gap, quote, quote_source,
    cause). 1 score on 1 scale for the whole curve. A step without evidence from customers is hollow and its line dashed.
    Run `preflight.py journey` on the data first."""
    st, n, mom, c = j['steps'], len(j['steps']), j['moments'], j['customer']
    lab, (sn, lo, hi) = 96, j['scale']
    sw = (w - lab) / n
    cx = [x + lab + sw * (i + .5) for i in range(n)]
    h = s = ''
    h += K.tx(x, y, w, f"{c['who']} <span style='color:{K.G1};font-weight:300'>&nbsp; {c['goal']} &nbsp;|&nbsp; {c['share']} &nbsp;|&nbsp; {c['value']}</span>", 17, K.INK, 400, extra='white-space:nowrap')
    def bands(key, yy, band):
        o, i = ['', ''], 0
        while i < n:
            k = i
            while k + 1 < n and st[k + 1][key] == st[i][key]:
                k += 1
            xa, ww = x + lab + sw * i, sw * (k - i + 1)
            if band:
                o[1] += K.rect(xa + 2, yy, ww - 4, 28, K.A5)
                o[0] += K.tx(xa, yy + 5, ww, st[i][key], 14, K.A, 400, align='center')
            else:
                o[1] += K.ln([(xa + 2, yy + 24), (xa + ww - 2, yy + 24)], K.G2, 1.2)
                o[0] += K.tx(xa + 2, yy + 2, ww, st[i][key].upper(), 13, K.G1, 400, extra='letter-spacing:1.4px')
            i = k + 1
        return o
    for key, yy, band in (('phase', y + 34, False), ('stage', y + 66, True)):
        a, b = bands(key, yy, band)
        h, s = h + a, s + b
    h += K.tx(x, y + 104, lab - 10, 'Step', 13, K.G1) + K.tx(x, y + 146, lab - 10, 'Contact', 13, K.G1)
    top, bot = y + 204, y + 500
    Y = _scale(lo, hi, bot, top)
    h += K.tx(x, top - 34, lab + 260, sn, 13, K.INK, 400)
    for v in (lo, hi):
        h += K.tx(x + 34, Y(v) - 9, 48, _nice(v), 13, K.G1, align='right')
    avg = j.get('average')
    if avg is not None:
        s += K.ln([(x + lab, Y(avg)), (x + w, Y(avg))], K.G2, 1, dash='5 4')
        h += K.tx(x, Y(avg) - 9, 82, f'Average {avg}', 13, K.G1, align='right')
    hot = {m['step']: k + 1 for k, m in enumerate(mom)}
    known = [i for i in range(n) if st[i].get('score') is not None]
    pos = {}
    for i in range(n):                                            # an unknown step sits on the line between its neighbours, hollow
        a, b = max([k for k in known if k <= i], default=None), min([k for k in known if k >= i], default=None)
        v = st[a]['score'] if b is None else st[b]['score'] if a is None else st[a]['score'] if a == b else st[a]['score'] + (st[b]['score'] - st[a]['score']) * (i - a) / (b - a)
        pos[i] = Y(v)
    for i in range(n):
        if st[i]['name'] in hot:
            s += K.rect(cx[i] - sw / 2 + 4, top - 14, sw - 8, bot - top + 24, K.P4, op=.55)
    for i in range(n - 1):
        ok = i in known and i + 1 in known
        s += K.ln([(cx[i], pos[i]), (cx[i + 1], pos[i + 1])], K.A if ok else K.G2, 3 if ok else 1.6, dash=None if ok else '5 4')
    for i, q in enumerate(st):
        h += K.tx(cx[i] - sw / 2 + 4, y + 102, sw - 8, q['name'], 14, K.INK, 400, align='center') + K.tx(cx[i] - sw / 2 + 4, y + 146, sw - 8, q.get('channel', ''), 13, K.G1, align='center')
        m = hot.get(q['name'])
        if i in known:
            s += K.dot(cx[i], pos[i], 13 if m else 8, K.P if m else K.A, stroke=K.W, sw=2)
            left, right = pos.get(i - 1, pos[i]), pos.get(i + 1, pos[i])
            low = pos[i] >= (left + right) / 2
            h += K.tx(cx[i] - 40, pos[i] + 17 if low else pos[i] - 38, 80, f"{q['score']}", 17, K.P if m else K.A, 400, align='center')
        else:
            s += K.dot(cx[i], pos[i], 7, K.W, stroke=K.G2, sw=1.8)
        if m:
            h += K.tx(cx[i] - 13, pos[i] - 9, 26, str(m), 14, K.W, 400, align='center')
        if q.get('loss'):
            h += K.tx(cx[i] - sw / 2 + 4, bot + 26, sw - 8, q['loss'], 16, K.P if m else K.INK, 400, align='center')
    if any(q.get('loss') for q in st):
        s += K.ln([(x, bot + 18), (x + w, bot + 18)], K.G4, 1)
        h += K.tx(x, bot + 27, lab - 10, 'Loss at the step', 13, K.G1)
    yy, mw = bot + 84, (w - 32 * (len(mom) - 1)) / len(mom)
    for k, m in enumerate(mom):
        a = x + k * (mw + 32)
        s += K.ln([(a, yy - 10), (a + mw, yy - 10)], K.P, 1.4) + icon(m['icon'], a, yy, 48, K.P)
        h += K.tx(a + 62, yy, mw - 62, f"{k + 1}  {m['step']}", 17, K.P, 400)
        h += K.tx(a + 62, yy + 24, mw - 62, f"&#8220;{m['quote']}&#8221; <span style='color:{K.G1}'>{m['quote_source']}</span>", 14, K.INK)
        h += K.tx(a + 62, yy + 60, mw - 62, m['cause'], 14, K.G1)
    items = [('dot', K.A, 'Score of the step')] + ([('ring', K.G2, 'No score from customers')] if len(known) < n else []) + [('dot', K.P, 'Moment that matters')]
    a, b = K.legend(items, x, 812)
    return h + a, s + b


def rings(country_id, topojson=None):
    """Outer rings of a country, in degrees, from the public domain file countries-10m.json (npm package world-atlas)."""
    t = json.load(open(topojson or os.path.join(K.HOME, 'maps', 'countries-10m.json'))); (kx, ky), (tx, ty) = t['transform']['scale'], t['transform']['translate']
    def arc(i):
        a = b = 0; o = []
        for dx, dy in t['arcs'][i if i >= 0 else ~i]: a += dx; b += dy; o.append((a * kx + tx, b * ky + ty))
        return o if i >= 0 else o[::-1]
    g = next(c for c in t['objects']['countries']['geometries'] if c.get('id') == country_id)
    return [sum((arc(i) for i in p[0]), []) for p in (g['arcs'] if g['type'] == 'MultiPolygon' else [g['arcs']])]


def place_map(land, places, routes=(), box=(56, 170, 620, 620), fill=None, hub=None, label_side=None, min_pts=30):
    """Map with places. land: rings. places: {name: (lon, lat)}. routes: lists of place names. hub: 1 place drawn as a square.
    label_side: {name: 'left', 'right', 'above' or 'below'}. Lines are simplified: say so in the legend."""
    land = [r for r in land if len(r) >= min_pts]; lon = [p[0] for r in land for p in r]; lat = [p[1] for r in land for p in r]
    f = math.cos(math.radians((min(lat) + max(lat)) / 2)); X0, Y0, Wd, Ht = box
    k = min(Wd / ((max(lon) - min(lon)) * f), Ht / (max(lat) - min(lat))); xy = lambda a, b: (X0 + (a - min(lon)) * f * k, Y0 + (max(lat) - b) * k)
    h = s = ''
    for r in land: s += K.path('M' + ' L'.join('%.1f %.1f' % xy(*p) for p in r) + ' Z', fill=fill or K.G4)
    P = {n: xy(*p) for n, p in places.items()}
    for r in routes: s += K.ln([P[n] for n in r], K.A, 2.5)
    for n, (a, b) in P.items():
        s += K.rect(a - 8, b - 8, 16, 16, K.INK) if n == hub else K.dot(a, b, 9, K.A, stroke=K.W, sw=2); sd = (label_side or {}).get(n, 'right')
        h += K.tx(*{'right': (a + 14, b - 13), 'left': (a - 174, b - 13), 'above': (a - 80, b - 40), 'below': (a - 80, b + 12)}[sd], 160, n, 19, K.INK if n == hub else K.A, 400, align={'right': 'left', 'left': 'right'}.get(sd, 'center'))
    return h, s


def ideas_against_tests(ideas, tests, x=56, y=126, w=1488, row_h=71):
    """Ideas pass through 2 to 4 tests, and each line stops at the first test it fails.
    ideas: (icon, name, tests passed, texts or reason, decision). Give 1 text for each test when all are passed, or 1 reason when the idea fails."""
    n = len(tests); g = [x + 584 + i * (520 / (n - 1)) for i in range(n)]; xd = x + w - 180; h = K.tx(x, y, 400, 'Idea', 16, wt=400) + K.tx(xd, y, 180, 'Decision', 16, wt=400); s = K.ln([(x, y + 26), (x + w, y + 26)], K.G3, 1.2)
    for a, t in zip(g, tests): h += K.tx(a - 105, y, 210, t, 16, wt=400, align='center')
    for i, (ic, name, k, txt, dec) in enumerate(ideas):
        t = y + 36 + i * row_h; m = t + row_h / 2; ok = k >= n; c = K.A if ok else K.INK
        if i: s += K.ln([(x, t), (x + w, t)], K.G4, 1)
        s += K.ti(ic, x + 2, t + 10, 50, K.A if ok else K.INK, 1.5) + K.ln([(x + 444, m), (xd - 24 if ok else g[k], m)], K.A if ok else K.G3, 3)
        h += K.tx(x + 72, m - 12, 370, name, 19, c, 400) + K.tx(xd, m - 12, 180, dec, 19, c, 400)
        for j in range(min(k, n)):
            s += K.dot(g[j], m, 9, K.A if ok else K.G1, stroke=K.W, sw=2)
            if ok: h += K.tx(g[j] - 120, m - 28, 240, txt[j], 15, align='center')
        if ok: s += K.poly([(xd - 24, m - 7), (xd - 10, m), (xd - 24, m + 7)], K.A)
        else:
            q = g[k]; s += K.dot(q, m, 13, K.W) + K.ln([(q - 8, m - 8), (q + 8, m + 8)], K.P, 3) + K.ln([(q - 8, m + 8), (q + 8, m - 8)], K.P, 3); h += K.tx(q + 24, m - 12, xd - q - 44, txt, 16, K.P, 400)
    return h, s


def cycle(stages, centre='', cx=800, cy=476, r=190, width=46, focus=None, side_w=330):
    """65. Cycle: 3 to 6 stages, each causing the next and the last the first. stages: [(name, icon, text)]. No sizes: the
    stages are equal parts of the ring. focus: index in the accent, or None for all in tints."""
    n = len(stages)
    if not 3 <= n <= 6:
        raise ValueError('3 to 6 stages')
    h = s = ''
    pt = lambda q, a: (cx + q * math.cos(a), cy + q * math.sin(a))
    ro, ri, step, tip = r, r - width, 2 * math.pi / n, .09
    for i, (name, ic, text) in enumerate(stages):
        a0, a1 = -math.pi / 2 + i * step + .02, -math.pi / 2 + (i + 1) * step - .02
        f = lambda p: f'{p[0]:.1f} {p[1]:.1f}'
        mid = (ro + ri) / 2
        d = (f'M{f(pt(ro, a0))} A{ro} {ro} 0 {int(a1 - a0 > math.pi)} 1 {f(pt(ro, a1))} L{f(pt(mid, a1 + tip))} L{f(pt(ri, a1))} '
             f'A{ri} {ri} 0 {int(a1 - a0 > math.pi)} 0 {f(pt(ri, a0))} L{f(pt(mid, a0 + tip))} Z')
        on = focus == i
        s += K.path(d, fill=K.A if on else K.A3 if focus is None and i % 2 == 0 else K.A4)
        am = (a0 + a1) / 2 + tip / 2
        nx, ny = pt(mid, am)
        s += K.dot(nx, ny, 15, K.W, stroke=K.A, sw=1.4)
        h += K.tc(nx - 15, ny, 30, str(i + 1), 15, K.A, 400, align='center')
        ox, oy = pt(ro + 26, am)
        right = math.cos(am) >= -.01
        ty = min(max(oy - 40, 150), 700)
        tx0 = max(ox + 34, cx + ro * .62) if right else min(ox - 34, cx - ro * .62) - side_w
        s += K.ln([pt(ro + 4, am), (ox, ty + 26), ((tx0 - 10) if right else (tx0 + side_w + 10), ty + 26)], K.G3, 1)
        ix = tx0 if right else tx0 + side_w - 56
        s += icon(ic, ix, ty, 52, K.A if on or focus is None else K.G1)
        h += K.tx(tx0 + 68 if right else tx0, ty, side_w - 68, name, 19, K.A if on else K.INK, 400, align='left' if right else 'right')
        h += K.tx(tx0 + 68 if right else tx0, ty + 28, side_w - 68, text, 15, K.G1, align='left' if right else 'right')
    if centre:
        h += K.tc(cx - ri + 26, cy, 2 * ri - 52, centre, 22, K.INK, 400, align='center')
    return h, s


def concept_curve(curves, xname, yname, marks=(), x=110, y=190, w=900, h=500, ends=('', '')):
    """66. Curves for a direction, a crossing or an order that the source states without figures. No scale, no values.
    curves: [(name, [(px, py), ...] with 0 to 1 on both axes, tone)], tone 'a' (accent) or 'g' (grey).
    marks: [(px, py, text, dx, dy)]: a dot on a curve with its name. ends: words at both ends of the x axis.
    The exhibit heading must end with "Illustrative"."""
    P = lambda p: (x + p[0] * w, y + h - p[1] * h)
    hh, s = '', K.ln([(x, y), (x, y + h), (x + w, y + h)], K.G2, 1.4)
    hh += K.tx(x, y - 30, 420, yname, 15, K.G1, 400)
    hh += K.tx(x, y + h + 10, 300, ends[0], 14, K.G1) + K.tx(x + w - 300, y + h + 10, 300, ends[1], 14, K.G1, align='right')
    hh += K.tx(x + w / 2 - 220, y + h + 10, 440, xname, 15, K.G1, 400, align='center')
    for name, pts, tone in curves:
        q = [P(p) for p in pts]
        d = f'M{q[0][0]:.1f} {q[0][1]:.1f}'
        for i in range(len(q) - 1):                                # smooth through every point
            p0, p1, p2, p3 = q[max(i - 1, 0)], q[i], q[i + 1], q[min(i + 2, len(q) - 1)]
            d += f' C{p1[0] + (p2[0] - p0[0]) / 6:.1f} {p1[1] + (p2[1] - p0[1]) / 6:.1f} {p2[0] - (p3[0] - p1[0]) / 6:.1f} {p2[1] - (p3[1] - p1[1]) / 6:.1f} {p2[0]:.1f} {p2[1]:.1f}'
        c = K.A if tone == 'a' else K.G2
        s += K.path(d, c, 4 if tone == 'a' else 3)
        hh += K.tc(q[-1][0] + 14, q[-1][1], 230, name, 17, K.A if tone == 'a' else K.G1, 400)
    for px, py, text, dx, dy in marks:
        a, b = P((px, py))
        s += K.dot(a, b, 9, K.A, stroke=K.W, sw=2)
        hh += K.tx(a + dx, b + dy, 230, text, 16, K.INK, 400)
    return hh, s


def network(nodes, links, focus, rmax=30):
    """67. Network: nodes {name: (x, y)}, links [(a, b)] as the source states them. The area of a node is exact to its count
    of links. The links of `focus` are in the accent. Names stand outside, away from the centre."""
    deg = {k: sum(k in l for l in links) for k in nodes}
    top, h, s = max(deg.values()), '', ''
    mx, my = sum(p[0] for p in nodes.values()) / len(nodes), sum(p[1] for p in nodes.values()) / len(nodes)
    for a, b in sorted(links, key=lambda l: focus in l):
        (x1, y1), (x2, y2) = nodes[a], nodes[b]
        qx, qy = (x1 + x2) / 2 + (y2 - y1) * .12, (y1 + y2) / 2 - (x2 - x1) * .12
        on = focus in (a, b)
        s += K.path(f'M{x1:.1f} {y1:.1f} Q{qx:.1f} {qy:.1f} {x2:.1f} {y2:.1f}', K.A if on else K.G3, 2.6 if on else 1.4)
    for k, (a, b) in nodes.items():
        q, on = radius(deg[k], top, rmax), k == focus
        s += K.dot(a, b, q, K.A if on else K.W, stroke=K.A if on or (k, focus) in links or (focus, k) in links else K.G2, sw=2)
        lx, wt = a - mx, 400 if on else 300
        txt = f"{k} <span style='color:{K.G1}'>{deg[k]}</span>"
        if on or abs(lx) < 90:
            up = b < my and not on
            ww = 150 if on else 220
            h += K.tx(a - ww / 2, b - q - 30 if up else b + q + 8, ww, txt, 16 if not on else 19, K.A if on else K.INK, wt, align='center', extra=SOLID if on else '')
        else:
            h += K.tc(a + q + 10 if lx > 0 else a - q - 230, b, min(220, 1560 - a - q - 10) if lx > 0 else 220, txt, 16, K.INK, wt, align='left' if lx > 0 else 'right')
    return h, s


def process_map(rows, x=56, y=160, w=1488, label_w=244, bottom=752):
    """68. Process steps, 1 row for each process. rows: [(icon, process, team, [(step, state), ...]), ...], 2 to 6 rows of 3 to 6 steps.
    state: 'plain', 'problem' (slow, repeated, wrong) or 'new' (taken over by the new way). Draw the same rows 2 times, today
    with 'problem' and later with 'new', so that only the colour changes. Returns (html, svg, count of steps by state)."""
    look = {'plain': (K.G4, K.INK), 'problem': (K.P, K.W), 'new': (K.A, K.W)}
    n, m = len(rows[0][3]), len(rows)
    if not (2 <= m <= 6 and 3 <= n <= 6) or any(len(r[3]) != n for r in rows):
        raise ValueError('2 to 6 processes, each with the same number of steps, 3 to 6')
    used = {k for r in rows for _, k in r[3]}
    if used - set(look):
        raise ValueError(f'no such state: {sorted(used - set(look))}')
    if {'problem', 'new'} <= used:
        raise ValueError('today and the new way are 2 pictures: never both colours in 1')
    pitch = min((bottom - y) / m, 146)
    hc, x0, count, h, s = min(pitch * .62, 88), x + label_w, {}, '', ''
    cw = (x + w - x0) / n
    for i, (ic, name, team, steps) in enumerate(rows):
        yy = y + i * pitch
        yc = yy + (pitch - hc) / 2
        if i:
            s += K.ln([(x, yy), (x + w, yy)], K.G3, 1)
        s += icon(ic, x, yc + hc / 2 - 27, 54, K.G1)
        h += K.tx(x + 72, yc + hc / 2 - 25, label_w - 84, name, 19, K.INK, 400) + K.tx(x + 72, yc + hc / 2 + 3, label_w - 84, team, 16, K.G1)
        for j, (step, state) in enumerate(steps):
            count[state] = count.get(state, 0) + 1
            fill, ink = look[state]
            s += K.chevron(x0 + j * cw, yc, cw - (0 if j == n - 1 else 6 + 14), hc, fill, 14, last=j == n - 1, first=j == 0)
            h += K.tc(x0 + j * cw + (10 if j == 0 else 20), yc + hc / 2, cw - (30 if j == n - 1 else 40), step, 17, ink, 400, align='center')
    return h, s, count
