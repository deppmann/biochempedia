"""Chapter 2: Crosses and Cells.

Same world and colours as chapter 1 (see ../CHAPTERS.md): BLUE bars for observed counts, WHITE dashed
ghost lines for the null's expected counts, ORANGE gaps, TEAL terms and chi-square, the chi-square ruler
with a GOLD critical-value line and a RED "rare under chance" zone. Every bar height, gap, term and
marker position is computed from the lesson's counts (calcs.md); the AP table values (3.84, 6.63, 7.81,
11.34) are the published rounded ones. Corn, root-tip cells, the chromosome rod and the cell-cycle
loops are labelled schematic cartoons. No LaTeX, no molecular drawings.
"""
import random
from bp_style import *

ORANGE = "#F29E4C"
PURPLE_K = "#8E5BC0"   # cartoon kernel colours only, not concept colours
YELLOW_K = "#E8D88A"

CORN = dict(obs=(291, 109), exp=(300, 100))
CROSS = dict(obs=(165, 158, 39, 38), exp=(100, 100, 100, 100))
CELLS = dict(obs=(170, 30, 152, 48), exp=(161, 39, 161, 39))


def chi_terms(obs, exp):
    return [(o - e) ** 2 / e for o, e in zip(obs, exp)]


# ---------------------------------------------------------------- small helpers

def label(s, x, y, size=28, color=TEXT, mono=False, **kw):
    return (M(s, size, color, **kw) if mono else T(s, size, color, **kw)).move_to([x, y, 0])


def stamp(s, x, y, color=TEXT, size=28):
    t = label(s, x, y, size, color)
    r = RoundedRectangle(width=t.width + .45, height=t.height + .34, corner_radius=.12,
                         stroke_color=color, stroke_width=2.5, fill_color=BG, fill_opacity=1).move_to(t)
    return VGroup(r, t)


def signed(v):
    return f"{v:+.0f}".replace("-", "−")


def breathe(mob, lo=.55, hi=1.0, period=3.2, phase=0.0):
    """Slow ambient motion for a held frame: a dashed line that gently pulses."""
    clock = [0.0]

    def up(m, dt):
        clock[0] += dt
        m.set_stroke(opacity=lo + (hi - lo) * (.5 + .5 * np.sin(TAU * clock[0] / period + phase)))
    mob.add_updater(up)
    return mob


class Plot:
    def __init__(self, box, yr, yticks=()):
        self.x0, self.x1, self.y0, self.y1 = box
        self.yr = yr
        self.parts = VGroup(
            Line([self.x0, self.y0, 0], [self.x1, self.y0, 0], color=GREY, stroke_width=2),
            Line([self.x0, self.y0, 0], [self.x0, self.y1, 0], color=GREY, stroke_width=2))
        for v, s in yticks:
            p = self.pt(v)
            self.parts.add(Line(p, p + LEFT * .1, color=GREY), T(s, 24).next_to(p, LEFT, buff=.16))

    def pt(self, v):
        return np.array([self.x0, self.y0 + (v - self.yr[0]) / (self.yr[1] - self.yr[0]) * (self.y1 - self.y0), 0.])


class Bars:
    """BLUE bars, one per category, with WHITE dashed ghost lines and ORANGE signed gap brackets.
    Everything is computed from obs/exp; layouts only change the box."""

    def __init__(self, obs, exp, names, ymax, box, xs, width, below=False, name_size=28,
                 ghost_labels=(), count_label=True, group_labels=None):
        x0, x1, y0, y1 = box
        self.obs, self.exp, self.xs, self.w, self.y0 = obs, exp, xs, width, y0
        self.p = Plot(box, (0, ymax), yticks=[(0, "0"), (ymax, str(ymax))])
        self.axes = self.p.parts
        if count_label:
            self.axes.add(label("count", x0 + .1, y1 + .36, 24))
        self.bars, self.numbers, self.names = VGroup(), VGroup(), VGroup()
        self.ghosts, self.ghost_lbls, self.gaps = VGroup(), VGroup(), VGroup()
        for i, (x, o, e, nm) in enumerate(zip(xs, obs, exp, names)):
            y, ye = self.p.pt(o)[1], self.p.pt(e)[1]
            h = y - y0
            bar = Rectangle(width=width, height=h, stroke_color=BLUE, stroke_width=2,
                            fill_color=BLUE, fill_opacity=.78).move_to([x, (y0 + y) / 2, 0])
            self.bars.add(bar)
            if below:
                self.numbers.add(label(str(o), x, y0 - .85, 28, BLUE, True))
                self.names.add(label(nm, x, y0 - .38, name_size))
            else:
                if h >= .55:
                    self.numbers.add(label(str(o), x, y0 + .32, 30, BG, True, weight=BOLD))
                else:
                    self.numbers.add(label(str(o), x, y + .3, 30, BLUE, True))
                self.names.add(label(nm, x, y0 - .4, name_size))
            self.ghosts.add(DashedLine([x - width / 2 - .13, ye, 0], [x + width / 2 + .13, ye, 0],
                                       color=TEXT, stroke_width=3, dash_length=.12))
            if i in ghost_labels:
                self.ghost_lbls.add(label(f"expected\n{e}", x - width / 2 - 1.0, ye, 24))
            xb = x + width / 2 + .22
            br = VGroup(Line([xb, ye, 0], [xb, y, 0], color=ORANGE, stroke_width=4),
                        Line([xb - .11, ye, 0], [xb + .11, ye, 0], color=ORANGE, stroke_width=4),
                        Line([xb - .11, y, 0], [xb + .11, y, 0], color=ORANGE, stroke_width=4))
            self.gaps.add(VGroup(br, label(signed(o - e), xb + .55, (y + ye) / 2, 28, ORANGE, True)))
        self.groups = VGroup()
        if group_labels:
            for s, x, yy in group_labels:
                self.groups.add(label(s, x, yy, 28))
        self.base = VGroup(self.axes, self.bars, self.numbers, self.names)
        self.bars.set_z_index(1)
        self.ghosts.set_z_index(2)
        self.gaps.set_z_index(2)
        self.numbers.set_z_index(3)

    @property
    def all(self):
        return VGroup(self.base, self.ghosts)


def morph(scene, old, new, run_time=.9, groups=False, extra=()):
    anims = [ReplacementTransform(old.axes, new.axes), ReplacementTransform(old.bars, new.bars),
             ReplacementTransform(old.numbers, new.numbers), ReplacementTransform(old.names, new.names),
             ReplacementTransform(old.ghosts, new.ghosts)]
    if groups:
        anims.append(ReplacementTransform(old.groups, new.groups))
    if len(old.ghost_lbls) and len(old.ghost_lbls) == len(new.ghost_lbls):
        anims.append(ReplacementTransform(old.ghost_lbls, new.ghost_lbls))
    elif len(old.ghost_lbls):
        anims.append(FadeOut(old.ghost_lbls))
    scene.play(*anims, *extra, run_time=run_time)


# ---------------------------------------------------------------- the three chart families

def corn_bars(layout):
    names = ("purple", "yellow")
    if layout == "large":
        return Bars(*CORN.values(), names, 320, (-5.45, 5.25, -2.4, 1.9), (-2.5, 2.5), 1.6, ghost_labels=(0, 1))
    if layout == "mid":
        return Bars(*CORN.values(), names, 320, (-5.45, 5.25, -.9, 2.7), (-2.5, 2.5), 1.6, ghost_labels=(0, 1))
    return Bars(*CORN.values(), names, 320, (-5.9, -1.0, .9, 3.2), (-4.5, -2.3), 1.2,
                name_size=26, count_label=False)


def cross_bars(layout):
    names = ("AB", "ab", "Ab", "aB")
    if layout == "large":
        return Bars(*CROSS.values(), names, 180, (-6.0, 5.45, -2.9, 1.2), (-3.45, -.85, 1.75, 4.35), 1.4,
                    ghost_labels=(0,))
    if layout == "left":
        return Bars(*CROSS.values(), names, 180, (-6.1, .9, -2.3, 1.7), (-4.9, -3.2, -1.5, .2), 1.2,
                    count_label=False)
    return Bars(*CROSS.values(), names, 180, (-6.0, .3, .75, 3.35), (-5.0, -3.4, -1.8, -.2), .9, below=True,
                name_size=26, count_label=False)


def cells_bars(layout):
    names = ("interphase", "mitosis") * 2
    if layout == "large":
        return Bars(*CELLS.values(), names, 200, (-6.0, 6.4, -2.5, 1.5), (-4.6, -2.4, 2.4, 4.6), 1.1,
                    name_size=24, group_labels=[("control", -3.5, -3.4), ("treated", 3.5, -3.4)])
    return Bars(*CELLS.values(), names, 200, (-6.0, 6.4, .75, 3.15), (-4.6, -2.4, 2.4, 4.6), 1.1, below=True,
                name_size=24, count_label=False,
                group_labels=[("control", -3.5, 3.5), ("treated", 3.5, 3.5)])


# ---------------------------------------------------------------- ruler, card, markers

class Ruler:
    def __init__(self, vmax, c05, c01=None, y=-2.55, top=-1.15, crit_label="critical value", c01_label="p = 0.01", rare_right=False):
        self.vmax, self.c05, self.c01, self.y, self.top = vmax, c05, c01, y, top
        self.x0, self.x1 = -5.8, 5.8
        self.axis = VGroup(Line(self.pt(0), self.pt(vmax), color=TEXT, stroke_width=3))
        for v in (0, vmax):
            p = self.pt(v)
            self.axis.add(Line(p + DOWN * .08, p + UP * .08, color=TEXT), label(str(v), p[0], y - .4, 24))
        self.axis.add(label("χ²", -6.27, y, 28, TEAL))
        xc = self.pt(c05)[0]
        self.zone = Rectangle(width=self.pt(vmax)[0] - xc, height=top - y, stroke_width=0,
                              fill_color=RED, fill_opacity=.17).move_to([(self.pt(vmax)[0] + xc) / 2, (top + y) / 2, 0])
        rx = (self.pt(vmax)[0] + xc) / 2 - .4
        if rare_right and c01 is not None:
            rx = max(rx, self.pt(c01)[0] + 1.95)
        self.rare = label("rare under chance", rx, top - .3, 28, RED)
        nl = crit_label.count("\n")
        self.gold = VGroup(Line([xc, y - .08, 0], [xc, top + .14, 0], color=GOLD, stroke_width=4),
                           label(f"{c05:g}" if c05 != int(c05) else str(c05), xc, y - .4, 24, GOLD),
                           label(crit_label, xc - (1.05 if nl else 0), top + .5 + .13 * nl, 24, GOLD))
        if c01 is not None:
            x1 = self.pt(c01)[0]
            self.second = VGroup(DashedLine([x1, y, 0], [x1, top + .12, 0], color=GOLD, stroke_width=2.5, dash_length=.09),
                                 label(f"{c01:g}", x1, y - .4, 24, GOLD),
                                 label(c01_label, x1, top + .4, 24, GOLD))
        else:
            self.second = VGroup()

    def pt(self, v):
        return np.array([self.x0 + (self.x1 - self.x0) * min(v, self.vmax) / self.vmax, self.y, 0])

    def marker(self, v, caption, cap_x=None, hollow=False, cap_dy=.88, size=28, cap_color=TEAL, mono=True):
        x = self.pt(v)[0]
        tri = Triangle(color=TEAL, stroke_width=3, fill_color=TEAL, fill_opacity=0 if hollow else 1)
        tri.scale(.13).rotate(PI).move_to([x, self.y + .13, 0])
        g = VGroup(tri, Line([x, self.y + .2, 0], [x, self.y + .48, 0], color=TEAL, stroke_width=4))
        if caption:
            t = label(caption, x if cap_x is None else cap_x, self.y + cap_dy, size, cap_color, mono)
            t.add_background_rectangle(color=BG, opacity=1, buff=.08)
            t.set_z_index(5)
            g.add(t)
        return g


def ap_card(df_text, v05, v01, x=3.35, y=2.25):
    rows = VGroup(T("AP equations sheet", 28), T(df_text, 26), M(f"p = 0.05: {v05}", 28, GOLD),
                  M(f"p = 0.01: {v01}", 28, GOLD)).arrange(DOWN, buff=.21).move_to([x, y, 0])
    return VGroup(SurroundingRectangle(rows, color=TEXT, buff=.25, corner_radius=.12), rows)


# ---------------------------------------------------------------- corn ear (schematic)

def corn(w=11.4, h=4.2, cols=21, rows=8, seed=5, yellow_frac=.27):
    rng = random.Random(seed)
    cells = [(r, c) for r in range(rows) for c in range(cols)
             if (((c - (cols - 1) / 2) / (cols / 2 + .3)) ** 2 + ((r - (rows - 1) / 2) / (rows / 2 + .1)) ** 2) <= 1.0]
    flags = [True] * round(len(cells) * yellow_frac) + [False] * (len(cells) - round(len(cells) * yellow_frac))
    rng.shuffle(flags)
    outline = RoundedRectangle(width=w, height=h, corner_radius=h * .46, stroke_color=TEXT, stroke_width=3,
                               fill_color=TEXT, fill_opacity=.04)
    sx, sy = (w - 1.3) / (cols - 1), (h - .95) / (rows - 1)
    purple, yellow = VGroup(), VGroup()
    for (r, c), yel in zip(cells, flags):
        k = Ellipse(width=sx * .82, height=sy * .84, stroke_width=0,
                    fill_color=YELLOW_K if yel else PURPLE_K, fill_opacity=.95)
        k.move_to([-w / 2 + .65 + c * sx, h / 2 - .475 - r * sy, 0])
        (yellow if yel else purple).add(k)
    g = VGroup(outline, purple, yellow)
    g.outline, g.purple, g.yellow = outline, purple, yellow
    return g


def shimmer(group, period=4.0):
    clock = [0.0]
    ks = list(group.family_members_with_points())

    def up(m, dt):
        clock[0] += dt
        for i, k in enumerate(ks):
            k.set_fill(opacity=.82 + .13 * np.sin(TAU * clock[0] / period + i * 1.7))
    group.add_updater(up)


# ================================================================ scenes

class S00Title(TitleCard):
    TITLE = "Crosses and Cells"
    LESSON = "The Chi-Square Test"

    def construct(self):
        ear = corn(9.5, 3.4, 18, 7).set_opacity(.16).move_to([0, -.2, 0])
        sch = label("schematic", -4.9, -2.65, 24)
        self.add(ear, sch)
        title = T(self.TITLE, 52, font=TITLE_FONT).move_to([0, .28, 0])
        lesson = label(self.LESSON.upper(), 0, 1.05, 24)
        rule = Line([-1.2, -.45, 0], [1.2, -.45, 0], color=GOLD, stroke_width=4)
        self.play(FadeIn(title), FadeIn(lesson), GrowFromCenter(rule), run_time=.65)
        self.wait(.85)
        self.play(FadeOut(VGroup(title, lesson, rule)), run_time=.5)


def hook_state():
    ear = corn(12.2, 4.5, 23, 9).move_to([0, -.6, 0])
    sch = label("schematic", -5.0, -3.45, 24)
    top = label("3 : 1 predicts 300 purple", -.2, 3.2, 44)
    counter = label("291 purple", -.9, 2.3, 46, BLUE, True)
    q = label("?", 2.35, 2.3, 60)
    return ear, sch, top, counter, q


class S01Hook(SpokenScene):
    def construct(self):
        ear, sch, top, counter, q = hook_state()
        self.add(sch)
        self.play(FadeIn(ear[0]), LaggedStart(*[FadeIn(k) for k in ear.purple], lag_ratio=.006),
                  LaggedStart(*[FadeIn(k) for k in ear.yellow], lag_ratio=.01), FadeIn(top), run_time=1.6)
        shimmer(ear.purple); shimmer(ear.yellow)
        self.at("300 purple")
        self.play(ear.purple.animate.set_stroke(TEXT, width=2.5, opacity=1), run_time=.6)
        self.at("It has")
        self.play(ear.purple.animate.set_stroke(opacity=0, width=0), FadeIn(counter, shift=UP * .15), run_time=.6)
        self.at("in trouble")
        self.play(FadeIn(q, scale=1.3), run_time=.5)
        self.play(Indicate(q, color=TEXT, scale_factor=1.25), run_time=.8)
        self.finish()


class S02Null(SpokenScene):
    def construct(self):
        ear, sch, top, counter, q = hook_state()
        self.add(ear, sch, top, counter, q)
        shimmer(ear.purple); shimmer(ear.yellow)
        self.at("The ear holds")
        t400 = label("400 kernels; Aa × Aa, purple dominant", 0, 3.45, 32)
        self.play(FadeOut(top), FadeOut(counter), FadeOut(q), FadeIn(t400), run_time=.55)
        self.at("with purple dominant")
        self.play(Indicate(ear.purple, color=PURPLE_K, scale_factor=1.02), run_time=.8)
        b = corn_bars("large")
        self.at("So the null")
        ear.purple.clear_updaters(); ear.yellow.clear_updaters()
        self.play(ReplacementTransform(ear.purple, b.bars[0]), ReplacementTransform(ear.yellow, b.bars[1]),
                  FadeOut(ear.outline), FadeOut(sch), FadeIn(b.axes), FadeIn(b.names), run_time=1.1)
        self.play(FadeIn(b.numbers), run_time=.3)
        self.at("simple model")
        self.play(*[Create(g) for g in b.ghosts], FadeIn(b.ghost_lbls), run_time=.8)
        for g in b.ghosts:
            breathe(g)
        self.at("3 to 1")
        text = label("null hypothesis: 3 : 1; gaps are chance", 0, 2.75, 30)
        border = DashedVMobject(SurroundingRectangle(text, buff=.2, color=TEXT), num_dashes=50)
        self.play(Create(border), FadeIn(text), run_time=.7)
        self.at("any gap")
        self.play(Indicate(text, color=TEXT, scale_factor=1.04), run_time=.7)
        self.finish()


def term_row(bars, y, size=24):
    """The (o − e)² / e formula under each bar, in TEAL."""
    out = VGroup()
    for x, o, e in zip(bars.xs, bars.obs, bars.exp):
        out.add(label(f"({o} − {e})² / {e}", x, y, size, TEAL, True))
    return out


def blocks(bars, hs, base=-3.7, w=1.2):
    return VGroup(*[Rectangle(width=w, height=h, stroke_color=TEAL, stroke_width=2, fill_color=TEAL, fill_opacity=.55)
                    .move_to([x, base + h / 2, 0]) for x, h in zip(bars.xs, hs)])


def corn_mid_state():
    b = corn_bars("mid")
    return b


class S03Terms(SpokenScene):
    def construct(self):
        old = corn_bars("large")
        t400 = label("400 kernels; Aa × Aa, purple dominant", 0, 3.45, 32)
        text = label("null hypothesis: 3 : 1; gaps are chance", 0, 2.75, 30)
        border = DashedVMobject(SurroundingRectangle(text, buff=.2, color=TEXT), num_dashes=50)
        self.add(old.all, old.ghost_lbls, t400, text, border)
        b = corn_bars("mid")
        morph(self, old, b, .9, extra=[FadeOut(t400), FadeOut(text), FadeOut(border)])
        for g in b.ghosts:
            breathe(g)
        self.play(LaggedStart(*[Create(g) for g in b.gaps], lag_ratio=.3), run_time=.8)
        self.at("same nine")
        self.play(Indicate(b.gaps, color=ORANGE, scale_factor=1.1), run_time=.8)
        self.at("each term divides")
        f = term_row(b, -1.95)
        self.play(FadeIn(f), run_time=.7)
        self.at("expected count")
        bl = blocks(b, (.35, .35))
        res = VGroup(*[label(f"{t:.2f}", x + 1.35, -3.55, 34, TEAL, True)
                       for x, t in zip(b.xs, chi_terms(b.obs, b.exp))])
        self.play(FadeIn(bl, shift=UP * .2), run_time=.6)
        self.at("three times")
        big = blocks(b, (.35, 1.05))
        self.play(Transform(bl, big), FadeIn(res), run_time=.9)
        self.at("small class")
        self.play(Indicate(bl[1], color=TEAL, scale_factor=1.12), Indicate(b.names[1], color=TEXT), run_time=.8)
        self.finish()


def corn_term_state():
    b = corn_bars("mid")
    f = term_row(b, -1.95)
    bl = blocks(b, (.35, 1.05))
    res = VGroup(*[label(f"{t:.2f}", x + 1.35, -3.55 + (0 if i == 0 else .35), 34, TEAL, True)
                   for i, (x, t) in enumerate(zip(b.xs, chi_terms(b.obs, b.exp)))])
    return b, f, bl, res


def corn_ruler():
    return Ruler(8, 3.84, 6.63, y=-3.0, top=-1.1)


def corn_title():
    return label("400 kernels · expected 300 and 100", -3.4, 3.62, 24)


class S04Verdict(SpokenScene):
    def construct(self):
        b, f, bl, res = corn_term_state()
        self.add(b.all, b.gaps, f, bl, res)
        for g in b.ghosts:
            breathe(g)
        self.at("Together they")
        value = label("χ² = 1.08", 0, -2.4, 44, TEAL, True)
        self.play(ReplacementTransform(VGroup(f, bl, res), value), run_time=.9)
        u = corn_bars("up")
        r = corn_ruler()
        card = ap_card("1 degree of freedom", "3.84", "6.63")
        morph(self, b, u, 1.0, extra=[FadeOut(b.gaps), FadeIn(corn_title()), Create(r.axis), FadeOut(value)])
        self.at("gold line")
        self.play(Create(r.gold), FadeIn(r.zone), FadeIn(r.rare), FadeIn(card), run_time=.6)
        marker = r.marker(0, "χ² = 0.00", cap_x=-3.6)
        self.play(FadeIn(marker), run_time=.2)
        self.play(Transform(marker, r.marker(1.08, "χ² = 1.08", cap_x=-3.3)), run_time=1.3)
        self.at("Fail to reject")
        st = stamp("fail to reject the null", -3.7, -.3)
        self.play(FadeIn(st, scale=1.08), run_time=.55)
        self.at("A miss of 9")
        self.play(Indicate(u.bars, color=BLUE, scale_factor=1.04), run_time=.8)
        self.at("all the time")
        self.play(Indicate(r.rare, color=RED, scale_factor=1.06), run_time=.8)
        self.finish()


def corn_verdict_state(scene):
    u = corn_bars("up")
    r = corn_ruler()
    card = ap_card("1 degree of freedom", "3.84", "6.63")
    marker = r.marker(1.08, "χ² = 1.08", cap_x=-3.3)
    st = stamp("fail to reject the null", -3.7, -.3)
    title = corn_title()
    scene.add(u.all, r.axis, r.gold, r.zone, r.rare, card, marker, st, title)
    return u, r, card, marker, st, title


def cross_title():
    return VGroup(T("AaBb", 38), T("×", 38), T("aabb (testcross)", 38)).arrange(RIGHT, buff=.3).move_to([0, 3.5, 0])


class S05Testcross(SpokenScene):
    def construct(self):
        u, r, card, marker, st, title = corn_verdict_state(self)
        b = cross_bars("large")
        self.at("Now a test")
        self.play(FadeOut(VGroup(u.all, r.axis, r.gold, r.zone, r.rare, card, marker, st, title)), run_time=.8)
        ct = cross_title()
        self.at("test cross")
        self.play(FadeIn(ct, shift=DOWN * .15), run_time=.6)
        self.at("heterozygous")
        chip_l, chip_r, times = parent_chips()
        self.play(FadeIn(chip_l, shift=RIGHT * .3), Indicate(ct[0], color=TEXT, scale_factor=1.15), run_time=.9)
        self.at("crossed with")
        note = label("A and B came from one parent; a and b from the other", 0, 2.9, 26)
        self.play(FadeIn(note), FadeIn(times), run_time=.6)
        self.at("one that is recessive")
        self.play(FadeIn(chip_r, shift=LEFT * .3), Indicate(ct[2], color=TEXT, scale_factor=1.08), run_time=.9)
        self.at("genes assort")
        nl = label("null: 1 : 1 : 1 : 1, independent assortment", 0, 2.2, 28)
        border = DashedVMobject(SurroundingRectangle(nl, buff=.18, color=TEXT), num_dashes=50)
        self.play(Create(border), FadeIn(nl), run_time=.7)
        self.at("four classes")
        slots = VGroup(*[RoundedRectangle(width=1.4, height=.2, corner_radius=.08, stroke_color=GREY, stroke_width=2)
                         .move_to([x, b.y0 + .1, 0]) for x in b.xs])
        self.play(FadeOut(VGroup(chip_l, chip_r, times)), FadeIn(b.axes), FadeIn(slots), FadeIn(b.names), run_time=.8)
        self.at("equally common")
        self.play(*[Create(g) for g in b.ghosts], FadeIn(b.ghost_lbls), run_time=.8)
        for g in b.ghosts:
            breathe(g)
        self.play(Indicate(b.ghosts, color=TEXT, scale_factor=1.03), run_time=.7)
        self.finish()


def parent_chips():
    def chip_(x, geno, cap):
        box = RoundedRectangle(width=5.4, height=3.3, corner_radius=.3, stroke_color=TEXT, stroke_width=3,
                               fill_color=TEXT, fill_opacity=.05).move_to([x, -.2, 0])
        return VGroup(box, label(geno, x, .45, 72, TEXT), label(cap, x, -1.05, 30))
    left = chip_(-3.4, "AaBb", "heterozygous for\ntwo genes")
    right = chip_(3.4, "aabb", "recessive for both")
    return left, right, label("×", 0, -.2, 72)


def cross_header():
    ct = cross_title()
    note = label("A and B came from one parent; a and b from the other", 0, 2.9, 26)
    nl = label("null: 1 : 1 : 1 : 1, independent assortment", 0, 2.2, 28)
    border = DashedVMobject(SurroundingRectangle(nl, buff=.18, color=TEXT), num_dashes=50)
    return VGroup(ct, note, nl, border)


class S06Bars(SpokenScene):
    def construct(self):
        b = cross_bars("large")
        slots = VGroup(*[RoundedRectangle(width=1.4, height=.2, corner_radius=.08, stroke_color=GREY, stroke_width=2)
                         .move_to([x, b.y0 + .1, 0]) for x in b.xs])
        head = cross_header()
        self.add(b.axes, b.names, b.ghosts, b.ghost_lbls, slots, head)
        for g in b.ghosts:
            breathe(g)
        self.play(FadeOut(slots), LaggedStart(*[GrowFromEdge(x, DOWN) for x in b.bars], lag_ratio=.12), run_time=1.5)
        self.play(FadeIn(b.numbers), run_time=.4)
        self.at("Two classes")
        self.play(LaggedStart(*[Create(g) for g in b.gaps], lag_ratio=.2), run_time=1.0)
        self.play(Indicate(VGroup(b.bars[0], b.bars[1]), color=BLUE, scale_factor=1.04), run_time=.8)
        self.at("The other two")
        self.play(Indicate(VGroup(b.bars[2], b.bars[3]), color=BLUE, scale_factor=1.06), run_time=.8)
        self.finish()


def question_card():
    return stamp("Four classes, 400 offspring.\nDegrees of freedom: 3, or 399?", 0, 2.85, TEXT, 32)


def cross_gap_state(scene, with_head=True):
    b = cross_bars("large")
    scene.add(b.all, b.ghost_lbls, b.gaps)
    for g in b.ghosts:
        breathe(g)
    return b


class S07Predict(SpokenScene):
    def construct(self):
        b = cross_gap_state(self)
        head = cross_header()
        self.add(head)
        self.at("Before the verdict")
        q = question_card()
        self.play(FadeOut(head), FadeIn(q), run_time=.7)
        self.at("find the degrees")
        self.play(Indicate(q[1], color=TEXT, scale_factor=1.03), run_time=.7)
        self.at("Four classes")
        self.play(Indicate(b.bars, color=BLUE, scale_factor=1.03), run_time=.8)
        self.at("400 offspring")
        self.play(Indicate(b.numbers, color=TEXT, scale_factor=1.1), run_time=.7)
        self.at("Is it")
        self.play(Indicate(q, color=TEXT, scale_factor=1.06), run_time=.8)
        self.at("399")
        self.play(Indicate(q[1], color=GOLD, scale_factor=1.04), run_time=.8)
        self.finish()


class S08Pause(Scene):
    def construct(self):
        self.camera.background_color = BG
        b = cross_gap_state(self)
        q = question_card()
        self.add(q)
        tracker = ValueTracker(.001)
        centre = np.array([5.9, 2.85, 0.])
        ring = Circle(radius=.45, stroke_color=GREY, stroke_width=3).move_to(centre)
        arc = always_redraw(lambda: Arc(radius=.45, start_angle=PI / 2, angle=-TAU * tracker.get_value(),
                                        stroke_color=TEXT, stroke_width=6, arc_center=centre))
        self.add(ring, arc)
        self.play(tracker.animate.set_value(1), run_time=5, rate_func=linear)


def ruler20(second=True):
    return Ruler(20, 7.81, 11.34, y=-3.2, top=-2.1, crit_label="critical value 7.81\n(3 degrees of freedom)", rare_right=True)


class S09Reveal(SpokenScene):
    def construct(self):
        old = cross_bars("large")
        self.add(old.all, old.ghost_lbls, old.gaps)
        for g in old.ghosts:
            breathe(g)
        q = question_card()
        ring = Circle(radius=.45, stroke_color=TEXT, stroke_width=6).move_to([5.9, 2.85, 0])
        self.add(q, ring)
        u = cross_bars("up")
        self.at("3.")
        morph(self, old, u, 1.1, extra=[FadeOut(q), FadeOut(ring), FadeOut(old.gaps)])
        self.at("number of categories")
        df = label("degrees of freedom = 4 − 1 = 3", -2.4, -.65, 34)
        self.play(Write(df), run_time=1.0)
        self.at("number of offspring")
        n399 = label("399", 3.2, -.65, 38, TEXT, True)
        self.play(FadeIn(n399, shift=UP * .15), run_time=.5)
        self.at("never enters")
        strike = Line(n399.get_left() + LEFT * .1, n399.get_right() + RIGHT * .1, color=RED, stroke_width=5)
        strike.layout_ok = "covered"
        tag = label("not sample size − 1", 3.2, -1.2, 24, RED)
        self.play(Create(strike), FadeIn(tag), run_time=.6)
        self.at("With three degrees")
        r0 = Ruler(20, 3.84, None, y=-3.2, top=-2.1, crit_label="critical value 3.84")
        r1 = ruler20()
        card = ap_card("3 degrees of freedom", "7.81", "11.34", 3.55, 2.2)
        self.play(Create(r0.axis), FadeIn(r0.zone), FadeIn(r0.rare), Create(r0.gold), FadeIn(card), run_time=1.0)
        self.at("gold line moves")
        self.play(Transform(r0.gold, r1.gold), Transform(r0.zone, r1.zone), r0.rare.animate.move_to(r1.rare), run_time=1.3)
        self.at("out to")
        self.play(Create(r1.second), run_time=.7)
        self.finish()


def reveal_state(scene):
    u = cross_bars("up")
    r = ruler20()
    card = ap_card("3 degrees of freedom", "7.81", "11.34", 3.55, 2.2)
    scene.add(u.all, r.axis, r.zone, r.rare, r.gold, r.second, card)
    for g in u.ghosts:
        breathe(g)
    return u, r, card


class S10Reject(SpokenScene):
    def construct(self):
        u, r, card = reveal_state(self)
        df = label("degrees of freedom = 4 − 1 = 3", -2.4, -.65, 34)
        n399 = label("399", 3.2, -.65, 38, TEXT, True)
        strike = Line(n399.get_left() + LEFT * .1, n399.get_right() + RIGHT * .1, color=RED, stroke_width=5)
        strike.layout_ok = "covered"
        tag = label("not sample size − 1", 3.2, -1.2, 24, RED)
        self.add(df, n399, strike, tag)
        self.at("Chi")
        terms = VGroup(*[label(f"{t:.2f}", x, -.6, 30, TEAL, True)
                         for x, t in zip(u.xs, chi_terms(u.obs, u.exp))])
        self.play(FadeOut(VGroup(df, n399, strike, tag)), FadeIn(terms, shift=UP * .15), run_time=.9)
        self.at("over 150")
        value = label("χ² = 151.54", -2.4, -.6, 40, TEAL, True)
        self.play(ReplacementTransform(terms, value), run_time=.9)
        self.at("It flies")
        marker = r.marker(0, "χ² = 0.00", cap_x=-3.0)
        self.play(FadeIn(marker), run_time=.2)
        end = r.marker(20, None)
        arrow = label("151.54 →", 5.45, -3.2 + .88, 28, TEAL, True)
        arrow.add_background_rectangle(color=BG, opacity=1, buff=.08)
        self.play(Transform(marker, end), FadeIn(arrow), run_time=1.8, rate_func=smooth)
        self.at("reject the null")
        st = stamp("reject the null (p < 0.01)", 3.3, .3, RED)
        self.play(FadeIn(st, scale=1.08), run_time=.55)
        self.at("even at")
        self.play(Indicate(r.second, color=GOLD, scale_factor=1.05), run_time=.8)
        self.finish()


class S11Why(SpokenScene):
    def construct(self):
        u, r, card = reveal_state(self)
        value = label("χ² = 151.54", -2.4, -.6, 40, TEAL, True)
        end = r.marker(20, None)
        arrow = label("151.54 →", 5.45, -3.2 + .88, 28, TEAL, True)
        arrow.add_background_rectangle(color=BG, opacity=1, buff=.08)
        st = stamp("reject the null (p < 0.01)", 3.3, .3, RED)
        self.add(value, end, arrow, st)
        big = cross_bars("large")
        small = stamp("reject the null", -4.6, 3.45, RED, 24)
        self.at("rejecting only")
        self.play(FadeOut(VGroup(r.axis, r.zone, r.rare, r.gold, r.second, card, value, end, arrow), shift=DOWN * 1.2),
                  ReplacementTransform(st, small), run_time=.8)
        morph(self, u, big, 1.0)
        for g in big.ghosts:
            breathe(g)
        q = label("?", -.9, 2.6, 110)
        self.at("fits poorly")
        self.play(FadeIn(q, scale=1.3), run_time=.6)
        self.at("say why")
        why = label("why?", 1.2, 2.6, 52)
        self.play(FadeIn(why, shift=LEFT * .2), run_time=.5)
        self.at("The biology")
        self.play(Indicate(VGroup(q, why), color=TEXT, scale_factor=1.1), run_time=.9)
        self.finish()


def why_state(scene):
    b = cross_bars("large")
    small = stamp("reject the null", -4.6, 3.45, RED, 24)
    q = label("?", -.9, 2.6, 110)
    why = label("why?", 1.2, 2.6, 52)
    scene.add(b.all, small, q, why)
    for g in b.ghosts:
        breathe(g)
    return b, small, q, why


def link_extras(left):
    par = VGroup(Line([left.xs[0] - .6, -3.1, 0], [left.xs[1] + .6, -3.1, 0], color=TEXT, stroke_width=3),
                 label("parental", (left.xs[0] + left.xs[1]) / 2, -3.5, 26))
    rec = VGroup(Line([left.xs[2] - .6, -3.1, 0], [left.xs[3] + .6, -3.1, 0], color=TEXT, stroke_width=3),
                 label("recombinant", (left.xs[2] + left.xs[3]) / 2, -3.5, 26))
    return par, rec


def rod():
    body = RoundedRectangle(width=.8, height=4.0, corner_radius=.4, stroke_color=BLUE, stroke_width=4,
                            fill_color=BLUE, fill_opacity=.15).move_to([3.6, .55, 0])
    ba = Rectangle(width=.8, height=.24, stroke_width=0, fill_color=TEXT, fill_opacity=.9).move_to([3.6, 1.2, 0])
    bb = Rectangle(width=.8, height=.24, stroke_width=0, fill_color=TEXT, fill_opacity=.9).move_to([3.6, .6, 0])
    la = label("A", 4.35, 1.2, 32)
    lb = label("B", 4.35, .6, 32)
    return VGroup(body), VGroup(ba, bb, la, lb)


class S12Linkage(SpokenScene):
    def construct(self):
        b, small, q, why = why_state(self)
        left = cross_bars("left")
        self.play(FadeOut(VGroup(q, why)), run_time=.2)
        morph(self, b, left, 1.0, extra=[small.animate.move_to([-4.6, 3.45, 0])])
        for g in left.ghosts:
            breathe(g)
        self.at("too common")
        ring = VGroup(*[left.bars[i].copy().set_fill(opacity=0).set_stroke(TEXT, width=5) for i in (0, 1)])
        self.play(Create(ring), Indicate(VGroup(left.bars[0], left.bars[1]), color=TEXT, scale_factor=1.04), run_time=.9)
        par, rec = link_extras(left)
        self.at("parental")
        self.play(FadeIn(par), FadeIn(rec), run_time=.7)
        self.at("pairings this plant")
        self.play(Indicate(par, color=TEXT, scale_factor=1.1), run_time=.8)
        self.at("two genes")
        body, bands = rod()
        sch = label("schematic", 3.6, 3.0, 24)
        self.play(FadeIn(body), FadeIn(sch), run_time=.7)
        self.at("sit close")
        self.play(FadeIn(bands), run_time=.7)
        self.at("on one chromosome")
        one = label("one chromosome", 3.6, -1.75, 28)
        self.play(FadeIn(one), run_time=.5)
        self.at("consistent with")
        cons = label("consistent with linkage\n(not proven)", 3.6, -2.75, 28)
        self.play(FadeIn(cons), run_time=.6)
        self.play(Indicate(cons, color=TEXT, scale_factor=1.05), run_time=.8)
        self.finish()


# ---------------------------------------------------------------- root-tip cells (schematic)

def cell_field(cx, n_mit, seed):
    rng = random.Random(seed)
    cols, rows, s = 8, 5, .72
    idx = set(rng.sample(range(cols * rows), n_mit))
    cells, mit = VGroup(), VGroup()
    for i in range(cols * rows):
        r_, c_ = divmod(i, cols)
        x, y = cx + (c_ - (cols - 1) / 2) * s, .4 + ((rows - 1) / 2 - r_) * s
        sq = Square(side_length=s * .9, stroke_color=TEXT, stroke_width=2, fill_color=TEXT, fill_opacity=.05).move_to([x, y, 0])
        if i in idx:
            rods = VGroup(*[Line([-.16 + k * .16, -.14, 0], [-.16 + k * .16 + .02, .14, 0], color=TEXT, stroke_width=5)
                            for k in range(3)]).move_to([x, y, 0])
            c = VGroup(sq, rods)
            mit.add(c)
        else:
            c = VGroup(sq, Dot(radius=.09, color=TEXT).set_opacity(.45).move_to([x, y, 0]))
        cells.add(c)
    f = VGroup(cells)
    f.cells, f.mit = cells, mit
    return f


def cells_state(scene):
    cf = cell_field(-3.5, 6, 11)
    tf = cell_field(3.5, 10, 12)
    t1 = label("control (water)", -3.5, 2.85, 32)
    t2 = label("treated (test solution)", 3.5, 2.85, 32)
    sch = label("schematic: 40 cells drawn in each sample", 0, -3.45, 24)
    return cf, tf, t1, t2, sch


class S13Cells(SpokenScene):
    def construct(self):
        b, small, q, why = (None,) * 4
        # Carry the cross frame out.
        left = cross_bars("left")
        par, rec = link_extras(left)
        body, bands = rod()
        ring = VGroup(*[left.bars[i].copy().set_fill(opacity=0).set_stroke(TEXT, width=5) for i in (0, 1)])
        sm = stamp("reject the null", -4.6, 3.45, RED, 24)
        one = label("one chromosome", 3.6, -1.75, 28)
        cons = label("consistent with linkage\n(not proven)", 3.6, -2.75, 28)
        sch0 = label("schematic", 3.6, 3.0, 24)
        old = VGroup(left.all, ring, par, rec, body, bands, one, cons, sch0, sm)
        self.add(old)
        cf, tf, t1, t2, sch = cells_state(self)
        self.at("Same test")
        self.play(FadeOut(old), FadeIn(cf), FadeIn(tf), FadeIn(t1), FadeIn(t2), FadeIn(sch), run_time=1.0)
        self.at("Students stain")
        self.play(LaggedStart(*[Indicate(c, color=TEXT, scale_factor=1.15) for c in cf.cells[:8]], lag_ratio=.12), run_time=1.2)
        self.at("count cells")
        self.play(LaggedStart(*[Indicate(c, color=TEXT, scale_factor=1.15) for c in tf.cells[:8]], lag_ratio=.12), run_time=1.2)
        self.at("Tips kept")
        self.play(LaggedStart(*[Indicate(c, color=BLUE, scale_factor=1.4) for c in cf.mit], lag_ratio=.15), run_time=1.3)
        k1 = label("30 of 200 in mitosis", -3.5, -2.5, 32, BLUE)
        self.play(FadeIn(k1, shift=UP * .15), run_time=.5)
        self.at("Tips soaked")
        self.play(LaggedStart(*[Indicate(c, color=BLUE, scale_factor=1.4) for c in tf.mit], lag_ratio=.12), run_time=1.5)
        k2 = label("48 of 200 in mitosis", 3.5, -2.5, 32, BLUE)
        self.play(FadeIn(k2, shift=UP * .15), run_time=.5)
        self.finish()


class S14CellsNull(SpokenScene):
    def construct(self):
        cf, tf, t1, t2, sch = cells_state(self)
        k1 = label("30 of 200 in mitosis", -3.5, -2.5, 32, BLUE)
        k2 = label("48 of 200 in mitosis", 3.5, -2.5, 32, BLUE)
        self.add(cf, tf, t1, t2, sch, k1, k2)
        b = cells_bars("large")
        self.at("The null says")
        self.play(FadeOut(VGroup(cf, tf, t1, t2, sch, k1, k2)), FadeIn(b.axes), FadeIn(b.names), FadeIn(b.groups),
                  LaggedStart(*[GrowFromEdge(x, DOWN) for x in b.bars], lag_ratio=.1), run_time=.9)
        self.play(FadeIn(b.numbers), run_time=.3)
        nl = label("null: no change in share", 0, 2.6, 30)
        border = DashedVMobject(SurroundingRectangle(nl, buff=.18, color=TEXT), num_dashes=40)
        self.at("changes nothing")
        self.play(Create(border), FadeIn(nl), run_time=.7)
        self.at("share one proportion")
        self.play(Indicate(VGroup(b.bars[1], b.bars[3]), color=BLUE, scale_factor=1.05), run_time=.8)
        self.at("pools all")
        tag = label("pooled: 78 of 400\nin mitosis (19.5%)", 0, -.3, 28)
        self.play(FadeIn(tag, scale=.95), run_time=.7)
        self.at("expected counts")
        legend = label("dashed lines = expected (pooled)", 0, 3.45, 28)
        self.play(*[Create(g) for g in b.ghosts], FadeIn(legend), run_time=.6)
        for g in b.ghosts:
            breathe(g)
        nums = VGroup(*[label(str(e), x - .55 - .42, b.p.pt(e)[1], 24, TEXT, True)
                        for x, e in zip(b.xs, b.exp)])
        self.play(FadeIn(nums), run_time=.3)
        self.at("for both groups")
        self.play(Indicate(b.ghosts, color=TEXT, scale_factor=1.03), run_time=.8)
        self.finish()


def cells_ruler():
    return Ruler(14, 3.84, 6.63, y=-3.2, top=-1.85, rare_right=True)


def cells_terms(u, y=-.7):
    return VGroup(*[label(f"{t:.2f}", x, y, 32, TEAL, True) for x, t in zip(u.xs, chi_terms(u.obs, u.exp))])


class S15CellsVerdict(SpokenScene):
    def construct(self):
        b = cells_bars("large")
        nl = label("null: no change in share", 0, 2.6, 30)
        border = DashedVMobject(SurroundingRectangle(nl, buff=.18, color=TEXT), num_dashes=40)
        tag = label("pooled: 78 of 400\nin mitosis (19.5%)", 0, -.3, 28)
        legend = label("dashed lines = expected (pooled)", 0, 3.45, 28)
        nums = VGroup(*[label(str(e), x - .55 - .42, b.p.pt(e)[1], 24, TEXT, True) for x, e in zip(b.xs, b.exp)])
        self.add(b.all, b.groups, nl, border, tag, legend, nums)
        for g in b.ghosts:
            breathe(g)
        u = cells_bars("up")
        r = cells_ruler()
        terms = cells_terms(u)
        self.at("Now chi")
        self.play(FadeOut(VGroup(nl, border, tag, legend, nums)), LaggedStart(*[Create(g) for g in b.gaps], lag_ratio=.2), run_time=1.2)
        self.at("one term")
        self.play(Indicate(b.gaps, color=ORANGE, scale_factor=1.08), run_time=.9)
        self.at("four boxes")
        morph(self, b, u, 1.0, groups=True,
              extra=[FadeOut(b.gaps), LaggedStart(*[FadeIn(t, shift=UP * .12) for t in terms], lag_ratio=.2)])
        self.at("add to")
        value = label("χ² = 5.16", 0, -1.35, 40, TEAL, True)
        self.play(FadeIn(value, scale=1.1), Indicate(terms, color=TEAL, scale_factor=1.08), FadeIn(r.axis), run_time=.9)
        marker = r.marker(0, "χ² = 0.00", cap_x=-3.6, size=26)
        self.play(FadeIn(marker), run_time=.3)
        self.play(Transform(marker, r.marker(5.16, "χ² = 5.16", cap_x=-1.465, size=26)), run_time=1.4)
        self.at("Two outcome")
        df = label("degrees of freedom\n2 outcome categories − 1 = 1", 3.2, -.85, 28)
        self.play(FadeOut(terms), FadeOut(value), run_time=.35)
        self.play(FadeIn(df, shift=UP * .12), run_time=.5)
        self.at("gold line")
        self.play(Create(r.gold), FadeIn(r.zone), FadeIn(r.rare), run_time=.8)
        self.at("stricter one")
        self.play(Create(r.second), run_time=.7)
        self.play(Indicate(r.second, color=GOLD, scale_factor=1.06), run_time=.6)
        self.at("Reject the null")
        st = stamp("reject the null\n0.01 < p < 0.05", -4.85, -2.35, RED, 26)
        self.play(FadeIn(st, scale=1.08), run_time=.6)
        self.at("treated tips")
        self.play(Indicate(VGroup(u.bars[1], u.bars[3]), color=BLUE, scale_factor=1.06), run_time=.9)
        self.at("than chance")
        self.play(Indicate(u.bars[3], color=BLUE, scale_factor=1.1), run_time=.8)
        self.finish()


def cells_final_state(scene, caption="χ² = 5.16", cap_x=-1.465, cap_dy=.88):
    u = cells_bars("up")
    r = cells_ruler()
    marker = r.marker(5.16, caption, cap_x=cap_x, cap_dy=cap_dy, size=26 if "\n" not in caption else 22, mono="\n" not in caption)
    df = label("degrees of freedom\n2 outcome categories − 1 = 1", 3.2, -.85, 28)
    stp = stamp("reject the null\n0.01 < p < 0.05", -4.85, -2.35, RED, 26)
    scene.add(u.all, u.groups, r.axis, r.zone, r.rare, r.gold, r.second, marker, df, stp)
    for g in u.ghosts:
        breathe(g)
    return u, r, marker, df, stp


class S16Caveat(SpokenScene):
    def construct(self):
        u, r, marker, df, stp = cells_final_state(self)
        self.at("One caution")
        self.play(Indicate(stp, color=RED, scale_factor=1.03), FadeOut(df), FadeOut(r.rare),
                  FadeOut(r.gold[2]), FadeOut(r.second[2]), run_time=.8)
        self.at("shortcut")
        tag = label("control: 15% in mitosis", -3.65, -.6, 28, BLUE)
        self.play(FadeIn(tag, shift=UP * .12), run_time=.7)
        self.at("treated tips alone")
        self.play(Indicate(VGroup(u.bars[2], u.bars[3]), color=BLUE, scale_factor=1.05), run_time=.8)
        self.at("known exactly")
        wob = Rectangle(width=1.5, height=.4, stroke_color=BLUE, stroke_width=3, fill_color=BLUE, fill_opacity=.15)
        wob.move_to([u.xs[1], u.p.pt(30)[1], 0])
        est = label("an estimate too", .2, u.p.pt(30)[1], 28)
        self.play(FadeIn(wob), FadeIn(est), run_time=.7)
        self.play(Indicate(wob, color=BLUE, scale_factor=1.35), run_time=.9)
        self.at("more than doubles")
        short = r.marker(12.71, "shortcut (control as expected)\n12.71", cap_x=3.9, hollow=True, cap_dy=1.0, size=24, mono=False)
        self.play(FadeIn(short, shift=DOWN * .3), run_time=.9)
        ov = label("overstates the evidence", 3.9, -1.45, 28)
        self.play(FadeIn(ov), run_time=.5)
        self.at("Pool the groups")
        pooled = r.marker(5.16, "pooled (lab manual)\nχ² = 5.16", cap_x=-1.465, cap_dy=1.95, size=22, mono=False)
        self.play(Transform(marker, pooled), run_time=.8)
        self.at("which expected counts")
        self.play(Indicate(marker, color=TEAL, scale_factor=1.06), run_time=.9)
        self.finish()


def ring_loop(cx, cy, arc_deg, n_dots, label_txt, phase):
    R = 1.9
    ringline = Circle(radius=R, stroke_color=TEXT, stroke_width=4).move_to([cx, cy, 0])
    mit = Arc(radius=R, start_angle=PI / 2 - np.radians(arc_deg), angle=np.radians(arc_deg), stroke_color=BLUE,
              stroke_width=14, arc_center=[cx, cy, 0])
    dots = VGroup(*[Dot(radius=.12, color=TEXT).move_to([cx + R * np.cos(a), cy + R * np.sin(a), 0])
                    for a in np.linspace(phase, phase + TAU, n_dots, endpoint=False)])
    for d in dots:
        d.add_updater(lambda m, dt, c=np.array([cx, cy, 0.]): m.rotate(-.55 * dt, about_point=c))
    name = label("mitosis", cx, cy + R + .42, 28, BLUE)
    cap = label(label_txt, cx, cy - R - .5, 32)
    return VGroup(ringline, mit, dots, name, cap)


def loops_state():
    a = ring_loop(-3.5, .35, 70, 9, "more cells enter", 0.2)
    bb = ring_loop(3.5, .35, 170, 6, "cells stay longer", 0.9)
    sch = label("schematic", 0, -3.5, 24)
    qm = label("?", 0, .35, 100)
    return a, bb, sch, qm


class S17Cause(SpokenScene):
    def construct(self):
        u, r, marker, df, stp = cells_final_state(self, "pooled (lab manual)\nχ² = 5.16", -1.465, 1.95)
        short = r.marker(12.71, "shortcut (control as expected)\n12.71", cap_x=3.9, hollow=True, cap_dy=1.0, size=24, mono=False)
        ov = label("overstates the evidence", 3.9, -1.45, 28)
        tag = label("control: 15% in mitosis", -3.65, -.6, 28, BLUE)
        self.add(short, ov, tag)
        lbls = (r.gold[2], r.second[2])
        r.gold.remove(lbls[0]); r.second.remove(lbls[1])
        self.remove(df, r.rare, *lbls)
        a, bb, sch, qm = loops_state()
        self.at("And the test")
        self.play(FadeOut(VGroup(u.all, u.groups, r.axis, r.zone, r.gold, r.second, marker, short, ov, stp, tag), shift=DOWN * .8),
                  run_time=.8)
        self.play(FadeIn(a), FadeIn(bb), FadeIn(sch), run_time=.8)
        self.at("why the share")
        self.play(FadeIn(qm, scale=1.3), run_time=.5)
        self.at("More cells")
        self.play(Indicate(a[1], color=BLUE, scale_factor=1.05), Indicate(a[4], color=TEXT, scale_factor=1.06), run_time=.9)
        self.at("or cells may")
        self.play(Indicate(bb[1], color=BLUE, scale_factor=1.05), Indicate(bb[4], color=TEXT, scale_factor=1.06), run_time=.9)
        self.at("staying in mitosis")
        self.play(Indicate(bb[3], color=BLUE, scale_factor=1.12), run_time=.8)
        self.finish()


ROWS = ["1. State the null hypothesis", "2. Expected counts", "3. χ² from counts",
        "4. Degrees of freedom = outcome categories − 1", "5. Compare at p = 0.05; say what it means"]


def icon(i, x, y):
    if i == 0:
        g = VGroup(
            RoundedRectangle(width=.9, height=.42, corner_radius=.2, stroke_color=TEXT, stroke_width=2.5).move_to([x, y, 0]),
            *[Dot(radius=.05, color=TEXT).move_to([x + dx, y, 0]) for dx in (-.25, 0, .25)])
    elif i == 1:
        g = VGroup(Rectangle(width=.7, height=.35, stroke_width=0, fill_color=BLUE, fill_opacity=.8).move_to([x, y - .12, 0]),
                   DashedLine([x - .5, y + .05, 0], [x + .5, y + .05, 0], color=TEXT, stroke_width=3, dash_length=.1))
    elif i == 2:
        g = Square(side_length=.4, stroke_color=TEAL, stroke_width=2, fill_color=TEAL, fill_opacity=.6).move_to([x, y, 0])
    elif i == 3:
        g = VGroup(RoundedRectangle(width=.9, height=.5, corner_radius=.1, stroke_color=TEXT, stroke_width=2.5).move_to([x, y, 0]),
                   label("4 − 1", x, y, 22))
    else:
        g = VGroup(Line([x - .5, y - .1, 0], [x + .5, y - .1, 0], color=TEXT, stroke_width=3),
                   Line([x + .15, y - .1, 0], [x + .15, y + .25, 0], color=GOLD, stroke_width=4),
                   Triangle(color=TEAL, fill_color=TEAL, fill_opacity=1).scale(.1).rotate(PI).move_to([x - .25, y + .05, 0]))
    return g


def routine_rows(ys, size=36):
    rows = VGroup()
    for i, (s, y) in enumerate(zip(ROWS, ys)):
        t = T(s, size)
        if t.width > 10.9:
            t.scale(10.9 / t.width)
        t.move_to([-5.35 + t.width / 2, y, 0])
        rows.add(VGroup(icon(i, -6.1, y), t))
    return rows


class S18Routine(SpokenScene):
    def construct(self):
        a, bb, sch, qm = loops_state()
        self.add(a, bb, sch, qm)
        ys = [2.3, 1.15, 0, -1.15, -2.3]
        rows = routine_rows(ys)
        nums = VGroup(*[label(f"{i + 1}", -6.1, y, 44, GREY) for i, y in enumerate(ys)])
        head = label("Every problem: the same five steps", 0, 3.4, 42)
        self.at("So")
        self.play(FadeOut(VGroup(a, bb, sch, qm)), FadeIn(head), run_time=.6)
        self.at("five steps")
        self.play(LaggedStart(*[FadeIn(n) for n in nums], lag_ratio=.2), Indicate(head, color=TEXT, scale_factor=1.04), run_time=1.0)
        cues = ["State the null", "expected counts", "Compute chi", "degrees of freedom", "Then compare"]
        for n, row, cue in zip(nums, rows, cues):
            self.at(cue)
            self.play(FadeOut(n), FadeIn(row[0]), Write(row[1]), run_time=1.0)
        self.finish()


class S19Idea(SpokenScene):
    def construct(self):
        ys = [2.3, 1.15, 0, -1.15, -2.3]
        rows = routine_rows(ys)
        head = label("Every problem: the same five steps", 0, 3.4, 42)
        self.add(rows, head)
        ys2 = [3.3, 2.4, 1.5, .6, -.3]
        new = routine_rows(ys2)
        r_st = stamp("reject: chance is a poor fit,\ncause still open", -3.4, -2.35, RED, 30)
        f_st = stamp("fail to reject: chance still\nenough, nothing proved", 3.4, -2.35, TEXT, 30)
        self.play(*[ReplacementTransform(a, b) for a, b in zip(rows, new)], FadeOut(head), FadeIn(r_st, scale=1.08), run_time=1.0)
        self.at("but the cause")
        self.play(Indicate(r_st, color=RED, scale_factor=1.04), run_time=.8)
        self.at("Fail to reject")
        self.play(FadeIn(f_st, scale=1.08), run_time=.6)
        self.at("nothing is proved")
        self.play(Indicate(f_st, color=TEXT, scale_factor=1.04), run_time=.8)
        self.finish()


class S20End(EndCard):
    LINE = "Chi-square tests chance; biology and further experiments name the cause."
