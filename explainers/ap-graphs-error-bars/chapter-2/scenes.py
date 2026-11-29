"""Chapter 2: What error bars can tell you.

The affine Plot and label/stamp idiom follow ap-chi-square/scenes.py;
greenhouse geometry and plot coordinates are carried from chapter 1.
All marks derive from the Darwin data in CHAPTERS.md. The hypothetical
cloud repeats and rescales those observations to the explicitly fixed s.
No LaTeX, invented observations presented as real, or molecular drawings.
"""
from bp_style import *
from decimal import Decimal, ROUND_HALF_UP

ORANGE = "#F29E4C"
PURPLE = "#B39DDB"
CROSS = np.array([12, 12, 18.25, 19.125, 20.375, 21, 21, 21.5,
                  21.625, 22, 22.125, 22.125, 23, 23.25, 23.5])
SELF = np.array([12.75, 15.25, 15.5, 16.25, 16.5, 17.375, 18, 18,
                 18, 18.375, 18.625, 18.625, 20, 20, 20.375])
DATA = (CROSS, SELF)
MEANS = np.array([a.mean() for a in DATA])
SDS = np.array([a.std(ddof=1) for a in DATA])
SES = SDS / np.sqrt(15)
# The lesson's follow-up explicitly holds these rounded spreads fixed.
HYP_SD = np.array([3.62, 2.05])
HYP_SE = HYP_SD / np.sqrt(60)
TAKEAWAY = "No overlap: likely different. Overlap: can't tell. Read the legend."

def fmt(value, places=2):
    # Round decimal teaching measurements conventionally (17.575 → 17.58).
    return str(Decimal(str(round(float(value), 10))).quantize(
        Decimal(10) ** -places, rounding=ROUND_HALF_UP))


def label(s, x, y, size=28, color=TEXT, mono=False):
    return (M(s, size, color) if mono else T(s, size, color)).move_to([x, y, 0])


def stamp(s, x, y, color=TEXT, size=28):
    t = label(s, x, y, size, color)
    r = RoundedRectangle(width=t.width + .36, height=t.height + .30,
                         corner_radius=.12, stroke_color=color, stroke_width=2,
                         fill_color=BG, fill_opacity=1).move_to(t)
    return VGroup(r, t)


class Plot:
    """Reference film's affine data-to-scene mapping; no sketched plots."""
    def __init__(self, box, xr, yr, xticks=(), yticks=()):
        self.x0, self.x1, self.y0, self.y1 = box
        self.xr, self.yr = xr, yr
        self.xaxis = Line(self.pt(xr[0], yr[0]), self.pt(xr[1], yr[0]),
                          color=BLUE, stroke_width=3)
        self.yaxis = Line(self.pt(xr[0], yr[0]), self.pt(xr[0], yr[1]),
                          color=WHITE, stroke_width=3)
        self.parts = VGroup(self.xaxis, self.yaxis)
        self.ticks = VGroup()
        for v, s in xticks:
            p = self.pt(v, yr[0])
            self.ticks.add(Line(p, p + DOWN * .10, color=BLUE),
                           T(s, 22).next_to(p, DOWN, buff=.14))
        for v, s in yticks:
            p = self.pt(xr[0], v)
            self.ticks.add(Line(p, p + LEFT * .10, color=WHITE),
                           T(s, 24).next_to(p, LEFT, buff=.14))
        self.parts.add(self.ticks)

    def pt(self, x, y):
        return np.array([self.x0 + (x-self.xr[0])/(self.xr[1]-self.xr[0])*(self.x1-self.x0),
                         self.y0 + (y-self.yr[0])/(self.yr[1]-self.yr[0])*(self.y1-self.y0), 0.])

    def line(self, fn, a, b, color=WHITE, width=3):
        # A straight segment for linear functions; numerical samples otherwise.
        return VMobject(color=color, stroke_width=width).set_points_as_corners(
            [self.pt(x, fn(x)) for x in np.linspace(a, b, 80)])


def greenhouse(moving=True, named=False, n=15):
    """Thirty schematic stalks in four pots, fixed left-third geometry.

    Cartoon heights encode no observations. Exact observations live in CROSS
    and SELF and are used for the graph, not inferred from this schematic.
    """
    g = VGroup()
    frame = RoundedRectangle(width=3.3, height=5.8, corner_radius=.15,
                             stroke_color=GREY, stroke_opacity=.25,
                             fill_color=BLUE, fill_opacity=.025).move_to([-4.85, .15, 0])
    frame.layout_ok = {"outside"}  # leaves intentionally sit in front of greenhouse posts
    g.add(frame)
    for x in (-5.72, -3.98):
        g.add(Line([x, -1.92, 0], [x, 2.8, 0], color=GREY, stroke_opacity=.15))
    g.add(label(("Darwin 1876" if n == 15 else "Hypothetical") if named else "Data → graph",
                 -4.85, 2.65, 28))
    # A compact ledger above the plants, without invented entries.
    ledger = VGroup(Line([-6.05, 1.93, 0], [-3.65, 1.93, 0], color=GREY),
                    Line([-4.85, 1.53, 0], [-4.85, 2.2, 0], color=GREY),
                    label("Cross", -5.45, 2.16, 24, TEAL),
                    label("Self", -4.24, 2.16, 24, GOLD))
    if named:
        ledger.add(label(f"n = {n}", -5.45, 1.68, 24, TEAL),
                   label(f"n = {n}", -4.24, 1.68, 24, GOLD))
    else:
        ledger.add(Line([-5.9, 1.68, 0], [-5.0, 1.68, 0], color=TEAL),
                   Line([-4.7, 1.68, 0], [-3.8, 1.68, 0], color=GOLD))
    g.add(ledger)
    stalks = VGroup()
    # Pots are shown in two rows, so the stalks can be individually distinguished.
    for k, (cx, base, count) in enumerate([(-5.65, -.15, 8), (-4.05, -.15, 8),
                                           (-5.65, -1.65, 7), (-4.05, -1.65, 7)]):
        color = TEAL if k % 2 == 0 else GOLD
        for j in range(count):
            sx = cx + (j-(count-1)/2)*.135
            h = 1.20 + (j % 3)*.09  # decorative, not a data scale
            stem = Line([sx, base, 0], [sx, base+h, 0], color=color, stroke_width=2)
            leaves = VGroup()
            for level, side in ((.40, -1), (.62, 1), (.83, -1)):
                p = np.array([sx, base+h*level, 0])
                leaves.add(Polygon(p, p+[side*.20, .17, 0], p+[side*.12, .01, 0],
                                   stroke_width=0, fill_color=color, fill_opacity=.8))
            plant = VGroup(stem, leaves)
            if moving:
                plant.phase, plant.clock, plant.last_angle = j*.47+k, 0., 0.
                pivot = np.array([sx, base, 0])
                def sway(m, dt, pivot=pivot):
                    m.clock += dt
                    angle = .018*np.sin(.7*m.clock+m.phase)
                    m.rotate(angle-m.last_angle, about_point=pivot)
                    m.last_angle = angle
                plant.add_updater(sway)
            stalks.add(plant)
        pot = Polygon([cx-.58, base+.04, 0], [cx+.58, base+.04, 0],
                      [cx+.44, base-.44, 0], [cx-.44, base-.44, 0],
                      stroke_color="#A76D50", fill_color="#774A36", fill_opacity=.8)
        g.add(pot)
    g.add(stalks)
    g.add(Line([-6.45, -2.18, 0], [-3.25, -2.18, 0], color="#A76D50", stroke_width=7),
          label("schematic", -4.85, -2.55, 24))
    g.stalks = stalks
    return g


def canvas():
    r = RoundedRectangle(width=9.3, height=7.50, corner_radius=.15,
                         stroke_color=GREY, stroke_opacity=.23, stroke_width=1.5,
                         fill_color="#151C2B", fill_opacity=.45).move_to([1.85, 0, 0])
    r.set_z_index(-5)
    return r


def world(scene, named=True, moving=True, n=15):
    w = greenhouse(moving, named, n)
    scene.add(canvas(), w)
    return w



def equation(kind):
    if kind == 'sd':
        bits = [M('s', 28, PURPLE), M('= √[ Σ (x_i − x̄)² / (n − 1) ]', 28)]
    else:
        bits = [M('SE', 34, ORANGE), M('=', 34), M('s', 34, PURPLE), M('/√n', 34)]
    return VGroup(*bits).arrange(RIGHT, buff=.13).move_to([1.85, 2.60, 0])


def footer(text, color=TEXT, size=30):
    return label(text, 1.85, -3.25, size, color)


def note(text, color=TEXT):
    return label(text, -4.85, -3.23, 24, color)


def definitions():
    return VGroup(label('s: individual spread', -4.85, -2.99, 24, PURPLE),
                  label('SE: mean precision', -4.85, -3.47, 24, ORANGE))


def readout(kind='sd', hypothetical=False):
    """Value legend in the same reserved region to the right of the bars."""
    if kind == 'sd':
        name, values, col = 's (in)', SDS, PURPLE
    elif kind == 'se':
        name, values, col = 'SE (in)', HYP_SE if hypothetical else SES, ORANGE
    else:
        name, values, col = '±2 SE', HYP_SE if hypothetical else SES, ORANGE
    entries = VGroup(label(name, 5.28, 1.65, 28, col))
    for i, (m, v, c) in enumerate(zip(MEANS, values, (TEAL, GOLD))):
        y = .90-i*1.12
        entries.add(label(('Cross', 'Self')[i], 5.28, y, 24, c))
        if kind == 'two':
            entries.add(label(f'{fmt(m-2*v)}–\n{fmt(m+2*v)} in', 5.28, y-.54, 24, col))
        else:
            entries.add(label(fmt(v), 5.28, y-.43, 30, col, True))
    entries.add(label('n = 60' if hypothetical else 'n = 15', 5.28, -1.50, 24))
    box = RoundedRectangle(width=1.96, height=3.95, corner_radius=.12,
                           stroke_color=GREY, stroke_opacity=.4,
                           fill_color=BG, fill_opacity=1).move_to([5.28, .1, 0])
    return VGroup(box, entries)


class CornGraph:
    """The exact chapter-1 axes, means, bars and category-label coordinates."""
    def __init__(self, dots=False, hypothetical=False, opacity=.32):
        self.hypothetical = hypothetical
        self.p = Plot((-1.5, 5.95, -2.28, 2.12), (0, 3), (0, 25),
                      yticks=[(v, str(v)) for v in range(0, 26, 5)])
        self.axes = self.p.parts
        self.yname = label('Plant height (in)', -2.48, -.05, 28).rotate(PI/2)
        self.names = VGroup(*[label(s, self.p.pt(i+1, 0)[0], -2.60, 28, c)
                             for i, (s, c) in enumerate(zip(('Cross', 'Self'), (TEAL, GOLD)))])
        self.bars, self.numbers, self.means = VGroup(), VGroup(), VGroup()
        for i, (m, c) in enumerate(zip(MEANS, (TEAL, GOLD))):
            q = self.p.pt(i+1, m)
            b = Rectangle(width=1.3, height=q[1]-self.p.y0, stroke_color=c,
                          stroke_width=3, fill_color=c, fill_opacity=opacity)
            b.move_to([q[0], (q[1]+self.p.y0)/2, 0])
            self.bars.add(b)
            self.numbers.add(label(fmt(m), q[0], -1.84, 28, TEXT, True))
            self.means.add(Line(q+LEFT*.65, q+RIGHT*.65, color=c, stroke_width=4))
        self.title = label('Hypothetical follow-up: n × 4' if hypothetical
                           else 'Darwin corn heights (1876)', 1.85, 2.60, 30)
        source = ('simulated (hypothetical n = 60)' if hypothetical
                  else 'computed from Darwin 1876 heights')
        self.source = label(source, 1.85, 3.20, 24)
        self.cloud = self.make_cloud(hypothetical)
        self.all = VGroup(self.axes, self.yname, self.names, self.bars,
                          self.numbers, self.title, self.source)
        if dots:
            self.all.add(self.cloud)

    def make_cloud(self, hypothetical=False):
        cloud = VGroup()
        for i, (data, m, sd, c) in enumerate(zip(DATA, MEANS, HYP_SD, (TEAL, GOLD))):
            values = data
            if hypothetical:
                repeated = np.tile(data, 4)
                values = m + (repeated-repeated.mean()) * sd / repeated.std(ddof=1)
            group = VGroup()
            for j, v in enumerate(values):
                # Horizontal offsets separate observations, never encode another variable.
                dx = ((j*7) % 15-7)*.052
                if hypothetical:
                    dx = ((j*17) % 60-29.5)*.018
                group.add(Dot(self.p.pt(i+1, v)+RIGHT*dx,
                              radius=.047 if hypothetical else .066, color=c))
            cloud.add(group)
        return cloud

    def errors(self, kind='sd', hypothetical=None, offset=0):
        hyp = self.hypothetical if hypothetical is None else hypothetical
        if kind == 'sd':
            v, c = (HYP_SD if hyp else SDS), PURPLE
        else:
            v, c = (HYP_SE if hyp else SES), ORANGE
            if kind == 'two':
                v = 2*v
        out = VGroup()
        for i, (m, e) in enumerate(zip(MEANS, v)):
            lo = self.p.pt(i+1, m-e)+RIGHT*offset
            hi = self.p.pt(i+1, m+e)+RIGHT*offset
            out.add(VGroup(Line(lo, hi, color=c, stroke_width=6),
                           Line(lo+LEFT*.27, lo+RIGHT*.27, color=c, stroke_width=6),
                           Line(hi+LEFT*.27, hi+RIGHT*.27, color=c, stroke_width=6)))
        return out

    def deviations(self):
        lines = VGroup()
        for i, data in enumerate(DATA):
            for dot in self.cloud[i]:
                start = dot.get_center()
                end = np.array([start[0], self.p.pt(i+1, MEANS[i])[1], 0])
                lines.add(Line(start, end, color=PURPLE, stroke_width=1.5, stroke_opacity=.55))
        return lines

    def interval_band(self, hypothetical=False):
        se = HYP_SE if hypothetical else SES
        endpoints = np.array([MEANS[0]-2*se[0], MEANS[1]+2*se[1]])
        low, high = np.sort(endpoints)
        c = GREEN if hypothetical else ORANGE
        x0, x1 = self.p.pt(1, low)[0]-.28, self.p.pt(2, high)[0]+.28
        y0, y1 = self.p.pt(0, low)[1], self.p.pt(0, high)[1]
        strip = Rectangle(width=x1-x0, height=y1-y0, stroke_width=0,
                          fill_color=c, fill_opacity=.36 if hypothetical else .20).move_to([(x0+x1)/2, (y0+y1)/2, 0])
        hatch = VGroup()
        if not hypothetical:
            for x in np.arange(x0, x1-.04, .14):
                hatch.add(Line([x, y0, 0], [min(x+.10, x1), y1, 0],
                               color=ORANGE, stroke_width=1.3, stroke_opacity=.65))
        return VGroup(strip, hatch)


def build_graph(scene, dots=False, hypothetical=False, kind=None, moving=True, opacity=.32):
    w = world(scene, n=60 if hypothetical else 15, moving=moving)
    g = CornGraph(dots=dots, hypothetical=hypothetical, opacity=opacity)
    scene.add(g.all)
    errors = None
    if kind:
        errors = g.errors(kind)
        g.readout = readout(kind, hypothetical)
        scene.add(g.means, errors, g.readout)
    return w, g, errors


def outlier_rings(g):
    return VGroup(*[Circle(radius=.14, color=TEAL, stroke_width=3).move_to(d)
                    for d in g.cloud[0][:2]])


def predict_frame(scene):
    w, g, e = build_graph(scene, dots=True, kind='two', moving=False, opacity=.10)
    band = g.interval_band()
    q = footer('Predict: they overlap.\nDoes crossing make no difference?', size=30)
    scene.add(band, q, note('overlap\n'+fmt(MEANS[1]+2*SES[1]-(MEANS[0]-2*SES[0]))+' in', ORANGE))
    return w, g, e, band, q


def contrast_card(x, y, heading, body, color, width=5.5):
    box = RoundedRectangle(width=width, height=1.65, corner_radius=.16,
                           stroke_color=color, stroke_width=2,
                           fill_color=BG, fill_opacity=1).move_to([x, y, 0])
    head = (equation('se').move_to([x, y+.36, 0]) if heading == 'SE = s / √n'
            else label(heading, x, y+.36, 32, color))
    return VGroup(box, head,
                  label(body, x, y-.34, 28))


def drawing_only(mob, opacity=.13):
    """Dim carried geometry with its old text removed, before a teaching card.

    This prevents old labels from showing through or competing with a new
    explanation. No scene-wide layout exemptions hide overlaps.
    """
    out = mob.copy()
    out.clear_updaters(recursive=True)
    def strip(group):
        for child in list(group.submobjects):
            if isinstance(child, (Text, MarkupText)):
                group.remove(child)
            else:
                strip(child)
    strip(out)
    return out.set_opacity(opacity)


class S00Title(TitleCard):
    TITLE = 'What error bars can tell you'
    LESSON = 'Graphs, Means and Error Bars'

    def construct(self):
        build_graph(self, kind='two')
        veil = Rectangle(width=9.05, height=7.10, stroke_width=0,
                         fill_color=BG, fill_opacity=.91).move_to([1.85, 0, 0])
        veil.layout_ok = 'covered'  # Intentional dimming behind the title.
        heading = label(self.LESSON, 1.85, 1.45, 28, BLUE)
        title = label('What error bars\ncan tell you', 1.85, -.05, 48)
        self.add(veil)
        self.play(FadeIn(heading), FadeIn(title), run_time=.45)
        self.wait(max(0, 2-self.elapsed()))


class S01BarsQ(SpokenScene):
    def construct(self):
        w, g, _ = build_graph(self)
        self.at('Here are')
        self.at('plants stand taller', lead=.65)
        lo = g.p.pt(0, MEANS[1])[1]
        hi = g.p.pt(0, MEANS[0])[1]
        bracket = VGroup(Line([2.1, lo, 0], [2.1, hi, 0], color=WHITE, stroke_width=4),
                         Line([1.95, lo, 0], [2.25, lo, 0], color=WHITE, stroke_width=4),
                         Line([1.95, hi, 0], [2.25, hi, 0], color=WHITE, stroke_width=4))
        gap = label(f'gap ≈ {fmt(MEANS[0]-MEANS[1],1)} in', 2.20, 1.83, 28)
        self.play(Create(bracket), run_time=.45)
        self.play(FadeIn(gap), run_time=.3)
        self.at('Do these two bars', lead=.6)
        q = footer('Do these two bars show\na real difference?', size=30)
        self.play(FadeIn(q), run_time=.4)
        self.finish()


class S02DotsOutliers(SpokenScene):
    def construct(self):
        w, g, _ = build_graph(self)
        self.at('A mean alone')
        self.play(g.bars.animate.set_fill(opacity=.10), FadeIn(g.cloud), run_time=.9)
        self.at('Look behind the bars')
        self.at('including two short', lead=.8)
        rings = outlier_rings(g)
        self.play(Create(rings), run_time=.55)
        self.at('Never delete an outlier')
        self.play(Indicate(rings, scale_factor=1.15, color=TEAL), run_time=.6)
        self.at('Check for recording errors', lead=.5)
        check = note('Check for\nrecording errors')
        self.play(FadeIn(check), run_time=.35)
        self.at('If there are none', lead=.3)
        self.play(FadeOut(check), run_time=.2)
        self.play(FadeIn(note('No error?\nKeep and report', TEAL)), run_time=.35)
        self.finish()


class S03SdSpread(SpokenScene):
    def construct(self):
        w, g, _ = build_graph(self, dots=True, opacity=.10)
        self.at('First')
        self.play(Create(g.means), run_time=.45)
        deviations = g.deviations()
        self.play(Create(deviations), run_time=.75)
        self.at('around their mean')
        sd = g.errors('sd')
        self.play(ReplacementTransform(deviations, sd), run_time=.75)
        self.at('That is the sample')
        self.play(FadeIn(readout('sd')), run_time=.35)
        self.at('The wider the dots')
        self.play(FadeOut(g.title), run_time=.2)
        self.play(FadeIn(equation('sd')), FadeIn(note('s = individual\nspread', PURPLE)), run_time=.4)
        self.at('Notice those two short', lead=.5)
        self.play(Create(outlier_rings(g)), run_time=.4)
        self.finish()


class S04SePrecision(SpokenScene):
    def construct(self):
        w, g, sd = build_graph(self, dots=True, kind='sd', opacity=.10)
        self.at('Now ask a different question')
        self.at('How precisely', lead=.6)
        se = g.errors('se')
        self.play(Transform(sd, se), FadeOut(g.readout), run_time=.8)
        self.play(FadeIn(readout('se')), run_time=.35)
        self.at('Divide s by the square root')
        # Clear the old definition before the new, shorter interval is labelled.
        self.play(FadeOut(g.title), run_time=.2)
        self.play(FadeIn(equation('se')), run_time=.4)
        self.at('That much smaller bracket', lead=.4)
        self.play(FadeIn(definitions()), run_time=.4)
        self.finish()


class S05NTimes4(SpokenScene):
    def construct(self):
        w, g, se = build_graph(self, dots=True, kind='se', opacity=.10)
        self.at('Suppose a hypothetical', lead=.2)
        hyp = CornGraph(dots=True, hypothetical=True, opacity=.10)
        self.play(FadeOut(g.title), FadeOut(g.source), FadeOut(g.readout), run_time=.2)
        title = label('Hypothetical follow-up: n × 4', 1.85, 2.60, 30)
        self.play(FadeIn(title), FadeIn(hyp.source), run_time=.4)
        self.at('grows four times', lead=.5)
        self.play(Transform(g.cloud, hyp.cloud),
                  Transform(w, greenhouse(True, True, 60)), run_time=1.0)
        self.at('Individual scatter barely changes', lead=.6)
        sd = hyp.errors('sd', offset=-1.0)
        self.play(Create(sd), run_time=.5)
        stable = note('s stays\nabout the same', PURPLE)
        self.play(FadeIn(stable), run_time=.35)
        self.at('Because sample size', lead=.4)
        self.play(FadeOut(stable), run_time=.2)
        calculation = equation('se').move_to([-4.85, -3.23, 0])
        self.play(FadeIn(calculation), run_time=.35)
        self.at('SE shrinks by half', lead=.8)
        self.play(Transform(se, hyp.errors('se')),
                  FadeIn(readout('se', True)),
                  # Replace the equation's component Text objects, preserving
                  # the new 24 pt caption's font metadata after the morph.
                  ReplacementTransform(calculation, note('computed\nn = 60, same s', ORANGE)), run_time=.7)
        self.play(FadeIn(footer('n counts independent units,\nnot subsamples', size=28)), run_time=.35)
        self.finish()


class S06TwoSeRule(SpokenScene):
    def construct(self):
        w, g, se = build_graph(self, dots=True, hypothetical=True, kind='se', opacity=.10)
        self.at('To compare two independent means')
        self.at('reach two standard errors', lead=.55)
        self.play(Transform(se, g.errors('two')), run_time=.6)
        self.play(Transform(g.readout, readout('two', True)), run_time=.45)
        self.at('With 10 or more', lead=.4)
        scope = label('Independent groups, n ≥ 10: ±2 SE ≈ 95% CI', 1.85, 2.60, 26)
        self.play(FadeOut(g.title), run_time=.2)
        self.play(FadeIn(scope), run_time=.4)
        self.at('When they do not overlap', lead=.8)
        band = g.interval_band(True)
        self.play(FadeIn(band), run_time=.4)
        self.at('the means are likely different', lead=.3)
        self.play(FadeIn(footer('No overlap → likely different', GREEN)),
                  FadeIn(note('computed\nn = 60, same s', ORANGE)), run_time=.35)
        self.finish()


class S07DarwinOverlapQ(SpokenScene):
    def construct(self):
        w, g, e = build_graph(self, dots=True, hypothetical=True, kind='two', opacity=.10, moving=False)
        self.at('Now snap back')
        real = CornGraph(dots=True, opacity=.10)
        bench = greenhouse(False, True, 15)
        # Replace (not morph) the bench so its 'Darwin 1876' header keeps its own 28 pt metadata.
        self.play(Transform(g.cloud, real.cloud), Transform(e, real.errors('two')),
                  ReplacementTransform(w, bench),
                  Transform(g.title, real.title),
                  Transform(g.source, real.source),
                  Transform(g.readout, readout('two')), run_time=1.0)
        self.at('His plus or minus', lead=.4)
        band = real.interval_band()
        self.play(FadeIn(band), run_time=.45)
        self.play(FadeIn(note('overlap\n'+fmt(MEANS[1]+2*SES[1]-(MEANS[0]-2*SES[0]))+' in', ORANGE)), run_time=.35)
        self.at('A classmate concludes')
        claim = footer('“Crossing made no difference.”', RED)
        self.play(FadeIn(claim), run_time=.4)
        self.at('Does overlap support that claim', lead=.4)
        self.play(FadeOut(claim), run_time=.2)
        self.play(FadeIn(footer('Predict: they overlap.\nDoes crossing make no difference?', size=30)), run_time=.35)
        bench.clear_updaters(recursive=True)
        self.finish()


class S08PredictOverlap(Scene):
    """Deliberate still pause: identical question, data and placement."""
    def construct(self):
        self.camera.background_color = BG
        predict_frame(self)
        self.wait(5)


class S09RevealOverlap(SpokenScene):
    def construct(self):
        w, g, e, band, q = predict_frame(self)
        self.at('Now')  # Transcript writes the opening spoken "No" as "Now".
        self.remove(q)
        false = stamp('no difference', 1.85, -3.29, RED, 28)
        self.add(false)
        slash = Line(false.get_corner(DL), false.get_corner(UR), color=RED, stroke_width=6)
        slash.layout_ok = {'covered', 'straddle'}  # Intentional rejection of the false claim.
        self.play(Create(slash), run_time=.4)
        self.at('Overlapping bars never prove')
        self.play(FadeOut(false), FadeOut(slash), run_time=.35)
        self.at('They only mean', lead=.4)
        self.play(FadeIn(footer('Overlap → these bars cannot tell', ORANGE, 28)),
                  band.animate.set_fill(opacity=.34), run_time=.4)
        self.at('Individual spread', lead=.5)
        # Verdict strip uses the left panel; the observed bars remain visible.
        overlay = RoundedRectangle(width=3.20, height=4.04, corner_radius=.15,
                                   fill_color=BG, fill_opacity=1, stroke_color=GREY,
                                   stroke_opacity=.4).move_to([-4.85, .40, 0])
        overlay.layout_ok = 'covered'  # Deliberately covers the schematic plants.
        verdicts = VGroup(overlay,
            label('±2 SE\nindependent groups', -4.85, 1.16, 22),
            label('No overlap\nLikely different', -4.85, .26, 28, GREEN),
            label('Overlap\nCannot tell', -4.85, -.70, 28, ORANGE))
        # The opaque panel hides the stalks. The checker's busy-background
        # heuristic still counts those hidden shapes behind these two labels.
        verdicts[1].layout_ok = 'contrast'
        verdicts[3].layout_ok = 'contrast'
        self.play(FadeIn(verdicts), run_time=.4)
        self.finish()


class S10Ch2IdeaMid(SpokenScene):
    def construct(self):
        w, g, e = build_graph(self, dots=True, kind='two', opacity=.10)
        background = drawing_only(VGroup(w, g.all, g.means, e))
        self.clear()
        self.add(background)
        self.at('Here is the guiding idea')
        heading = label('Spread, precision and the verdict', 0, 3.17, 34)
        self.play(FadeIn(heading), run_time=.35)
        sd = contrast_card(-3.35, 1.42, 's (SD)', 'Individual spread', PURPLE)
        se = contrast_card(-3.35, -.65, 'SE = s / √n', 'Mean precision', ORANGE)
        no = contrast_card(3.35, 1.42, 'No overlap', 'Likely different', GREEN)
        yes = contrast_card(3.35, -.65, 'Overlap', 'Cannot tell', ORANGE)
        self.at('Standard deviation measures', lead=.6)
        self.play(FadeIn(sd), run_time=.4)
        self.at('while standard error measures', lead=.6)
        self.play(FadeIn(se), run_time=.4)
        self.at('Non overlapping two standard error bars', lead=.6)
        self.play(FadeIn(no), FadeIn(label('±2 SE, independent groups', 3.35, -2.1, 24)), run_time=.4)
        self.at('Overlapping bars mean', lead=.6)
        self.play(FadeIn(yes), run_time=.4)
        self.finish()


def legend_row(y, name, meaning, behavior, rule, color, boxplot=False):
    x = -5.66
    # The glyph is a key, not another dataset. Equal shapes illustrate why the
    # text legend is needed. The box glyph uses Darwin cross quartiles/range.
    if boxplot:
        q1, med, q3 = np.percentile(CROSS, (25, 50, 75))
        def xp(v): return x-.45+(v-CROSS.min())/np.ptp(CROSS)*.9
        a, b = xp(CROSS.min()), xp(CROSS.max())
        symbol = VGroup(Line([a, y, 0], [b, y, 0], color=WHITE),
                        Line([a, y-.18, 0], [a, y+.18, 0], color=WHITE),
                        Line([b, y-.18, 0], [b, y+.18, 0], color=WHITE),
                        Rectangle(width=xp(q3)-xp(q1), height=.5, color=WHITE,
                                  fill_color=BG, fill_opacity=1).move_to([(xp(q1)+xp(q3))/2, y, 0]),
                        Line([xp(med), y-.25, 0], [xp(med), y+.25, 0], color=WHITE))
    else:
        symbol = VGroup(Line([x, y-.34, 0], [x, y+.34, 0], color=color, stroke_width=5),
                        Line([x-.25, y-.34, 0], [x+.25, y-.34, 0], color=color, stroke_width=5),
                        Line([x-.25, y+.34, 0], [x+.25, y+.34, 0], color=color, stroke_width=5))
    row = VGroup(symbol,
                 label(name, -3.77, y+.24, 28, color),
                 label(meaning, -.35, y+.24, 28),
                 label(behavior, -.35, y-.30, 24, color),
                 label(rule, 4.22, y, 25, GREEN if name == '±2 SE' else RED if boxplot else TEXT))
    return row


class S11LegendCard(SpokenScene):
    def construct(self):
        w = world(self)
        background = drawing_only(w, opacity=.04)
        self.clear()
        self.add(background)
        title = label('Legend Decoder', 0, 3.18, 40)
        headers = VGroup(label('Meaning / n × 4', -.35, 2.38, 26),
                         label('Overlap rule?', 4.22, 2.38, 26),
                         label('Independent groups', 4.22, 2.04, 22))
        self.add(title, headers)
        self.at('Before reading any error bar')
        rows = [legend_row(1.48, '±1 SD (s)', 'Individual spread', 'n × 4: about the same', 'No', PURPLE),
                legend_row(.08, '±1 SE', 'Mean precision', 'n × 4: half as long', 'Not directly', ORANGE),
                legend_row(-1.32, '±2 SE', '≈95% CI (n ≥ 10)', 'n × 4: half as long', 'Yes', ORANGE),
                legend_row(-2.72, 'Box-plot\nwhiskers', 'Data spread', '', 'NOT error bars', WHITE, True)]
        self.at('Identical T shaped bars', lead=.3)
        self.play(LaggedStart(*[FadeIn(r[0]) for r in rows[:3]], lag_ratio=.3), run_time=.7)
        self.at('one standard deviation', lead=.7)
        self.play(FadeIn(VGroup(*rows[0][1:])), run_time=.4)
        self.at('one standard error', lead=.6)
        self.play(FadeIn(VGroup(*rows[1][1:])), run_time=.4)
        self.at('or two standard errors', lead=.5)
        self.play(FadeIn(VGroup(*rows[2][1:])), run_time=.4)
        self.at('Many a pea biology graphs')
        self.play(Indicate(rows[2][1], color=ORANGE, scale_factor=1.08), run_time=.5)
        self.at('though some show standard deviation', lead=.4)
        self.play(Indicate(rows[0][1], color=PURPLE, scale_factor=1.08), run_time=.5)
        self.at('And box plot whiskers', lead=.6)
        self.play(FadeIn(rows[3]), run_time=.4)
        self.finish()


class S12Ch2IdeaReturn(SpokenScene):
    def construct(self):
        w, g, e = build_graph(self, dots=True, kind='two', opacity=.10)
        self.at('So read the legend first')
        legend = g.readout
        outline = SurroundingRectangle(legend, color=TEXT, buff=.10, stroke_width=3)
        self.play(Create(outline), run_time=.5)
        self.at('Keep individual spread separate', lead=.5)
        sd = g.errors('sd', offset=-1.0)
        self.play(Create(sd), FadeIn(definitions()), run_time=.5)
        self.at('No overlap between', lead=.5)
        first = footer('No overlap: likely different.', GREEN, 28)
        self.play(FadeIn(first), run_time=.4)
        self.at('Overlap means the bars cannot tell', lead=.5)
        self.play(FadeOut(first), run_time=.2)
        self.play(FadeIn(footer("No overlap: likely different.\nOverlap: can't tell. Read the legend.", size=28)),
                  FadeIn(g.interval_band()), run_time=.4)
        self.finish()


class S13End(EndCard):
    LINE = TAKEAWAY
