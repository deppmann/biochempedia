"""Order is paid for — chapter 1 only.

COLOR MAP (CHAPTERS.md): food/light/stored fuel GOLD #D4A843; heat and
outside disorder RED; order/work TEAL #3FB8C0; downhill/ATP GREEN;
uphill/building ORANGE; enzymes/coupling BLUE; blocked supply PURPLE;
apparatus WHITE; typography TEXT. Apparatus and meters are schematic.
The only data plot uses E_in(t)=2500*t/24, E_out(t)=2550*t/24.
Plot's affine coordinate helper follows ap-chi-square/scenes.py.
"""
from bp_style import *

ORANGE = "#F29E4C"
PURPLE = "#9A72CF"
COPPER = WHITE  # neutral apparatus, as specified in the series map
LEFT_C = np.array([-2.25, -.15, 0.])


def label(s, x, y, size=28, color=TEXT, mono=False):
    return (M(s, size, color) if mono else T(s, size, color)).move_to([x, y, 0])


def header(s, color=TEXT):
    return label(s, 0, 3.35, 34, color)


def footer(s, color=TEXT, size=30):
    return label(s, 0, -3.28, size, color)


def schematic():
    return label("schematic", 5.35, -3.57, 22)


def boundary():
    b = RoundedRectangle(width=7.6, height=5.05, corner_radius=.35,
                         color=WHITE, stroke_width=2.5,
                         fill_color=TEAL, fill_opacity=.025).move_to(LEFT_C)
    # Heat and input arrows deliberately cross this OPEN boundary.
    b.layout_ok = "outside"
    return b


def volunteer():
    head = Circle(.23, color=WHITE, fill_opacity=.9).move_to([-4.15, -.35, 0])
    torso = Line([-3.82, -.42, 0], [-2.4, -.64, 0], color=WHITE, stroke_width=16)
    torso.breath_phase, torso.breath_y = 0., 0.
    def breathe(m, dt):
        m.breath_phase += dt * 1.3
        y = .018 * np.sin(m.breath_phase)
        m.shift(UP * (y-m.breath_y))
        m.breath_y = y
    torso.add_updater(breathe)
    legs = VMobject(color=WHITE, stroke_width=11).set_points_as_corners(
        [[-2.4, -.64, 0], [-1.55, -.48, 0], [-.6, -.75, 0]])
    arm = Line([-3.55, -.48, 0], [-2.7, -.9, 0], color=WHITE, stroke_width=6)
    couch = VGroup(Line([-4.5, -1.1, 0], [-.3, -1.1, 0], color=WHITE, stroke_width=4),
                   Line([-4.2, -1.1, 0], [-4.2, -1.65, 0], color=WHITE),
                   Line([-.55, -1.1, 0], [-.55, -1.65, 0], color=WHITE))
    return VGroup(couch, head, torso, legs, arm)


def chamber():
    layers = VGroup(*[RoundedRectangle(width=w, height=h, corner_radius=.15,
                                      color=COPPER, stroke_width=sw,
                                      fill_color=WHITE, fill_opacity=.015).move_to(LEFT_C)
                      for w, h, sw in [(7.6, 4.9, 3), (7.26, 4.56, 2), (6.85, 4.15, 3)]])
    pipe = VMobject(color=WHITE, stroke_width=5).set_points_as_corners(
        [[-5.75, -1.75, 0], [-5.75, 1.15, 0], [-5.1, 1.15, 0],
         [-5.1, 1.6, 0], [.6, 1.6, 0], [.6, 1.15, 0],
         [-4.65, 1.15, 0], [-4.65, .72, 0], [.95, .72, 0], [.95, 2.65, 0]])
    return VGroup(layers, volunteer(), pipe)


def water_motion(pipe):
    dots = VGroup()
    for i in range(5):
        d = Dot(radius=.065, color=BLUE)
        d.phase = i / 5
        d.move_to(pipe.point_from_proportion(d.phase))
        def flow(m, dt, path=pipe):
            m.phase = (m.phase + dt * .065) % 1
            m.move_to(path.point_from_proportion(m.phase))
        d.add_updater(flow)
        dots.add(d)
    return dots


def heat_motion(xs=(-3.8, -2.35, -.9), low=2.05, high=2.92):
    """Schematic heat wisps, straight segments, with bounded gentle drift."""
    g = VGroup()
    for i, x in enumerate(xs):
        w = VMobject(color=RED, stroke_width=3).set_points_as_corners(
            [[x, low, 0], [x+.10, low+.14, 0], [x-.07, low+.29, 0], [x+.04, low+.44, 0]])
        w.phase = i * .23
        w.base = w.copy()
        def drift(m, dt, lo=low, hi=high):
            m.phase = (m.phase + .20 * dt) % 1
            m.become(m.base.copy().shift(UP * (.36*m.phase)))
            m.set_opacity(.25 + .65*(1-m.phase))
        w.add_updater(drift)
        g.add(w)
    return g


def living_chamber(scene, active=True):
    c = chamber()
    scene.add(c)
    if active:
        scene.add(water_motion(c[2]))
    return c


def gauge(s, x, y):
    ring = Circle(.39, color=WHITE, stroke_width=3).move_to([x, y, 0])
    needle = Line([x, y, 0], [x+.19, y+.21, 0], color=WHITE, stroke_width=3)
    needle.phase, needle.old_angle = 0., 0.
    def tremble(m, dt):
        m.phase += dt * 1.5
        angle = .06*np.sin(m.phase)
        m.rotate(angle-m.old_angle, about_point=[x,y,0])
        m.old_angle = angle
    needle.add_updater(tremble)
    return VGroup(ring, needle, label(s, x, y-.73, 28))


def food_icon():
    return VGroup(Rectangle(width=.9, height=.16, color=GOLD, fill_opacity=.5),
                  RoundedRectangle(width=.48, height=.32, corner_radius=.06,
                                   color=GOLD, fill_opacity=.8).shift(UP*.23))


def comparison(unknown=True):
    base, height = -1.65, 3.45
    gold = Rectangle(width=1.04, height=height, color=GOLD, fill_opacity=.8).move_to([3.18, base+height/2, 0])
    red_box = Rectangle(width=1.04, height=height*1.015, color=RED, fill_opacity=0 if unknown else .78)
    red_box.move_to([5.28, base+height*1.015/2, 0])
    red = DashedVMobject(red_box, num_dashes=30) if unknown else red_box
    names = VGroup(label("food energy\nin", 3.18, -2.22, 28, GOLD),
                   label("heat\nout", 5.28, -2.22, 28, RED))
    q = label("?", 5.28, .05, 58, RED)
    return VGroup(gold, red, names, q) if unknown else VGroup(gold, red, names)


def prediction(scene, active=False):
    c = living_chamber(scene, active)
    if not active:
        c.update(12.2666666667)
        c.clear_updaters()
        still_water = water_motion(c[2])
        # Rebuild the water positions at the end of s04, then freeze them too.
        still_water.update(12.2666666667)
        still_water.clear_updaters()
        scene.add(still_water)
    bars = comparison()
    status = label("at rest\nbody stores steady", -2.25, -3.14, 28)
    question = label("Predict: heat out vs food energy in?", 0, 3.35, 36)
    scene.add(bars, status, question, schematic())
    return c, bars, status, question


def acorn():
    return VGroup(Ellipse(width=.55, height=.76, color=GOLD, fill_opacity=.6),
                  Rectangle(width=.65, height=.18, color=GOLD, fill_opacity=.9).shift(UP*.22))


def oak():
    """A botanical cartoon, never a molecular structure."""
    trunk = Polygon([-2.54, -1.75, 0], [-2.35, 1.45, 0], [-2.12, 1.45, 0], [-1.96, -1.75, 0],
                    stroke_color=TEAL, fill_color=TEAL, fill_opacity=.5)
    branches = VGroup()
    for end, start in [((-4.05, 1.0), (-2.3, -.1)), ((-.6, 1.15), (-2.22, .05)),
                       ((-3.35, 1.67), (-2.28, .9)), ((-1.15, 1.67), (-2.22, .9))]:
        branches.add(Line([*start, 0], [*end, 0], color=TEAL, stroke_width=9))
    leaves = VGroup(*[Ellipse(width=w, height=h, color=TEAL, stroke_width=2,
                              fill_color=TEAL, fill_opacity=.24).move_to([x, y, 0])
                      for x, y, w, h in [(-4.1, 1.05, 1.6, 1.35), (-3.2, 1.65, 1.8, 1.1),
                                         (-2.2, 1.65, 1.7, 1.2), (-1.15, 1.55, 1.8, 1.2),
                                         (-.5, 1.0, 1.5, 1.25)]])
    roots = VGroup()
    for dx in (-1.6, -.9, .7, 1.45):
        roots.add(VMobject(color=TEAL, stroke_width=3).set_points_as_corners(
            [[-2.25, -1.65, 0], [-2.25+dx*.5, -2.02, 0], [-2.25+dx, -2.28, 0]]))
    soil = Line([-5.65, -1.75, 0], [1.1, -1.75, 0], color=WHITE, stroke_width=2)
    return VGroup(soil, roots, trunk, branches, leaves)


def sway(leaves):
    leaves.add_updater(lambda m, dt: m.rotate(.008*dt, about_point=[-2.25, 0, 0]))


def gear(x, y, radius=1):
    points = []
    for j in range(48):
        a = TAU*j/48
        r = radius * (1 if j % 4 in (0, 3) else .84)
        points.append([x+r*np.cos(a), y+r*np.sin(a), 0])
    rim = Polygon(*points, color=TEAL, stroke_width=3, fill_color=TEAL, fill_opacity=.15)
    hub = Circle(radius*.27, color=TEAL, fill_color=BG, fill_opacity=1).move_to([x, y, 0])
    spokes = VGroup(*[Line([x, y, 0], [x+radius*.65*np.cos(a), y+radius*.65*np.sin(a), 0],
                          color=TEAL, stroke_width=5) for a in (0, TAU/3, 2*TAU/3)])
    return VGroup(rim, spokes, hub)


def machinery():
    a, b = gear(-3, -.25, 1.18), gear(-.95, .35, .97)
    a.add_updater(lambda m, dt: m.rotate(.13*dt, about_point=[-3, -.25, 0]))
    b.add_updater(lambda m, dt: m.rotate(-.16*dt, about_point=[-.95, .35, 0]))
    return VGroup(a, b)


def inflow(y=0):
    return Arrow([-6.25, y, 0], [-4.65, y, 0], color=GOLD, buff=0, stroke_width=12,
                 max_tip_length_to_length_ratio=.2)


def meters(order=2.0, heat=3.5):
    """Uncalibrated schematic comparison, not a quantitative entropy scale."""
    baseline = -1.7
    outlines, bars = VGroup(), VGroup()
    for x, h, col in ((3.15, order, TEAL), (5.35, heat, RED)):
        outlines.add(RoundedRectangle(width=.9, height=4.25, corner_radius=.12,
                                      color=col, stroke_width=2).move_to([x, baseline+2.125, 0]))
        bars.add(Rectangle(width=.70, height=max(h,.04), stroke_width=0,
                           fill_color=col, fill_opacity=.82).move_to([x, baseline+h/2, 0]))
    names = VGroup(label("order\ninside", 3.15, -2.3, 28, TEAL),
                   label("heat & disorder\noutside", 5.35, -2.3, 26, RED))
    return VGroup(outlines, bars, names)


def tree_world(scene, order=2, heat=3.5):
    b, t, m = boundary(), oak(), meters(order, heat)
    h = heat_motion()
    a = inflow()
    sun = VGroup(*[Arrow([x, 2.95, 0], [x+.35, 2.38, 0], buff=0, color=GOLD, stroke_width=4,
                         max_tip_length_to_length_ratio=.23) for x in (-4.6, -3.6)])
    scene.add(b, t, h, a, sun, m, schematic())
    return b, t, m, h, a, sun


class Plot:
    """Reference film's explicit affine data-to-scene transform."""
    def __init__(self, box, xr, yr, xticks=(), yticks=()):
        self.x0, self.x1, self.y0, self.y1 = box
        self.xr, self.yr = xr, yr
        self.parts = VGroup(Line(self.pt(xr[0], yr[0]), self.pt(xr[1], yr[0]), color=WHITE),
                            Line(self.pt(xr[0], yr[0]), self.pt(xr[0], yr[1]), color=WHITE))
        for v, s in xticks:
            p = self.pt(v, yr[0])
            self.parts.add(Line(p, p+DOWN*.10, color=WHITE), T(s, 24).next_to(p, DOWN, buff=.15))
        for v, s in yticks:
            p = self.pt(xr[0], v)
            self.parts.add(Line(p, p+LEFT*.1, color=WHITE), T(s, 24).next_to(p, LEFT, buff=.16))

    def pt(self, x, y):
        return np.array([self.x0+(x-self.xr[0])/(self.xr[1]-self.xr[0])*(self.x1-self.x0),
                         self.y0+(y-self.yr[0])/(self.yr[1]-self.yr[0])*(self.y1-self.y0), 0])


class S00Title(TitleCard):
    TITLE = "Order is paid for"
    LESSON = "Energy, Order and Coupled Reactions"

    def construct(self):
        c = living_chamber(self)
        self.add(heat_motion(), schematic())
        self.add(label(self.TITLE, 0, 3.2, 44),
                 label(self.LESSON, 0, -3.25, 26),
                 label("energy\nflows through", 4.3, .2, 34, GOLD))
        self.wait(2)


class S01Question(SpokenScene):
    def construct(self):
        c = living_chamber(self)
        self.add(schematic())
        self.at("the late 1890s")
        self.play(FadeIn(label("late 1890s", -2.25, 3.25, 32)), run_time=.45)
        self.at("a volunteer lived")
        self.play(Indicate(c[1][2], color=WHITE, scale_factor=1.025), run_time=.65)
        self.at("why would a scientist")
        self.play(FadeIn(label("Why live in\na sealed box?", 4.35, .25, 34)), run_time=.65)
        self.finish()


class S02Puzzle(SpokenScene):
    def construct(self):
        c = living_chamber(self)
        self.add(schematic())
        self.at("back then")
        self.play(c.animate.fade(.75), FadeIn(header("Do living bodies bend energy laws?")), run_time=.7)
        seed = acorn().move_to([4.25, -.95, 0])
        self.at("the laws of energy")
        self.play(FadeIn(seed), run_time=.5)
        tree = oak()
        drawing = VGroup(*tree[1:]).scale(.69).move_to([4.25, .1, 0])
        self.at("a seed grows")
        self.play(ReplacementTransform(seed, drawing), run_time=.9)
        self.at("a towering oak")
        self.play(FadeIn(label("order", 4.25, -2.3, 30, TEAL)), run_time=.4)
        self.at("builds order from nothing")
        q = label("?", 5.85, 2.23, 44)
        self.play(FadeIn(q), run_time=.35)
        self.play(FadeOut(q), run_time=.5)
        self.finish()


class S03Box(SpokenScene):
    def construct(self):
        c = living_chamber(self)
        self.add(schematic())
        self.at("wilbur atwater")
        self.play(FadeIn(header("Atwater, Rosa & Benedict")), run_time=.55)
        self.at("insulated walls")
        walls = label("insulated walls", -2.25, -3.05, 28)
        self.play(Circumscribe(c[0][0], color=WHITE, buff=.08), FadeIn(walls), run_time=1.2)
        self.at("water pipes carried")
        self.play(c[2].animate.set_color(BLUE), FadeIn(heat_motion()), run_time=.5)
        self.at("body heat out")
        self.play(FadeIn(label("heat out", 2.1, 2.6, 28, RED)), run_time=.4)
        g1 = gauge("CO2 out", 4.35, 1.85)
        g2 = gauge("water vapour out", 4.35, -.05)
        self.at("instruments tracked")
        self.play(FadeIn(g1[:2]), FadeIn(g2[:2]), run_time=.45)
        self.at("carbon dioxide")
        self.play(FadeIn(g1[2]), run_time=.35)
        self.at("water vapor")
        self.play(FadeIn(g2[2]), run_time=.35)
        tray = food_icon().move_to([-5.6, -1.5, 0])
        self.at("all food was weighed")
        self.add(tray)
        self.play(tray.animate.shift(RIGHT*.7), FadeIn(food_icon().move_to([4.35, -1.4, 0])),
                  FadeIn(label("food energy in", 4.35, -2.1, 28, GOLD)), FadeOut(walls),
                  FadeIn(label("up to 12 days", -2.25, -3.05, 28)), run_time=.55)
        self.finish()


class S04Question(SpokenScene):
    def construct(self):
        c = living_chamber(self)
        self.add(schematic())
        self.at("a volunteer resting")
        status = label("at rest\nbody stores steady", -2.25, -3.14, 28)
        self.play(FadeIn(status), run_time=.5)
        bars = comparison()
        self.at("eating weighed food")
        self.play(GrowFromEdge(bars[0], DOWN), FadeIn(bars[2][0]), run_time=.8)
        self.at("how should the heat")
        self.play(FadeIn(bars[1]), FadeIn(bars[2][1]), FadeIn(bars[3]),
                  FadeIn(label("Predict: heat out vs food energy in?", 0, 3.35, 36)), run_time=.7)
        self.finish()


class S05Predict(Scene):
    def construct(self):
        self.camera.background_color = BG
        prediction(self, active=False)
        self.wait(5)


class S06Reveal(SpokenScene):
    def construct(self):
        c, old, status, question = prediction(self, active=True)
        new = comparison(False)
        self.at("they come out nearly equal")
        self.play(FadeOut(old[3]), ReplacementTransform(old[1], new[1]), FadeOut(question), run_time=1.1)
        self.at("in atwater's trials")
        self.play(FadeIn(header("Heat nearly matches food energy")), run_time=.5)
        self.at("within a few percent")
        readout = VGroup(label("rest: within ~1.5%", -2.25, 2.78, 28),
                         label("exercise: within ~3%", 4.22, 2.78, 28))
        band = Rectangle(width=.98, height=.43, color=TEAL, fill_opacity=.95).move_to([5.28, 1.63, 0])
        self.play(FadeIn(readout), FadeIn(band),
                  FadeIn(label("exercise: heat + work", 4.25, -3.0, 24, TEAL)), run_time=.65)
        self.at("called the match")
        self.play(FadeOut(status), run_time=.3)
        self.at("reasonably near to proof")
        self.play(FadeIn(label('Atwater & Rosa: “reasonably near”\nto proof', -2.1, -3.08, 26)), run_time=.5)
        self.finish()


class S07FirstLaw(SpokenScene):
    def construct(self):
        c = living_chamber(self)
        self.add(schematic())
        card = label("Claim: body conserves energy", 0, 3.35, 30)
        evidence = label("Evidence: heat matched food (~1.5%)", 0, 2.88, 28)
        theory = label("Theory: first law", 0, -3.27, 30)
        self.at("that result ties evidence")
        self.play(FadeIn(card), run_time=.45)
        self.at("the first law of thermodynamics")
        self.play(FadeIn(evidence), FadeIn(theory), run_time=.6)
        gold = Rectangle(width=1.02, height=3.45, color=GOLD, fill_opacity=.8).move_to([2.9, .075, 0])
        output = VGroup()
        bottom = -1.65
        for height, col in ((2.5, RED), (.55, TEAL), (.4, GOLD)):
            output.add(Rectangle(width=1.02, height=height, color=col, fill_opacity=.8)
                       .move_to([5.55, bottom+height/2, 0]))
            bottom += height
        self.at("energy is never created")
        self.play(GrowFromEdge(gold, DOWN), FadeIn(label("food in", 2.9, -2.12, 28, GOLD)), run_time=.7)
        self.at("only converted between forms")
        self.play(TransformFromCopy(gold, output), FadeIn(label("=", 4.2, 0, 42)), run_time=.85)
        self.at("living bodies do not make energy")
        self.play(Indicate(VGroup(gold, output), scale_factor=1.02, color=GOLD), run_time=.7)
        self.at("food energy leaves as work")
        names = VGroup(label("work", 4.22, 1.12, 26, TEAL),
                       label("storage", 4.22, 1.6, 26, GOLD),
                       label("heat", 5.55, -2.12, 28, RED))
        self.play(FadeIn(names[:1]), run_time=.4)
        self.at("stored molecules")
        self.play(FadeIn(names[1]), run_time=.35)
        self.at("and heat")
        self.play(FadeIn(names[2]), run_time=.35)
        self.finish()


class S08Ledger(SpokenScene):
    def construct(self):
        c = living_chamber(self, False)
        self.add(schematic())
        self.at("real measurements")
        self.play(c.animate.scale(.36).move_to([-4.9, .35, 0]),
                  FadeIn(header("computed · simulated 24 h trial")), run_time=.8)
        p = Plot((-1.65, 5.7, -1.0, 2.1), (0, 24), (0, 2800),
                 xticks=((0, "0"), (12, "12"), (24, "24")), yticks=((0, "0"), (2800, "2,800")))
        self.play(FadeIn(p.parts), FadeIn(label("time (hours)", 2.1, -1.72, 26)),
                  FadeIn(label("energy (kcal)", -.4, 2.55, 26)), run_time=.5)
        ts = np.linspace(0, 24, 97)
        food = VMobject(color=GOLD, stroke_width=5).set_points_as_corners([p.pt(t, 2500*t/24) for t in ts])
        heat = VMobject(color=RED, stroke_width=3).set_points_as_corners([p.pt(t, 2550*t/24) for t in ts])
        self.at("percent difference")
        self.play(Create(food), Create(heat), FadeIn(label("food in: 2,500 kcal", 3.8, 2.65, 26, GOLD)),
                  FadeIn(label("heat out: 2,550 kcal", 3.8, 2.18, 26, RED)), run_time=.9)
        self.at("find the gap")
        self.play(FadeIn(label("gap: 2,550 − 2,500 = 50 kcal", 0, -2.32, 28, mono=True)), run_time=.5)
        self.at("divide that gap")
        self.play(FadeIn(label("50 ÷ 2,500 = 0.02", 0, -2.88, 28, mono=True)), run_time=.5)
        self.at("then express it")
        self.play(FadeIn(label("percent difference: 2.0%", 0, -3.44, 28, TEAL, True)), run_time=.5)
        self.at("never treat the raw gap")
        caution = label("divide by the\nreference value", -4.9, -1.6, 28, GOLD)
        self.play(FadeIn(caution), run_time=.5)
        self.finish()


class S09GuidingIdea(SpokenScene):
    def construct(self):
        c = living_chamber(self, False).scale(.36).move_to([-4.9, .35, 0])
        b, gears = boundary(), machinery()
        self.add(schematic())
        self.at("here is the rule")
        self.play(ReplacementTransform(c, b), FadeIn(gears), run_time=1)
        self.at("a living thing stays organized")
        self.play(FadeIn(header("Order is paid for", TEAL)), run_time=.5)
        self.at("only while energy flows through it")
        self.play(GrowArrow(inflow()), FadeIn(label("energy in", -4.9, .9, 28, GOLD)), run_time=.6)
        self.at("losing heat at every step")
        self.play(FadeIn(heat_motion()), FadeIn(label("heat out", 2.75, 2.7, 34, RED)),
                  FadeIn(footer("Order lasts only while energy flows through.", size=32)), run_time=.7)
        self.finish()


class S10SecondLaw(SpokenScene):
    def construct(self):
        b, gears, h = boundary(), machinery(), heat_motion()
        self.add(b, gears, h, inflow(), schematic())
        self.at("that steady heat loss")
        self.play(FadeIn(header("Second law of thermodynamics")), run_time=.6)
        packet = Square(.4, color=GOLD, fill_opacity=1).move_to([-5.15, 0, 0])
        self.at("every energy transfer")
        self.add(packet)
        self.play(packet.animate.move_to([-2.25, -.2, 0]), run_time=.75)
        work = Arrow([-2.25, -.2, 0], [.8, -.2, 0], color=TEAL, stroke_width=11, buff=0)
        rng = np.random.default_rng(42)
        dots = VGroup(*[Dot([rng.uniform(-4.8, .7), rng.uniform(.3, 1.8), 0], radius=.065, color=RED)
                        for _ in range(12)])
        for d in dots:
            d.velocity = rng.uniform(-.5,.5,3); d.velocity[2]=0
            def random_motion(mob, dt):
                mob.shift(mob.velocity*dt)
                x,y,_ = mob.get_center()
                if x < -5.4 or x > 1.3: mob.velocity[0] *= -1
                if y < .2 or y > 2.7: mob.velocity[1] *= -1
            d.add_updater(random_motion)
        self.at("increases total disorder")
        self.play(FadeOut(packet), gears.animate.fade(.65), GrowArrow(work), FadeIn(dots), run_time=.7)
        m = meters()
        self.at("some energy spreads out as heat")
        self.play(FadeIn(m[0]), GrowFromEdge(m[1], DOWN), run_time=.8)
        self.at("heat is just random molecular motion")
        self.play(FadeOut(gears), FadeIn(m[2]), FadeIn(label("work", -.65, -.82, 30, TEAL)),
                  FadeIn(footer("heat: random motion", RED)), run_time=.7)
        self.finish()


class S11Oak(SpokenScene):
    def construct(self):
        b, m = boundary(), meters(.45, .8)
        seed = acorn().move_to([-2.25, -1.46, 0])
        self.add(b, seed, m, schematic())
        self.at("now watch that seed")
        self.play(FadeIn(header("The same open boundary")), run_time=.5)
        tree = oak()
        self.at("become an oak tree")
        young = VGroup(tree[2], tree[3]).copy().scale(.35).move_to([-2.25,-.9,0])
        self.play(ReplacementTransform(seed, young),
                  FadeIn(tree[0]), run_time=1)
        self.at("plants capture light")
        rays = VGroup(*[Arrow([x,2.95,0], [x+.35,2.38,0], color=GOLD, buff=0, stroke_width=4)
                         for x in (-4.6,-3.6)])
        light_label = label("light in", -4.75, .1, 28, GOLD)
        mid_tree = VGroup(*tree[1:]).copy().scale(.62, about_point=[-2.25,-1.75,0])
        self.play(FadeIn(rays), FadeIn(light_label), Transform(young, mid_tree), run_time=.9)
        food = food_icon().move_to([.65,-1,0])
        animal_label = footer("food: animals & many microbes", GOLD)
        self.at("animals and many microbes")
        self.play(FadeIn(food), FadeIn(animal_label), run_time=.6)
        self.at("as wood and leaves build order inside")
        # Clear the temporary sapling with the same transition that grows the oak.
        self.play(Transform(young, VGroup(*tree[1:])), FadeOut(food), FadeOut(light_label), FadeOut(animal_label),
                  Transform(m[1][0], meters(2,3.5)[1][0]), run_time=1.5)
        self.at("every transfer releases heat")
        self.play(FadeIn(heat_motion()), Transform(m[1][1], meters(2,3.5)[1][1]), run_time=.8)
        self.finish()


class S12OpenSystem(SpokenScene):
    def construct(self):
        b,t,m,h,a,sun = tree_world(self)
        self.at("so the tree never breaks")
        self.play(FadeIn(header("Both laws hold")), run_time=.5)
        self.at("living things are open systems")
        open_label = label("open system", -2.25, -2.95, 30)
        self.play(FadeIn(open_label), run_time=.5)
        out = Arrow([.1,.3,0], [1.95,.3,0], color=RED, buff=0, stroke_width=7)
        self.at("energy enters")
        self.play(Indicate(a, color=GOLD), run_time=.45)
        self.at("and heat leaves")
        self.play(GrowArrow(out), run_time=.45)
        self.at("energy input must exceed")
        self.play(FadeOut(open_label), run_time=.2)
        flow_label = label("energy in > energy lost", -2.25, -2.98, 28, GOLD)
        self.play(FadeIn(flow_label), run_time=.4)
        self.at("outside disorder rises more")
        compare = VGroup(T("disorder out",26,RED),T(">",26),T("order in",26,TEAL))
        compare.arrange(RIGHT,buff=.12).move_to([3.95,-3.13,0])
        bracket = VGroup(Line([4.25,.3,0],[4.25,1.8,0],color=TEXT,stroke_width=2),
                         Line([4.1,.3,0],[4.4,.3,0],color=TEXT,stroke_width=2),
                         Line([4.1,1.8,0],[4.4,1.8,0],color=TEXT,stroke_width=2))
        self.play(FadeIn(compare), Create(bracket), run_time=.6)
        self.at("so both laws hold")
        checks = VGroup(label("creates energy", -4.3, -3.22, 28), label("breaks second law", -.75, -3.22, 28))
        self.play(FadeOut(flow_label), run_time=.2)
        self.play(FadeIn(checks), run_time=.35)
        crosses = VGroup(*[Line(c.get_left()+LEFT*.06, c.get_right()+RIGHT*.06, color=RED, stroke_width=4) for c in checks])
        for stroke in crosses:
            stroke.layout_ok = "covered"  # the requested deliberate strike-through
        for check in checks:
            check.layout_ok = "covered"
        self.play(Create(crosses), run_time=.4)
        self.finish()


class S13Rest(SpokenScene):
    def construct(self):
        b,t,m,h,a,sun = tree_world(self)
        self.add(header("The bill continues at rest"))
        lens = Circle(2.12, color=WHITE, stroke_width=3, fill_color=BG, fill_opacity=1).move_to([-2.25,-.05,0])
        membrane = VGroup(Line([-2.35,-1.85,0],[-2.35,1.7,0],color=WHITE,stroke_width=3),
                          Line([-2.13,-1.85,0],[-2.13,1.7,0],color=WHITE,stroke_width=3))
        pump = RoundedRectangle(width=.62,height=.83,corner_radius=.15,color=BLUE,fill_color=BLUE,fill_opacity=.6).move_to([-2.25,.35,0])
        ions = VGroup(*[Dot([x,y,0],radius=.095,color=TEAL) for x,y in
                        [(-3.6,-.7),(-3.35,.2),(-3.1,1),(-3.8,.7),(-3.1,-1.25),(-3.7,-.2),(-1.1,-.7),(-.8,.7)]])
        self.at("that bill never pauses")
        self.play(t.animate.fade(.8), FadeIn(lens), FadeIn(membrane), FadeIn(ions), run_time=.65)
        self.at("cells constantly spend energy")
        self.play(FadeIn(pump), FadeIn(label("pump", -3.0, 1.35, 28, BLUE)), run_time=.6)
        drive = Arrow([-.75,.35,0],[-1.8,.35,0],buff=0,color=BLUE,stroke_width=5)
        self.at("to hold gradients")
        energy_label = label("energy in", -5.15,.9,28,GOLD)
        self.play(GrowArrow(drive), ions[6].animate.move_to([-3.1,-.65,0]),
                  FadeIn(energy_label), run_time=.6)
        broken = VGroup(Line([-.95,-1.15,0],[-.6,-1.15,0],color=TEAL,stroke_width=6),
                        Line([-.42,-1.15,0],[-.1,-1.15,0],color=TEAL,stroke_width=6))
        self.at("repair damaged parts")
        self.play(FadeIn(broken), run_time=.3)
        self.play(broken[1].animate.shift(LEFT*.18), run_time=.5)
        self.at("cut off the flow")
        self.play(a.animate.set_opacity(.15), pump.animate.set_color(PURPLE), FadeOut(drive), FadeOut(energy_label),
                  FadeOut(broken), run_time=.45)
        self.at("order soon leaks away")
        leak = Arrow([-3.3,-.65,0],[-1,-.65,0],color=TEAL,buff=0,stroke_width=3)
        self.play(GrowArrow(leak), ions[0].animate.move_to([-1.15,-1,0]),
                  ions[2].animate.move_to([-.9,1.05,0]), ions[6].animate.move_to([-.8,-.2,0]),
                  Transform(m[1][0],meters(.45,3.5)[1][0]), run_time=1)
        self.finish()


class S14Idea(SpokenScene):
    def construct(self):
        b,m,h = boundary(),meters(.45,3.5),heat_motion()
        c = chamber().scale(.40).move_to([-4.1,-.25,0])
        t = oak().scale(.58).move_to([-.15,.05,0])
        t[0].put_start_and_end_on(t[0].get_start(), [1.3, t[0].get_start()[1], 0])  # keep soil inside the boundary
        self.add(b,c,t,m,h,schematic())
        self.at("life never bends physics")
        self.play(FadeIn(header("Life pays the bill")),run_time=.6)
        self.at("living things convert incoming energy")
        self.play(GrowArrow(inflow(-1.8)),run_time=.6)
        self.at("into work and order")
        self.play(Transform(m[1][0],meters()[1][0]),run_time=.6)
        self.at("while releasing heat outside")
        self.play(Indicate(m[1][1],color=RED,scale_factor=1.025),run_time=.6)
        self.at("order lasts only while energy")
        bits = VGroup(T("energy in",32,GOLD),T("→",32),T("order inside",32,TEAL),
                      T("+",32),T("heat outside",32,RED)).arrange(RIGHT,buff=.15).move_to([0,-3.25,0])
        self.play(FadeIn(bits),run_time=.65)
        self.finish()


class S15End(EndCard):
    LINE = "Life keeps order only while energy flows, paying in heat."
