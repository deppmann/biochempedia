"""Chapter 1: What Chance Looks Like.

Shared series geometry and colours are documented in CHAPTERS.md. Plot is the
house-style, affine-coordinate helper used in population-growth/scenes.py.
All heights, gaps, terms, and markers derive from OBS; the chance plot is the
exact Binomial(60, 1/2) distribution. Critical values are AP table entries,
deliberately not unrounded software quantiles. No LaTeX or molecular drawings.
"""
from math import comb
from bp_style import *

ORANGE = "#F29E4C"
OBS = ((37, 23), (74, 46))
CRIT05, CRIT01 = 3.84, 6.63


def expected(obs):
    return np.full(len(obs), sum(obs) / len(obs))


def terms(obs):
    e = expected(obs)
    return (np.asarray(obs) - e) ** 2 / e


def chi2(obs):
    return float(sum(terms(obs)))


def label(s, x, y, size=28, color=TEXT, mono=False):
    return (M(s, size, color) if mono else T(s, size, color)).move_to([x, y, 0])


def stamp(s, x, y, color=TEXT, size=28):
    t = label(s, x, y, size, color)
    r = RoundedRectangle(width=t.width + .45, height=t.height + .34,
                         corner_radius=.12, stroke_color=color, stroke_width=2.5,
                         fill_color=BG, fill_opacity=1).move_to(t)
    return VGroup(r, t)


class Plot:
    """House-style axes, with an explicit data-to-scene transformation."""
    def __init__(self, box, xr, yr, xticks=(), yticks=()):
        self.x0, self.x1, self.y0, self.y1 = box
        self.xr, self.yr = xr, yr
        self.parts = VGroup(
            Line(self.pt(xr[0], yr[0]), self.pt(xr[1], yr[0]), color=GREY, stroke_width=2),
            Line(self.pt(xr[0], yr[0]), self.pt(xr[0], yr[1]), color=GREY, stroke_width=2))
        for v, s in xticks:
            p = self.pt(v, yr[0])
            self.parts.add(Line(p, p + DOWN * .1, color=GREY),
                           T(s, 24).next_to(p, DOWN, buff=.16))
        for v, s in yticks:
            p = self.pt(xr[0], v)
            self.parts.add(Line(p, p + LEFT * .1, color=GREY),
                           T(s, 24).next_to(p, LEFT, buff=.16))

    def pt(self, x, y):
        return np.array([self.x0 + (x-self.xr[0])/(self.xr[1]-self.xr[0])*(self.x1-self.x0),
                         self.y0 + (y-self.yr[0])/(self.yr[1]-self.yr[0])*(self.y1-self.y0), 0.])


class Counts:
    """Two counted choices; build at each size so labels never scale below 24."""
    def __init__(self, obs=OBS[0], mode="large", ghosts=False, gaps=False):
        self.obs = obs
        ymax = 45 if sum(obs) == 60 else 90
        if mode == "large":
            box, xs, width = (-5.45, 5.25, -2.4, 1.65), (-2.5, 2.5), 1.6
        elif mode == "hist":
            box, xs, width = (-5.75, -2.5, -2.4, 1.6), (-4.65, -3.0), .7
        elif mode == "upper":
            box, xs, width = (-5.8, -1.15, .95, 3.05), (-4.4, -2.25), .85
        else:  # prediction/reveal, with the shared ruler below
            box, xs, width = (-5.45, 5.25, -.65, 1.65), (-2.5, 2.5), 1.6
        self.mode, self.xs = mode, xs
        self.p = Plot(box, (0, 1), (0, ymax),
                      yticks=[(0, "0"), (ymax, str(ymax))])
        self.axes = self.p.parts
        if mode != "upper":
            self.axes.add(label("count", box[0]+.1, box[3]+.36, 24))
        self.bars, self.numbers, self.names = VGroup(), VGroup(), VGroup()
        self.ghosts, self.gaps = VGroup(), VGroup()
        self.gap_braces = VGroup()
        self.e = expected(obs)
        for i, (x, o, e) in enumerate(zip(xs, obs, self.e)):
            y = self.p.pt(0, o)[1]
            ye = self.p.pt(0, e)[1]
            bar = Rectangle(width=width, height=y-box[2], stroke_color=BLUE,
                            stroke_width=2, fill_color=BLUE, fill_opacity=.78)
            bar.move_to([x, (box[2]+y)/2, 0])
            self.bars.add(bar)
            nx, ny = x, y+.26
            if o < e and mode == "upper":
                nx, ny = x+.85, y-.05
            elif o < e and mode == "predict":
                nx, ny = x+1.35, y-.62
            self.numbers.add(label(str(o), nx, ny, 30, BLUE, True))
            self.names.add(label(("humid", "dry")[i], x, box[2]-.4, 28))
            ghost = DashedLine([x-width/2-.13, ye, 0], [x+width/2+.13, ye, 0],
                               color=TEXT, stroke_width=3, dash_length=.12)
            gg = VGroup(ghost)
            if mode in ("large", "predict"):
                gg.add(label(f"expected\n{e:.0f}", x-1.75, ye, 24))
            self.ghosts.add(gg)
            xb = x+width/2+.24
            bracket = VGroup(Line([xb, ye, 0], [xb, y, 0], color=ORANGE, stroke_width=4),
                             Line([xb-.12, ye, 0], [xb+.12, ye, 0], color=ORANGE, stroke_width=4),
                             Line([xb-.12, y, 0], [xb+.12, y, 0], color=ORANGE, stroke_width=4))
            signed = f"{o-e:+.0f}".replace("-", "−")
            self.gap_braces.add(bracket)
            self.gaps.add(VGroup(bracket, label(signed, xb+.58, (y+ye)/2, 28, ORANGE)))
        self.base = VGroup(self.axes, self.bars, self.numbers, self.names)
        self.all = VGroup(self.base)
        if ghosts:
            self.all.add(self.ghosts)
        if gaps:
            self.all.add(self.gaps)


def null_label(full=True):
    text = label("no preference; gaps are chance", 0, 2.62, 30)
    border = DashedVMobject(SurroundingRectangle(text, buff=.2, color=TEXT), num_dashes=45)
    g = VGroup(border, text)
    if full:
        g.add(label("null hypothesis", 0, 3.29, 28))
    return g


def hunch(x=3.45, y=2.6, small=False):
    # A thought bubble, not a statement of established preference.
    body = RoundedRectangle(width=5.25 if not small else 4.7, height=1.65,
                            corner_radius=.4, stroke_color=TEXT, stroke_width=2,
                            fill_color=BG, fill_opacity=1).move_to([x, y, 0])
    g = VGroup(body, label("alternative hypothesis", x, y+.46, 24),
               label("flies prefer humid", x, y, 28),
               label("no expected counts", x, y-.46, 24))
    g.add(Circle(.1, color=TEXT).move_to([x-1.9, y-1.0, 0]),
          Circle(.05, color=TEXT).move_to([x-2.1, y-1.25, 0]))
    return g


def fly():
    # A counted-choice cartoon; no sensory or behavioural mechanism implied.
    return VGroup(Ellipse(width=.15, height=.09, color=TEXT, fill_opacity=.5).shift(LEFT*.065+UP*.06),
                  Ellipse(width=.15, height=.09, color=TEXT, fill_opacity=.5).shift(RIGHT*.065+UP*.06),
                  Dot(radius=.055, color=TEXT),
                  Line([0, -.09, 0], [0, .1, 0], color=TEXT, stroke_width=1.4))


def tube(obs=OBS[0], settled=True):
    outline = RoundedRectangle(width=12.2, height=2.85, corner_radius=.8,
                               stroke_color=TEXT, stroke_width=3,
                               fill_color=TEXT, fill_opacity=.025)
    mid = DashedLine([0, -1.4, 0], [0, 1.4, 0], color=GREY, dash_length=.12)
    cotton = VGroup(*[Circle(.19, stroke_width=2, color=TEXT, fill_opacity=.12)
                     .move_to([-5.5+(i%2)*.24, -.7+(i//2)*.34, 0]) for i in range(10)])
    # Teardrop and dish are schematic physical props, never chemical structures.
    water = VGroup(Circle(.17, color=BLUE, fill_opacity=.55).shift(DOWN*.08),
                   Triangle(color=BLUE, fill_opacity=.55).scale(.17).shift(UP*.12)).move_to([-5.25, .96, 0])
    dish = VGroup(Arc(radius=.47, start_angle=PI, angle=PI, color=TEXT),
                  Line([-.47, 0, 0], [.47, 0, 0], color=TEXT)).move_to([5.35, -.45, 0])
    crystals = VGroup(*[Polygon([-.12, -.08, 0], [.13, -.07, 0], [0, .14, 0],
                                color=TEXT, fill_opacity=.25).move_to([5.1+(i%3)*.22, -.4+(i//3)*.22, 0])
                       for i in range(6)])
    props = VGroup(outline, mid, cotton, water, dish, crystals,
                   label("humid", -4.8, -1.95, 32), label("dry", 4.8, -1.95, 32),
                   label("schematic", -4.9, -2.65, 24),
                   label("simulated counts", 4.5, -2.65, 24))
    flies = VGroup()
    for side, count in enumerate(obs):
        cols = 10 if sum(obs) == 120 else 8
        dx = .35 if cols == 10 else .45
        for j in range(count):
            x = (-4.55 if side == 0 else .85) + (j%cols)*dx
            y = .9 - (j//cols)*(.25 if cols == 10 else .4)
            f = fly().scale(.85 if cols == 10 else 1)
            f.move_to([x, y, 0] if settled else [((j%5)-2)*.1, ((j//5)%5-2)*.14, 0])
            flies.add(f)
    return props, flies


def tube_strip(obs=OBS[0]):
    # No scaled-down text: only the schematic drawing shrinks.
    props, flies = tube(obs)
    drawing = VGroup(*list(props[:6]), flies).scale(.25).move_to([0, 2.7, 0])
    return VGroup(drawing, label("schematic", -3.1, 2.7, 24),
                  label("simulated counts", 3.65, 2.7, 24))


def formula(counts=False):
    bits = [M("χ² = Σ (", 34, TEAL), T("counts" if counts else "o", 34, BLUE),
            M("−", 34), M("e", 34), M(")² /", 34), M("e", 34)]
    return VGroup(*bits).arrange(RIGHT, buff=.13).move_to([0, 3.3, 0])


def term_labels(obs=OBS[0], y=-3.4):
    return VGroup(*[label(f"({o} − {e:.0f})² / {e:.0f} = {t:.3f}", x, y, 24, TEAL, True)
                    for x, o, e, t in zip((-3.1, 3.1), obs, expected(obs), terms(obs))])


class Histogram:
    def __init__(self, tails=False):
        self.p = Plot((-1.25, 6.15, -2.4, 2.1), (15, 45), (0, .12),
                      xticks=[(15, "15"), (23, "23"), (30, "30"), (37, "37"), (45, "45")])
        self.axes = self.p.parts
        self.axes.add(label("share of runs", .15, 2.5, 26),
                      label("flies on humid side", 2.45, -3.15, 28))
        self.bars = VGroup()
        for k in range(15, 46):
            prob = comb(60, k) / 2**60
            h = self.p.pt(k, prob)[1] - self.p.y0
            c = ORANGE if tails and (k <= OBS[0][1] or k >= OBS[0][0]) else BLUE
            self.bars.add(Rectangle(width=(self.p.x1-self.p.x0)/30*.78,
                                   height=max(h, .001), stroke_width=0, fill_color=c, fill_opacity=.9)
                           .move_to([self.p.pt(k, 0)[0], self.p.y0+h/2, 0]))
        self.title = label("computed: 60 flies, sides equally likely", 0, 3.35, 28)
        self.all = VGroup(self.axes, self.bars, self.title)


class Ruler:
    def __init__(self, tall=False, predict=False, critical=True, rare=True, second=False):
        self.predict = predict
        self.y = -3.05 if predict else -2.55
        self.top = 2.0 if tall else (-2.2 if predict else -1.15)
        self.x0, self.x1 = -5.8, 5.8
        self.axis = VGroup(Line(self.pt(0), self.pt(8), color=TEXT, stroke_width=3))
        for v in (0, 8):
            p = self.pt(v)
            self.axis.add(Line(p+DOWN*.08, p+UP*.08, color=TEXT),
                          label(str(v), p[0], self.y-.4, 24))
        self.axis.add(label("χ²", -6.27, self.y, 28, TEAL))
        self.zone = Rectangle(width=self.pt(8)[0]-self.pt(CRIT05)[0], height=self.top-self.y,
                              stroke_width=0, fill_color=RED, fill_opacity=.17)
        self.zone.move_to([(self.pt(8)[0]+self.pt(CRIT05)[0])/2, (self.top+self.y)/2, 0])
        rare_y = 1.4 if tall else (-2.6 if predict else self.top-.28)
        self.rare = label("rare under chance", 2.9, rare_y, 28, RED)
        xc = self.pt(CRIT05)[0]
        self.gold = VGroup(Line([xc, self.y-.08, 0], [xc, self.top+.14, 0], color=GOLD, stroke_width=4),
                           label(f"{CRIT05:.2f}", xc, self.y-.4, 24, GOLD),
                           label("critical value", xc, self.top+.48, 26, GOLD))
        if predict:
            self.gold.remove(self.gold[-1])
        self.second = VGroup(DashedLine([self.pt(CRIT01)[0], self.y, 0],
                                       [self.pt(CRIT01)[0], self.top+.12, 0],
                                       color=GOLD, stroke_width=2.5, dash_length=.09),
                             label(f"{CRIT01:.2f}", self.pt(CRIT01)[0], self.y-.4, 24, GOLD))
        self.all = VGroup(self.axis)
        if rare:
            self.all.add(self.zone, self.rare)
        if critical:
            self.all.add(self.gold)
        if second:
            self.all.add(self.second)

    def pt(self, value):
        return np.array([self.x0+(self.x1-self.x0)*value/8, self.y, 0])

    def marker(self, value, obs, caption=True):
        x = self.pt(value)[0]
        caption_y = self.y+1.3 if self.predict else self.y+.88
        caption_x = min(x, self.pt(CRIT05)[0]-1.6) if chi2(obs) < CRIT05 else x
        caption_x = float(np.clip(caption_x, -4.8, 4.8))
        g = VGroup(Triangle(color=TEAL, fill_color=TEAL, fill_opacity=1)
                   .scale(.13).rotate(PI).move_to([x, self.y+.13, 0]),
                   Line([x, self.y+.2, 0], [x, self.y+.48, 0], color=TEAL, stroke_width=4))
        if caption:
            t = label(f"χ² = {chi2(obs):.2f}", caption_x, caption_y, 28, TEAL, True)
            t.add_background_rectangle(color=BG, opacity=1, buff=.08)
            t.set_z_index(5)
            g.add(t)
        return g


def ap_card(x=3.35, y=2.25, compact=False):
    rows = VGroup(T("AP equations sheet", 28), T("1 degree of freedom", 26),
                  M(f"p = 0.05: {CRIT05:.2f}", 28, GOLD),
                  M(f"p = 0.01: {CRIT01:.2f}", 28, GOLD)).arrange(DOWN, buff=.21)
    if compact:
        rows = VGroup(T("AP sheet · df = 1", 24),
                      M(f"0.05: {CRIT05:.2f}   0.01: {CRIT01:.2f}", 24, GOLD)).arrange(DOWN, buff=.2)
    rows.move_to([x, y, 0])
    return VGroup(SurroundingRectangle(rows, color=TEXT, buff=.5 if compact else .25, corner_radius=.12), rows)


def small_null():
    return VGroup(label("null hypothesis", -3.2, 3.22, 26),
                  label("no preference;\ngaps are chance", -3.2, 2.5, 28))


def idea_parts():
    """The s12 world, rebuilt so s13 can open from its last frame."""
    big = Ruler(tall=True)
    marker = big.marker(chi2(OBS[0]), OBS[0])
    question = label("How often would chance do this?", 0, 3.3, 36)
    rare = VGroup(label("less than 1 in 20", 3.05, 2.65, 30, RED),
                  stamp("reject the null", 3.0, .45, RED, 32))
    leftzone = Rectangle(width=big.pt(CRIT05)[0]-big.pt(0)[0], height=big.top-big.y,
                         stroke_width=0, fill_color=TEXT, fill_opacity=.05)
    leftzone.move_to([(big.pt(0)[0]+big.pt(CRIT05)[0])/2, (big.top+big.y)/2, 0])
    leftzone.set_z_index(-1)
    keep = stamp("fail to reject", -3.0, .45, TEXT, 32)
    return big, marker, question, rare, leftzone, keep


def notproof_extras():
    """The s13 additions, so s14 can clear them on screen rather than at the cut."""
    bubble = hunch(3.15, 2.3)
    maybe = label("maybe", 3.15, .95, 32)
    _, fs = tube()
    fs.scale(.4).move_to([-3.2, 2.5, 0])
    schem = label("schematic", -3.2, 3.25, 24)
    note = label("60 flies: not enough\nto rule out chance", -3.2, 1.3, 28)
    return bubble, maybe, fs, schem, note


def reveal_end():
    """The last frame of s16, so s17 can cross-fade from it."""
    c, r, *_ = predict_frame()
    return VGroup(c.all, c.gaps, r.axis, r.zone, r.gold, r.second,
                  label(f"χ² = {chi2(OBS[1]):.2f}", -3.2, 2.85, 38, TEAL, True),
                  ap_card(3.0, 2.85, compact=True), r.marker(chi2(OBS[1]), OBS[1]),
                  label("0.01 < p < 0.05", -2.8, 2.22, 28, GOLD, True),
                  stamp("reject the null", 0, -1.4, RED))


def ruler_world():
    c = Counts(mode="upper", ghosts=True)
    r = Ruler()
    title = label("60 flies · expected 30 each", -3.4, 3.55, 24)
    card = ap_card()
    return c, r, title, card


def predict_frame():
    c = Counts(OBS[1], "predict", ghosts=True)
    r = Ruler(predict=True)
    strip = tube_strip(OBS[1]).shift(DOWN*.5)
    strip[0].scale(.65)
    share = label(f"same share: {100*OBS[1][0]/sum(OBS[1]):.1f}% humid", 0, -1.55, 28, BLUE)
    question = stamp("Same share, twice the flies.\nSame verdict?", 0, 3.17, size=30)
    return c, r, strip, share, question


def comparison(form=False, final=False):
    """Both plots use their own labelled count scales; all text is full size."""
    g = VGroup()
    charts, verdicts = [], []
    for j, obs in enumerate(OBS):
        cx = -3.35 if j == 0 else 3.35
        ymax = 45 if j == 0 else 90
        p = Plot((cx-2.1, cx+2.4, -1.45, 1.3), (0, 1), (0, ymax),
                 yticks=[(0, "0"), (ymax, str(ymax))])
        chart = VGroup(p.parts, label(f"{sum(obs)} flies", cx, 1.95, 30))
        for x, o, e, name in zip((cx-.8, cx+1.25), obs, expected(obs), ("humid", "dry")):
            top, ey = p.pt(0, o)[1], p.pt(0, e)[1]
            b = Rectangle(width=.95, height=top-p.y0, stroke_color=BLUE,
                          fill_color=BLUE, fill_opacity=.78).move_to([x, (top+p.y0)/2, 0])
            nx, ny = (x+.9, top+.13) if o < e else (x, top+.24)
            chart.add(b, label(str(o), nx, ny, 28, BLUE, True),
                      DashedLine([x-.6, ey, 0], [x+.6, ey, 0], color=TEXT, dash_length=.1),
                      label(name, x, p.y0-.35, 26))
        charts.append(chart)
        value = label(f"χ² = {chi2(obs):.2f}", cx, -2.35, 34, TEAL, True)
        text = "not enough\nevidence yet" if final and j == 0 else ("fail to reject" if j == 0 else "reject the null")
        v = stamp(text, cx, -3.2, "#FFFFFF" if j == 0 else RED, 28)
        verdicts.append(v)
        g.add(chart, value, v)
    divider = Line([0, -3.65, 0], [0, 2.25, 0], color=GREY, stroke_width=1)
    share = label(f"{100*OBS[0][0]/sum(OBS[0]):.1f}% humid", 0, 2.6 if form else 3.3, 32, BLUE)
    g.add(divider, share)
    if form:
        g.add(formula(counts=True))
    return g, charts, verdicts, share


class S00Title(TitleCard):
    TITLE = "What Chance Looks Like"
    LESSON = "The Chi-Square Test"

    def construct(self):
        props, _ = tube()
        outline = props[0].copy().set_opacity(.18)
        self.add(outline, label("schematic", -4.9, -2.65, 24))
        title = T(self.TITLE, 52, font=TITLE_FONT).move_to([0, .28, 0])
        lesson = label(self.LESSON.upper(), 0, 1.05, 24)
        rule = Line([-1.2, -.45, 0], [1.2, -.45, 0], color=GOLD, stroke_width=4)
        self.play(FadeIn(title), FadeIn(lesson), GrowFromCenter(rule), run_time=.65)
        self.wait(.85)
        self.play(FadeOut(VGroup(title, lesson, rule)), run_time=.5)


class S01Hook(SpokenScene):
    def construct(self):
        props, flies = tube(settled=False)
        _, targets = tube()
        self.add(*props[:6], props[8], props[9], flies)
        self.at("Sixty fruit flies")
        self.play(*[f.animate(path_arc=(.4 if i%2 else -.4)).move_to(t.get_center())
                    for i, (f, t) in enumerate(zip(flies, targets))], run_time=2.6)
        self.at("Humid air")
        self.play(FadeIn(props[6]), run_time=.35)
        self.at("dry air")
        self.play(FadeIn(props[7]), run_time=.35)
        self.at("flies ended")
        nums = VGroup(label(str(OBS[0][0]), -2.8, 2.0, 42, BLUE, True),
                      label(str(OBS[0][1]), 2.8, 2.0, 42, BLUE, True))
        self.play(FadeIn(nums), run_time=.5)
        self.at("preference or just chance")
        self.play(FadeIn(label("Preference, or chance?", 0, 3.2, 40)), run_time=.45)
        self.finish()


class S02Lopsided(SpokenScene):
    def construct(self):
        props, flies = tube()
        self.add(props, flies)
        question = label("Preference, or chance?", 0, 3.2, 40)
        nums = VGroup(label("37", -2.8, 2, 42, BLUE, True), label("23", 2.8, 2, 42, BLUE, True))
        self.add(question, nums)
        self.at("Even when nothing")
        strip = tube_strip()
        self.play(FadeOut(question), FadeOut(nums), FadeOut(props),
                  FadeIn(strip), run_time=.6)
        c = Counts()
        self.add(c.axes, c.names)
        # Each fly becomes exactly one unit of its bar, with the shared baseline.
        tiles = VGroup()
        unit = (c.p.y1-c.p.y0)/45
        for i, f in enumerate(flies):
            side = int(i >= OBS[0][0])
            k = i if side == 0 else i-OBS[0][0]
            tile = Rectangle(width=1.6, height=unit, stroke_width=0, fill_color=BLUE, fill_opacity=.78)
            tile.move_to([c.xs[side], c.p.y0+(k+.5)*unit, 0])
            tiles.add(tile)
        self.play(LaggedStart(*[ReplacementTransform(f, t) for f, t in zip(flies, tiles)],
                              lag_ratio=.014), run_time=1.7)
        self.remove(*tiles)
        self.add(c.bars)
        self.at("counts usually")
        self.play(FadeIn(c.numbers), run_time=.45)
        self.at("how lopsided chance")
        self.play(Indicate(c.bars, color=BLUE, scale_factor=1.025), run_time=.75)
        self.at("released the flies in the middle")
        self.play(Indicate(strip[0], color=TEXT, scale_factor=1.05), run_time=.7)
        self.at("counted each fly once")
        self.play(Indicate(c.numbers, color=BLUE, scale_factor=1.08), run_time=.6)
        self.finish()


class S03Null(SpokenScene):
    def construct(self):
        c = Counts()
        strip = tube_strip()
        self.add(c.all, strip)
        self.at("dull explanation")
        nl = null_label(False)
        self.play(FadeOut(strip), Create(nl[0]), FadeIn(nl[1]), run_time=.65)
        self.at("no preference")
        self.play(Indicate(nl[1], color=TEXT, scale_factor=1.04), run_time=.5)
        self.at("null hypothesis")
        self.play(FadeIn(label("null hypothesis", 0, 3.29, 28)), run_time=.45)
        self.finish()


class S04Expected(SpokenScene):
    def construct(self):
        c = Counts()
        self.add(c.all, null_label())
        self.at("The null gives")
        self.play(*[Create(g[0]) for g in c.ghosts], run_time=.8)
        self.at("exact counts")
        self.play(*[FadeIn(g[1]) for g in c.ghosts], run_time=.5)
        self.at("half the flies")
        self.play(LaggedStart(*[Create(g) for g in c.gaps], lag_ratio=.25), run_time=.9)
        self.finish()


class S05Hunch(SpokenScene):
    def construct(self):
        c = Counts(ghosts=True, gaps=True)
        nl = null_label()
        self.add(c.all, nl)
        self.at("Notice what the null")
        # The null moves to make room; the count world stays fixed.
        smallnull = small_null()
        self.play(FadeOut(nl), FadeIn(smallnull), run_time=.55)
        bubble = hunch(3.1, 2.65)
        self.at("your hunch")
        self.play(Create(bubble[0]), Create(bubble[-2]), Create(bubble[-1]), run_time=.5)
        self.at("flies like humid air")
        self.play(FadeIn(bubble[2]), FadeIn(bubble[1]), run_time=.5)
        self.at("A hunch gives no counts")
        self.play(FadeIn(bubble[3]), run_time=.4)
        self.at("so it cannot be the null")
        self.play(Indicate(smallnull, color=TEXT, scale_factor=1.03), run_time=.55)
        self.finish()


class S06Chance(SpokenScene):
    def construct(self):
        c = Counts(ghosts=True, gaps=True)
        held = VGroup(small_null(), hunch(3.1, 2.65))
        self.add(c.all, held)
        self.at("what does chance alone")
        small = Counts(mode="hist", ghosts=True)
        h = Histogram()
        self.play(FadeOut(held), ReplacementTransform(c.all, small.all), FadeIn(h.axes), FadeIn(h.title), run_time=.85)
        self.at("Let a computer release")
        # Run samples are seeded binomial counts, and land at their true bin height.
        rng = np.random.default_rng(6042)
        ks = rng.binomial(60, .5, 36)
        dots = VGroup(*[Dot(h.p.pt(int(k), .112), radius=.04, color=BLUE) for k in ks])
        self.add(dots)
        self.play(LaggedStart(*[d.animate.move_to(h.p.pt(int(k), comb(60, int(k))/2**60))
                               for d, k in zip(dots, ks)], lag_ratio=.035), run_time=1.8)
        self.at("again and again")
        self.play(FadeOut(dots), LaggedStart(*[GrowFromEdge(b, DOWN) for b in h.bars],
                                           lag_ratio=.035), run_time=1.35)
        self.at("each fly picking a side at random")
        self.play(Indicate(h.bars, color=BLUE, scale_factor=1.015), run_time=.7)
        self.finish()


class S07Tails(SpokenScene):
    def construct(self):
        c = Counts(mode="hist", ghosts=True)
        h = Histogram()
        self.add(c.all, h.all)
        self.at("Most runs land near")
        self.play(Indicate(h.bars[30-15], color=BLUE, scale_factor=1.07), run_time=.6)
        self.at("but splits as lopsided")
        marks = VGroup(*[DashedLine(h.p.pt(k, 0), h.p.pt(k, .1), color=ORANGE,
                                    dash_length=.1, stroke_width=3) for k in (23, 37)])
        self.play(Create(marks), run_time=.6)
        self.at("in either direction")
        target = Histogram(tails=True)
        self.play(*[b.animate.set_fill(t.get_fill_color()) for b, t in zip(h.bars, target.bars)], run_time=.55)
        self.at("more than one run")
        self.play(FadeIn(label("at least this lopsided:\nmore than 1 run in 20", 3.9, 2.5, 28, ORANGE)), run_time=.5)
        self.finish()


class S08Formula(SpokenScene):
    def construct(self):
        small = Counts(mode="hist", ghosts=True)
        hist = Histogram(tails=True)
        marks = VGroup(*[DashedLine(hist.p.pt(k, 0), hist.p.pt(k, .1), color=ORANGE,
                                    dash_length=.1, stroke_width=3) for k in (23, 37)])
        tail_text = label("at least this lopsided:\nmore than 1 run in 20", 3.9, 2.5, 28, ORANGE)
        self.add(small.all, hist.all, marks, tail_text)
        c = Counts(ghosts=True, gaps=True)
        self.at("turns that gap")
        # Move like objects into like objects. The histogram folds away without
        # morphing its axis labels into unrelated count labels.
        ghost_lines = VGroup(*[g[0] for g in c.ghosts])
        self.play(FadeOut(hist.all, shift=RIGHT*.25), FadeOut(marks), FadeOut(tail_text), run_time=.3)
        self.play(ReplacementTransform(small.base, c.base),
                  ReplacementTransform(small.ghosts, ghost_lines), run_time=.55)
        self.play(*[FadeIn(g[1]) for g in c.ghosts], FadeIn(c.gaps), run_time=.35)
        f = formula()
        self.play(Write(f), run_time=.7)
        self.at("square the gap")
        squares = VGroup()
        # Area of each square is the squared gap, with the same count-unit scale.
        unit = (c.p.y1-c.p.y0)/45
        for x, o, e in zip(c.xs, c.obs, c.e):
            side = abs(o-e)*unit
            squares.add(Square(side_length=side, color=ORANGE, fill_color=ORANGE,
                               fill_opacity=.2).move_to([x+1.2, -.9, 0]))
        self.play(ReplacementTransform(c.gaps, squares), run_time=.65)
        self.at("both count")
        self.play(Indicate(squares, color=ORANGE, scale_factor=1.06), run_time=.55)
        self.at("divide by the expected count")
        self.play(ReplacementTransform(squares, term_labels()), run_time=.85)
        self.finish()


class S09Sum(SpokenScene):
    def construct(self):
        c = Counts(ghosts=True)
        ts, f = term_labels(), formula()
        self.add(c.all, ts, f)
        self.at("Add the terms")
        value = label(f"χ² = {chi2(OBS[0]):.2f}", 0, -3.37, 40, TEAL, True)
        self.play(ReplacementTransform(ts, value), run_time=.85)
        self.at("Then find the degrees of freedom")
        self.play(FadeOut(f), FadeIn(label("degrees of freedom", 0, 3.3, 32)), run_time=.55)
        self.at("the number of categories minus one")
        eq = label("2 categories − 1 = 1", 0, 2.5, 34, mono=True)
        self.play(FadeIn(eq, shift=UP*.1), run_time=.6)
        self.at("read the table")
        self.play(Indicate(eq, color=TEXT, scale_factor=1.04), run_time=.6)
        self.finish()


class S10Ruler(SpokenScene):
    def construct(self):
        old = Counts(ghosts=True)
        oldvalue = label(f"χ² = {chi2(OBS[0]):.2f}", 0, -3.37, 40, TEAL, True)
        heading = label("degrees of freedom", 0, 3.3, 32)
        eq = label("2 categories − 1 = 1", 0, 2.5, 34, mono=True)
        self.add(old.all, oldvalue, heading, eq)
        c, r, title, card = ruler_world()
        self.at("Now lay")
        self.play(FadeOut(oldvalue), FadeOut(heading), FadeOut(eq),
                  FadeOut(old.axes[-1]), *[FadeOut(g[1]) for g in old.ghosts], run_time=.25)
        self.play(ReplacementTransform(VGroup(*old.axes[:-1]), c.axes),
                  ReplacementTransform(old.bars, c.bars),
                  ReplacementTransform(old.numbers, c.numbers),
                  ReplacementTransform(old.names, c.names),
                  ReplacementTransform(VGroup(*[g[0] for g in old.ghosts]), c.ghosts),
                  FadeIn(title), Create(r.axis), run_time=.65)
        self.play(FadeIn(card), run_time=.6)
        self.at("gold line")
        self.play(Create(r.gold), run_time=.7)
        self.at("critical value")
        self.play(Indicate(card[1][2], color=GOLD, scale_factor=1.05), run_time=.6)
        self.at("one time in")
        self.play(FadeIn(r.zone), FadeIn(r.rare), run_time=.7)
        self.finish()


class S11Verdict(SpokenScene):
    def construct(self):
        c, r, title, card = ruler_world()
        self.add(c.all, r.all, title, card)
        marker = r.marker(0, OBS[0])
        self.at("This chi")
        self.play(FadeIn(marker), run_time=.25)
        self.at("slides to")
        self.play(Transform(marker, r.marker(chi2(OBS[0]), OBS[0])), run_time=1.7)
        self.at("stops short")
        self.wait(.65)
        self.at("fail to reject")
        self.play(FadeIn(stamp("fail to reject the null", -3.6, -.3), scale=1.08), run_time=.55)
        self.finish()


class S12Idea(SpokenScene):
    def construct(self):
        c, r, title, card = ruler_world()
        oldmarker = r.marker(chi2(OBS[0]), OBS[0])
        oldstamp = stamp("fail to reject the null", -3.6, -.3)
        self.add(c.all, r.all, title, card, oldmarker, oldstamp)
        big, marker, question, rare, leftzone, keep = idea_parts()
        self.at("Here is the whole idea")
        self.play(FadeOut(c.all), FadeOut(title), FadeOut(card), FadeOut(oldstamp),
                  ReplacementTransform(r.all, big.all), ReplacementTransform(oldmarker, marker), run_time=.85)
        self.at("Ask how often chance alone")
        self.play(FadeIn(question), run_time=.5)
        self.at("Less than one time")
        self.play(big.zone.animate.set_fill(opacity=.32), FadeIn(rare), run_time=.6)
        self.at("More often")
        self.play(FadeIn(leftzone), FadeIn(keep),
                  marker[2].background_rectangle.animate.set_fill(opacity=0), run_time=.6)
        self.finish()


class S13Notproof(SpokenScene):
    def construct(self):
        big, bm, question, rare, leftzone, keep = idea_parts()
        big.zone.set_fill(opacity=.32)
        bm[2].background_rectangle.set_fill(opacity=0)
        self.add(big.all, leftzone, bm, question, rare, keep)
        r = Ruler()
        s = stamp("fail to reject the null", -3.6, -.3)
        self.play(ReplacementTransform(big.all, r.all),
                  ReplacementTransform(bm, r.marker(chi2(OBS[0]), OBS[0])),
                  FadeOut(VGroup(leftzone, question, rare, keep)), FadeIn(s), run_time=.5)
        self.at("fail to reject is not proof")
        self.play(Transform(s, stamp("fail to reject the null\nnot proof", -3.2, .15)), run_time=.65)
        self.at("The flies may well prefer")
        bubble, maybe, fs, schem, note = notproof_extras()
        self.play(FadeIn(bubble), FadeIn(maybe), run_time=.6)
        self.at("Sixty flies")
        self.play(FadeIn(fs), FadeIn(schem), run_time=.5)
        self.at("not enough to rule out chance")
        self.play(FadeIn(note), run_time=.5)
        self.finish()


class S14Predict(SpokenScene):
    def construct(self):
        c, r, strip, share, question = predict_frame()
        # A new run visibly resets the verdict and marker.
        old = Ruler()
        oldstuff = VGroup(old.all, old.marker(chi2(OBS[0]), OBS[0]),
                          stamp("fail to reject the null\nnot proof", -3.2, .15), *notproof_extras())
        self.add(oldstuff)
        self.at("So the students try again")
        props, fs = tube(OBS[1], settled=False)
        _, targets = tube(OBS[1])
        full = VGroup(props, fs).shift(UP*.45)
        self.play(FadeOut(oldstuff), FadeIn(full), run_time=.5)
        self.at("with")
        self.play(*[f.animate.move_to(t.get_center()+UP*.45) for f, t in zip(fs, targets)], run_time=1.5)
        self.at("The same share")
        self.play(ReplacementTransform(full, strip), FadeIn(c.axes), FadeIn(c.names),
                  GrowFromEdge(c.bars, DOWN), run_time=.8)
        self.play(FadeIn(c.numbers), FadeIn(c.ghosts), Create(r.all), FadeIn(share), run_time=.55)
        self.at("Same verdict")
        self.play(FadeIn(question), run_time=.5)
        self.finish()


class S15Pause(Scene):
    def construct(self):
        self.camera.background_color = BG
        c, r, strip, share, question = predict_frame()
        self.add(c.all, r.all, strip, share, question)
        # Deliberately still, as requested: exactly five seconds for thinking.
        self.wait(5)


class S16Reveal(SpokenScene):
    def construct(self):
        c, r, strip, share, question = predict_frame()
        self.add(c.all, r.all, strip, share, question)
        self.at("A different one")
        self.play(FadeOut(question), run_time=.5)
        self.at("Each gap is twice as big")
        self.play(Create(c.gaps), run_time=.7)
        self.at("each expected count")
        self.play(Indicate(c.ghosts, color=TEXT, scale_factor=1.04), run_time=.5)
        ts = term_labels(OBS[1], y=2.85)
        self.play(FadeOut(strip), FadeIn(ts), run_time=.65)
        self.at("Chi")
        value = label(f"χ² = {chi2(OBS[1]):.2f}", -3.2, 2.85, 38, TEAL, True)
        card = ap_card(3.0, 2.85, compact=True)
        self.play(ReplacementTransform(ts, value), FadeIn(card), FadeOut(r.rare), Create(r.second), run_time=.7)
        marker = r.marker(0, OBS[1])
        self.play(FadeIn(marker), FadeOut(share), run_time=.2)
        self.play(Transform(marker, r.marker(chi2(OBS[1]), OBS[1])), run_time=1.45)
        self.at("That passes the line")
        self.play(FadeIn(label("0.01 < p < 0.05", -2.8, 2.22, 28, GOLD, True)),
                  Indicate(card, color=GOLD, scale_factor=1.025), run_time=.5)
        self.at("reject the null")
        self.play(FadeIn(stamp("reject the null", 0, -1.4, RED)), run_time=.5)
        self.finish()


class S17Counts(SpokenScene):
    def construct(self):
        g, charts, verdicts, share = comparison()
        old = reveal_end()
        self.add(old)
        self.play(FadeOut(old), FadeIn(g), run_time=.45)
        self.at("The share never changed")
        self.play(Indicate(share, color=BLUE, scale_factor=1.04), run_time=.65)
        self.at("Only the number of flies")
        self.play(Indicate(charts[0][1], color=TEXT, scale_factor=1.05),
                  Indicate(charts[1][1], color=TEXT, scale_factor=1.05), run_time=.65)
        self.at("takes counts")
        self.play(share.animate.move_to([0, 2.6, 0]), run_time=.35)
        f = formula(counts=True)
        self.play(FadeIn(f), run_time=.4)
        self.at("never percentages")
        percent = M(f"{100*OBS[0][0]/sum(OBS[0]):.1f}%", 26, BLUE).move_to(f[1])
        # The attempted substitution has its own reserved slot in the formula.
        self.play(FadeOut(f[1]), FadeIn(percent), run_time=.25)
        cross = Cross(percent, stroke_color=RED, stroke_width=4)
        cross.layout_ok = "covered"  # Intentional strike-through, visible in frame review.
        self.play(Create(cross), run_time=.4)
        self.at("Percentages throw away")
        self.play(FadeOut(percent), FadeOut(cross), FadeIn(f[1], shift=UP*.15), run_time=.55)
        self.finish()


class S18Close(SpokenScene):
    def construct(self):
        g, charts, verdicts, share = comparison(form=True)
        self.add(g)
        self.at("Same share different verdict")
        self.play(Indicate(share, color=BLUE, scale_factor=1.04), run_time=.6)
        self.at("Failing to reject")
        self.play(Indicate(verdicts[0], color=TEXT, scale_factor=1.035), run_time=.6)
        self.at("not enough evidence yet")
        new = stamp("not enough\nevidence yet", -3.35, -3.22, "#FFFFFF", 26)
        self.play(FadeOut(verdicts[0]), run_time=.25)
        self.play(FadeIn(new), run_time=.4)
        self.finish()


class S19End(EndCard):
    LINE = "Fail to reject means not enough evidence yet, never proof."
