"""head_overlays.py : brain and body-to-brain signal paths that sit INSIDE the head and never cross the face
(2026-12-06, after frame checks kept finding brain ovals on the hair and nerve lines over cheeks and eyes).

In scenes.py (render.py runs with PYTHONPATH=explainers/_pipeline):
    from head_overlays import brain_shape, body_brain_path
    brain = brain_shape(px, im, L['p1'], color=WHITE)                    # translucent brain filling the upper skull
    path  = body_brain_path(px, im, L['p1'], 'heart', color=ORANGE)       # brain -> behind the ear -> back of neck -> heart
    path_up = body_brain_path(px, im, L['p1'], 'heart', reverse=True)     # heart -> brain (for 'body tells the brain')
px(im, x, y) is the scene's own picture-pixel -> scene-point helper; L[pose] is that pose's landmarks.
Pure geometry lives in head_points() so it can be checked on the picture without manim."""


def _g(L, *keys):
    for k in keys:
        if k in L: return L[k]
    raise KeyError(keys)


def head_points(L, end='heart'):
    hx, hy = _g(L, 'head_top'); cx_, chy = _g(L, 'chin'); ex, ey = _g(L, 'ear', 'ear_right', 'ear_left', 'ear_behind')
    fx, fy = _g(L, 'forehead', 'face_center')
    H = chy - hy                                    # head height in pixels (crown of hair to chin)
    face = fx - ex; s = 1 if face >= 0 else -1      # +1: person faces right of the picture
    depth = max(abs(face), 0.38 * H)
    cx = ex + s * 0.20 * depth; cy = hy + 0.29 * H  # brain centre: high in the skull, behind the brow, above the ear
    w, h = 0.95 * depth, 0.25 * H
    nt = _g(L, 'neck_midline_top'); nb = _g(L, 'neck_midline_bottom'); st = L.get('sternum_top', nb)
    back = 0.32 * depth                             # shift toward the back of the neck
    p = [(cx - s * 0.20 * w, cy + 0.30 * h),       # base of the brain
         (ex - s * 0.18 * depth, ey + 0.08 * H),    # just behind and below the ear
         (nt[0] - s * back, nt[1]),
         (nb[0] - s * back * 0.6, nb[1]),
         (st[0], st[1])]
    tgt = L[end] if isinstance(end, str) else end
    p.append((tgt[0], tgt[1]))
    return {'brain': (cx, cy, w, h), 'path': p}


def brain_shape(px, im, L, color='#FFFFFF', opacity=0.22, stroke=3.0):
    from manim import Ellipse, VGroup, ArcBetweenPoints
    cx, cy, w, h = head_points(L)['brain']
    c = px(im, cx, cy); r = px(im, cx + w / 2, cy); t = px(im, cx, cy - h / 2)
    W, Hh = 2 * abs(r[0] - c[0]), 2 * abs(t[1] - c[1])
    e = Ellipse(width=W, height=Hh, color=color, stroke_width=stroke).set_fill(color, opacity).move_to(c)
    folds = VGroup(*[ArcBetweenPoints(c + [(-0.30 + 0.30 * i) * W, -0.10 * Hh, 0], c + [(-0.18 + 0.30 * i) * W, 0.18 * Hh, 0],
                                      angle=0.9, color=color, stroke_width=stroke * 0.6, stroke_opacity=0.7) for i in range(3)])
    return VGroup(e, folds)


def body_brain_path(px, im, L, end='heart', color='#F5A623', width=5, reverse=False):
    from manim import VMobject
    pts = [px(im, x, y) for x, y in head_points(L, end)['path']]
    if reverse: pts = pts[::-1]
    m = VMobject(color=color, stroke_width=width); m.set_points_smoothly(pts); return m
