"""Patch clamp: watching one channel open and shut  (Biochemistrypedia methods film)

Timed to the SPOKEN words: every self.at("...") cue waits for that phrase in audio/words.json.

COLOR MAP (one color per concept, whole video)
  BLUE   = the glass pipette and the amplifier (the apparatus)
  GREY   = membranes, cell outlines, structure, de-emphasised text
  PURPLE = ion channels (pores in the membrane)
  YELLOW = the current (arrows of current, the recorded trace, the unitary current i)
  GREEN  = a good seal, a control, the open probability
  RED    = leak, noise, the pitfall
  ORANGE = a solution you add or put in the pipette (agonist, ATP, serotonin, the pipette recipe)
  TEAL   = bath / chloride the cell owns
  GOLD   = dates and the closing rule
"""
import numpy as np
from bp_style import *  # noqa: F401,F403

PURPLE = "#B58CD9"
ORANGE = "#F29E4C"


# ---------------------------------------------------------------------------------------------
# helpers
# ---------------------------------------------------------------------------------------------
def lab(text, size=24, color=GREY, **kw):
    return T(text, size, color, **kw)


def lines(*texts, size=24, color=TEXT, buff=0.14, align=LEFT, colors=None):
    g = VGroup(*[T(t, size, (colors[i] if colors else color)) for i, t in enumerate(texts)])
    return g.arrange(DOWN, aligned_edge=align, buff=buff)


def arr(a, b, color=GREY, w=5, tip=0.2):
    return Arrow(a, b, buff=0.0, color=color, stroke_width=w, tip_length=tip,
                 max_tip_length_to_length_ratio=0.45, max_stroke_width_to_length_ratio=12)


def poly(pts, color=YELLOW, w=5):
    m = VMobject()
    m.set_points_as_corners([np.array([p[0], p[1], 0.0]) for p in pts])
    m.set_stroke(color, w)
    return m


def membrane(x0, x1, y, holes=(), h=0.3, hole_w=0.8, color=GREY):
    """Membrane bar with gaps (for channels) at the x positions in `holes`."""
    edges = [x0]
    segs = []
    for hx in sorted(holes):
        segs.append((edges[-1], hx - hole_w / 2))
        edges.append(hx + hole_w / 2)
    segs.append((edges[-1], x1))
    g = VGroup()
    for a, b in segs:
        if b - a > 0.02:
            g.add(RoundedRectangle(corner_radius=min(0.08, h / 2), width=b - a, height=h, stroke_color=color,
                                   stroke_width=2.5, fill_color=color, fill_opacity=0.35).move_to([(a + b) / 2, y, 0]))
    return g


class Chan(VGroup):
    """A channel: two posts through the membrane and a plug. Plug visible = closed, hidden = open."""

    def __init__(self, x, y, scale=1.0, closed=True):
        pw, h, gap = 0.3 * scale, 0.5 * scale, 0.2 * scale
        l = Rectangle(width=pw, height=h, stroke_color=PURPLE, stroke_width=2.5, fill_color=PURPLE, fill_opacity=0.55)
        r = l.copy()
        l.move_to([x - (gap + pw) / 2, y, 0])
        r.move_to([x + (gap + pw) / 2, y, 0])
        self.plug = Rectangle(width=gap + 0.02, height=h * 0.7, stroke_width=0, fill_color=PURPLE, fill_opacity=0.95)
        self.plug.move_to([x, y, 0])
        self.plug.set_opacity(1.0 if closed else 0.0)
        self.w = 2 * pw + gap
        self.cx, self.cy = x, y
        super().__init__(l, r, self.plug)

    def open(self):
        return self.plug.animate.set_opacity(0.0)

    def close(self):
        return self.plug.animate.set_opacity(1.0)


def pipette(tip, h=3.4, tip_w=1.1, top_w=2.2, solution=None):
    """Glass pipette as a trapezoid with an open tip. `solution` is a colour for its fill."""
    tx, ty = tip
    L = np.array([tx - tip_w / 2, ty, 0]); R = np.array([tx + tip_w / 2, ty, 0])
    UL = np.array([tx - top_w / 2, ty + h, 0]); UR = np.array([tx + top_w / 2, ty + h, 0])
    fill = Polygon(L, R, UR, UL, stroke_width=0, fill_color=solution or BLUE, fill_opacity=0.33 if solution else 0.10)
    wl = Line(UL, L, color=BLUE, stroke_width=5)
    wr = Line(UR, R, color=BLUE, stroke_width=5)
    g = VGroup(fill, wl, wr)
    g.tip = np.array([tx, ty, 0.0])
    return g


def cell_blob(c, r=0.9, color=GREY):
    return Circle(radius=r, stroke_color=color, stroke_width=3, fill_color=color, fill_opacity=0.10).move_to([c[0], c[1], 0])


def cur_arrows(x, y0, y1, n=1, color=YELLOW, spread=0.22):
    return VGroup(*[arr([x + (i - (n - 1) / 2) * spread, y0, 0], [x + (i - (n - 1) / 2) * spread, y1, 0], color, w=4, tip=0.16)
                    for i in range(n)])


def tag(text, color=GREY, size=24):
    return T(text, size, color)


# ---------------------------------------------------------------------------------------------
class S00Title(TitleCard):
    LESSON = "Methods library"
    TITLE = "Watching One Channel Open and Shut"


# ---------------------------------------------------------------------------------------------
class S01Problem(SpokenScene):
    """whole-cell current = sum of many pores; one pore's step hides in noise; one channel is inferred, never seen."""

    def construct(self):
        rng = np.random.RandomState(11)
        n = 11
        xs = np.linspace(-5.0, 5.0, n)
        my = 2.75
        mem = membrane(-6.3, 6.3, my, holes=xs, h=0.3, hole_w=0.46)
        chans = [Chan(x, my, 0.6, closed=True) for x in xs]
        mem_lbl = lab("many small pores", 26, PURPLE).move_to([0, 2.05, 0])

        # whole-cell sum trace (inward current drawn downwards)
        N = 140
        state = rng.rand(n) < 0.35
        counts = []
        for _ in range(N):
            flip = rng.rand(n) < 0.12
            state = np.where(flip, ~state, state)
            counts.append(int(state.sum()))
        x0, x1, y0 = -6.0, 6.0, 1.0
        pts = []
        for i, c in enumerate(counts):
            xa = x0 + (x1 - x0) * i / N
            xb = x0 + (x1 - x0) * (i + 1) / N
            pts += [[xa, y0 - 0.3 * c], [xb, y0 - 0.3 * c]]
        total = poly(pts, YELLOW, 5)
        base = DashedLine([x0, y0, 0], [x1, y0, 0], color=GREY, stroke_width=2)
        total_lbl = lab("current across the whole cell", 26, YELLOW).move_to([0, -2.1, 0])

        self.at("Membrane current")
        self.play(FadeIn(mem), *[FadeIn(c) for c in chans], FadeIn(mem_lbl), run_time=0.7)
        self.play(FadeIn(base), Create(total, run_time=2.0, rate_func=linear), FadeIn(total_lbl))
        # pores flicker
        self.at("opening and closing")
        flick = []
        for k in (1, 3, 4, 6, 8, 9):
            flick.append(chans[k].open())
        self.play(*flick, run_time=0.4)
        flick = [chans[k].close() for k in (1, 4, 8)] + [chans[k].open() for k in (0, 5, 10)]
        self.play(*flick, run_time=0.4)

        # one pore's step vs noise
        self.at("The steps of one pore")
        noise_y = -0.5
        tn = np.linspace(x0, x1, 260)
        nz = rng.randn(260) * 0.16
        step = np.where((tn > 1.2) & (tn < 3.0), -0.2, 0.0)
        nlin = poly([[a, noise_y + b + c] for a, b, c in zip(tn, nz, step)], RED, 3)
        nbase = DashedLine([x0, noise_y, 0], [x1, noise_y, 0], color=GREY, stroke_width=2)
        self.play(FadeOut(total), FadeOut(base), FadeOut(total_lbl), run_time=0.4)
        self.play(FadeIn(nbase), Create(nlin, run_time=1.2, rate_func=linear))
        noise_lbl = lab("noise of a large membrane", 26, RED).move_to([-3.0, -1.5, 0])
        box = DashedVMobject(Rectangle(width=1.8, height=0.9, stroke_color=YELLOW, stroke_width=3).move_to([2.1, noise_y - 0.1, 0]))
        q = T("?", 40, YELLOW, weight=BOLD).next_to(box, UP, buff=0.08)
        step_lbl = lab("one pore's step", 26, YELLOW).move_to([2.1, -1.5, 0])
        self.play(FadeIn(noise_lbl), Create(box), FadeIn(q), FadeIn(step_lbl), run_time=0.7)

        self.at("One open channel")
        self.play(FadeOut(noise_lbl), FadeOut(step_lbl), run_time=0.3)
        v = M("a few pA", 40, YELLOW).move_to([-2.2, -2.15, 0])
        v2 = lab("a few trillionths of an amp", 26, TEXT).move_to([2.6, -2.15, 0])
        v3 = lab("current of one open channel", 24, GREY).move_to([0, -3.0, 0])
        self.play(FadeIn(v, shift=UP * 0.15), run_time=0.4)
        self.at("a few trillionths")
        self.play(FadeIn(v2, shift=UP * 0.15), FadeIn(v3), run_time=0.5)

        self.at("Until single")
        keep = 5
        clear = VGroup(nlin, nbase, box, q, v, v2, v3)
        self.play(FadeOut(clear), *[c.animate.set_opacity(0.25) for k, c in enumerate(chans) if k != keep],
                  run_time=0.6)
        thousands = chip("thousands acting at once", PURPLE, 32).move_to([-3.0, -0.7, 0])
        one = chip("what one channel does", YELLOW, 32).move_to([3.6, -0.7, 0])
        qq = T("?", 56, YELLOW, weight=BOLD).next_to(one, DOWN, buff=0.2)
        inferred = lab("inferred, not seen", 28, GREY).move_to([0.3, -1.5, 0])
        a = arr(thousands.get_right() + [0.1, 0, 0], one.get_left() + [-0.1, 0, 0], GREY)
        self.at("had to be inferred")
        self.play(FadeIn(thousands, shift=RIGHT * 0.2), run_time=0.5)
        self.play(GrowArrow(a), FadeIn(one), FadeIn(qq), FadeIn(inferred), run_time=0.8)
        self.finish()


# ---------------------------------------------------------------------------------------------
def pow10(a, b, size=36, color=GREEN):
    """'10^a – 10^b Ω' with raised exponents, built from separate pieces (Menlo has no good superscripts)."""
    small = int(size * 0.58)
    parts = []
    x = M("10", size, color)
    ea = M(str(a), small, color).next_to(x, UR, buff=0.02).shift(DOWN * 0.12)
    dash = M("–", size, color).next_to(ea, RIGHT, buff=0.12).set_y(x.get_y())
    y = M("10", size, color).next_to(dash, RIGHT, buff=0.12).set_y(x.get_y())
    eb = M(str(b), small, color).next_to(y, UR, buff=0.02).shift(DOWN * 0.12)
    om = M("Ω", size, color).next_to(eb, RIGHT, buff=0.18).set_y(x.get_y())
    return VGroup(x, ea, dash, y, eb, om)


class S02Seal(SpokenScene):
    """pipette on membrane; seal resistance RISES on touch (leak, noise), jumps on suction (giga-seal, clean trace)."""

    def construct(self):
        my = -2.6
        px = -1.6
        tip0 = my + 0.15 + 0.22          # tip just above the membrane: leaky gap
        LX = -4.7                         # left label column
        mem = membrane(-6.3, 6.3, my, holes=[px], h=0.3, hole_w=0.8)
        ch = Chan(px, my, 1.0, closed=False)
        memlbl = lab("cell membrane", 24, GREY).move_to([-4.9, my - 0.55, 0])
        pip = pipette([px, tip0 + 3.0], h=5.0, tip_w=1.2, top_w=2.2)
        pip_lbl = lab("glass pipette", 26, BLUE).move_to([LX, 2.3, 0])

        self.at("A glass pipette")
        self.play(FadeIn(mem), FadeIn(ch), FadeIn(memlbl), FadeIn(pip), FadeIn(pip_lbl), run_time=0.5)
        self.at("a tip about")
        self.play(pip.animate.shift(DOWN * 3.0), FadeOut(pip_lbl), run_time=0.8)
        tipline = DoubleArrow([px - 0.62, tip0 + 0.5, 0], [px + 0.62, tip0 + 0.5, 0], buff=0, color=YELLOW,
                              stroke_width=3, tip_length=0.12)
        tip_lbl = lines("tip about", "1 µm across", size=24, color=YELLOW, buff=0.08, align=RIGHT).move_to([LX, -1.6, 0])
        self.play(Create(tipline), FadeIn(tip_lbl), run_time=0.4)

        self.at("slight suction")
        suc = arr([px, 0.2, 0], [px, 1.5, 0], BLUE, w=6, tip=0.25)
        suc_lbl = lab("slight suction", 24, BLUE).move_to([LX, 0.9, 0])
        self.play(GrowArrow(suc), FadeIn(suc_lbl), run_time=0.5)

        # --- what a seal must do (the target, not yet a measurement)
        self.at("The seal must resist")
        read_title = lab("seal resistance", 24, GREY).move_to([3.6, 3.15, 0])
        need = M("needed: above 1 GΩ", 28, GREEN).move_to([3.6, 2.5, 0])
        self.play(FadeOut(tipline), FadeOut(tip_lbl), FadeIn(read_title), FadeIn(need, shift=UP * 0.1), run_time=0.5)
        self.at("so current flows through the patch")
        flow = cur_arrows(px, my - 0.9, my + 1.4, n=2, spread=0.3)
        flow_lbl = lab("through the patch", 24, YELLOW).move_to([LX, -0.3, 0])
        self.play(*[GrowArrow(a) for a in flow], FadeIn(flow_lbl), run_time=0.6)
        self.at("and not around the rim")
        cross = VGroup(*[T("✕", 34, RED, weight=BOLD).move_to([px + s * 1.15, my + 0.6, 0]) for s in (-1, 1)])
        rim_lbl = lab("not around the rim", 24, RED).move_to([2.6, -1.5, 0])
        self.play(FadeIn(cross), FadeIn(rim_lbl), run_time=0.4)

        # --- early seals: the reading appears (rises from nothing) and leak is large
        self.at("earliest seals were")
        self.play(FadeOut(VGroup(suc, suc_lbl, flow, flow_lbl, cross, rim_lbl)), pip.animate.shift(DOWN * 0.12), run_time=0.5)
        gap_y = my + 0.27
        leak = VGroup(*[arr([px + s * 2.2, gap_y, 0], [px + s * 0.75, gap_y, 0], RED, w=6, tip=0.2) for s in (-1, 1)])
        read_new = M("10–20 MΩ", 38, RED).move_to([3.6, 1.7, 0])
        rng = np.random.RandomState(5)
        tx0, tx1, ty = 0.9, 6.2, -0.4
        tn = np.linspace(tx0, tx1, 200)
        nz = rng.randn(200) * 0.20
        step = np.where((tn > 3.0) & (tn < 4.3), -0.28, 0.0)
        noisy = poly([[a, ty + b + c] for a, b, c in zip(tn, nz, step)], RED, 3)
        trace_base = DashedLine([tx0, ty, 0], [tx1, ty, 0], color=GREY, stroke_width=2)
        self.play(FadeIn(read_new, shift=UP * 0.2), *[GrowArrow(a) for a in leak], run_time=0.5)
        leak_lbl = lab("leak around the rim", 24, RED).move_to([-4.7, my + 0.9, 0])
        self.play(FadeIn(leak_lbl), run_time=0.3)
        self.at("buried the signal")
        noise_lbl = lab("leak buries the signal in noise", 24, RED).move_to([3.55, -1.4, 0])
        self.play(FadeIn(trace_base), Create(noisy, run_time=0.9, rate_func=linear), FadeIn(noise_lbl))

        # --- slight suction closes the seal: leak shrinks, reading rises into the gigohm range
        self.at("describes seals of")
        suc2 = arr([px, 0.2, 0], [px, 1.5, 0], BLUE, w=6, tip=0.25)
        suc2_lbl = lab("slight suction", 24, BLUE).move_to([LX, 0.9, 0])
        small = VGroup(*[arr([px + s * 1.25, gap_y, 0], [px + s * 0.75, gap_y, 0], RED, w=3, tip=0.1) for s in (-1, 1)])
        self.play(pip.animate.shift(DOWN * 0.10), ReplacementTransform(leak, small), FadeOut(leak_lbl),
                  GrowArrow(suc2), FadeIn(suc2_lbl), run_time=0.6)
        rim2 = VGroup(Line([px - 0.6, my + 0.17, 0], [px - 1.0, my + 0.17, 0], color=GREEN, stroke_width=6),
                      Line([px + 0.6, my + 0.17, 0], [px + 1.0, my + 0.17, 0], color=GREEN, stroke_width=6))
        rng2 = np.random.RandomState(6)
        nz2 = rng2.randn(200) * 0.015
        step2 = np.where((tn > 2.2) & (tn < 3.3), -0.5, 0.0) + np.where((tn > 4.2) & (tn < 4.9), -0.5, 0.0)
        clean = poly([[a, ty + b + c] for a, b, c in zip(tn, nz2, step2)], YELLOW, 4)
        clean_lbl = lab("openings stand clear", 24, YELLOW).move_to([3.55, -1.4, 0])
        read_gig = pow10(9, 11, 36, GREEN).move_to([3.6, 1.7, 0])
        self.play(FadeOut(small), FadeIn(rim2), ReplacementTransform(noisy, clean), ReplacementTransform(noise_lbl, clean_lbl),
                  ReplacementTransform(read_new, read_gig), FadeOut(need), run_time=1.0)
        self.at("called")
        gl = lab("giga-seal", 32, GREEN, weight=BOLD).move_to([3.6, 0.9, 0])
        self.play(FadeIn(gl, scale=1.1), run_time=0.4)
        self.finish()


# ---------------------------------------------------------------------------------------------
class S03Modes(SpokenScene):
    """A cell-attached recording, followed by exposure of the cytoplasmic face."""

    def construct(self):
        px, my = -3.4, -2.35
        tip_y = my + 0.16
        pip = pipette([px, tip_y], h=4.45, tip_w=1.2, top_w=2.2)
        mem = membrane(-6.3, 0.1, my, holes=[px], hole_w=1.15)
        patch = membrane(px - 0.6, px + 0.6, my, holes=[px], hole_w=0.8)
        ch = Chan(px, my)
        amp = chip("Amplifier", BLUE, 28).move_to([px, 3.15, 0])
        wire = Line([px, amp.get_bottom()[1], 0], [px, -0.55, 0], color=BLUE, stroke_width=4)
        self.add(mem, patch, ch, pip, wire, amp)

        self.at("a voltage you choose", lead=0.50)
        volt = lab("Set voltage", 28, YELLOW).move_to([1.1, 3.15, 0])
        va = arr(volt.get_left() + LEFT * 0.15, amp.get_right() + RIGHT * 0.15, YELLOW, w=4)
        self.play(FadeIn(volt), GrowArrow(va), run_time=0.5)
        self.at("records the current", lead=0.45)
        read = lab("Record current", 28, YELLOW).move_to([1.15, 2.3, 0])
        ra = arr(amp.get_right() + [0.15, -0.18, 0], read.get_left() + LEFT * 0.15, YELLOW, w=4)
        vc = lab("Voltage clamp", 36, TEXT, weight=BOLD).move_to([1.3, 1.43, 0])
        self.play(FadeIn(read), GrowArrow(ra), FadeIn(vc), run_time=0.55)
        self.at("That is voltage clamp", lead=0.45)
        self.play(Indicate(amp, color=BLUE, scale_factor=1.10), run_time=0.55)

        self.at("the cell -attached", lead=0.50)
        ca = lab("Cell-attached", 32, TEXT, weight=BOLD).move_to([px, -3.12, 0])
        self.play(FadeIn(ca), run_time=0.4)

        sol = pipette([px, tip_y], h=4.45, tip_w=1.2, top_w=2.2, solution=ORANGE)[0]
        sol.set_z_index(-1)
        agonist = Dot([px - 0.30, -0.85, 0], radius=0.11, color=ORANGE)
        ag = lab("Agonist", 28, ORANGE).move_to([-5.45, -0.91, 0])
        self.at("Put an agonist", lead=0.45)
        self.play(FadeIn(sol), FadeIn(agonist, shift=DOWN * 0.3), FadeIn(ag),
                  FadeOut(VGroup(volt, va, read, ra, vc)), run_time=0.5)
        self.at("opens the channel", lead=0.70)
        self.play(agonist.animate.move_to([px - 0.25, my + 0.30, 0]), run_time=0.45)
        self.play(ch.open(), run_time=0.25)

        tx0, tx1, ty = -0.05, 6.1, 0.6
        base = DashedLine([tx0, ty, 0], [tx1, ty, 0], color=GREY, stroke_width=2)
        steps = poly([[tx0, ty], [0.8, ty], [0.8, -0.7], [1.9, -0.7], [1.9, ty],
                      [2.9, ty], [2.9, -0.7], [3.55, -0.7], [3.55, ty],
                      [4.45, ty], [4.45, -0.7], [5.45, -0.7], [5.45, ty], [tx1, ty]], YELLOW)
        trace_title = lab("Current through the patch", 28, YELLOW).move_to([3.0, 1.45, 0])
        example = lab("Idealized example", 28, TEXT).move_to([3.0, -1.55, 0])
        self.at("one channel's openings", lead=0.72)
        self.play(FadeIn(base), FadeIn(trace_title), FadeIn(example), Create(steps, rate_func=linear),
                  run_time=1.4)

        # Lift the same patch off the cell. Its cytoplasmic face is now in the bath.
        lift = UP * 1.28
        bath = RoundedRectangle(corner_radius=0.1, width=5.8, height=2.7, stroke_color=TEAL,
                                stroke_width=2, fill_color=TEAL, fill_opacity=0.12).move_to([px, -1.95, 0])
        bath.set_z_index(-2)
        bath_label = lab("Bath", 28, TEAL).move_to([-5.53, -2.65, 0])
        raised = [px, tip_y + lift[1]]
        inside_sol = pipette(raised, h=3.53, tip_w=1.2, top_w=2.0, solution=ORANGE)[0]
        inside_sol.set_z_index(-1)
        self.at("Pull the patch off", lead=0.45)
        self.play(FadeOut(VGroup(wire, amp, ca, ag, base, steps, trace_title, example)), ch.close(), run_time=0.3)
        self.play(Transform(pip, pipette(raised, h=3.53, tip_w=1.2, top_w=2.0)),
                  Transform(sol, inside_sol), patch.animate.shift(lift), ch.animate.shift(lift),
                  agonist.animate.shift(lift), FadeOut(mem), FadeIn(bath), FadeIn(bath_label), run_time=0.8)

        face = lab("Cytoplasmic face", 30, GREEN).move_to([2.5, -1.5, 0])
        pointer = arr(face.get_left() + LEFT * 0.18, [px + 0.31, my + lift[1] - 0.27, 0], GREEN, w=4)
        self.at("cytoplasmic face", lead=0.48)
        self.play(FadeIn(face), GrowArrow(pointer), run_time=0.45)
        title = lab("Inside-out patch", 32, TEXT, weight=BOLD).move_to([2.5, 1.33, 0])
        self.at("an inside -out patch", lead=0.50)
        self.play(FadeIn(title), run_time=0.45)
        fresh = lab("Change the bath solution", 28, ORANGE).move_to([2.5, -2.65, 0])
        self.at("change the solution", lead=0.50)
        self.play(bath.animate.set_fill(ORANGE, 0.20).set_stroke(ORANGE),
                  bath_label.animate.set_color(ORANGE), FadeIn(fresh), run_time=0.8)
        self.finish()


# ---------------------------------------------------------------------------------------------
class S04Inside(SpokenScene):
    """Follow one seal through break-in and withdrawal, then revisit the intact patch."""

    def construct(self):
        cx, cy, r = -1.3, -1.49, 1.52
        half_tip = 0.65
        rim_angle = np.arccos(half_tip / r)
        y = cy + r * np.sin(rim_angle)
        center = np.array([cx, cy, 0])
        h = 2.60

        def point(dx, dy):
            return np.array([cx + dx, y + dy, 0])

        def edge(start, control_a, control_b, end, color=GREY, width=4):
            return CubicBezier(point(*start), point(*control_a), point(*control_b), point(*end),
                               color=color, stroke_width=width)

        def patch_halves(bow):
            return [edge((side * half_tip, 0), (side * 0.43, bow), (side * 0.21, bow), (0, bow))
                    for side in (-1, 1)]

        def particles(positions, color, radius=0.085):
            return VGroup(*[Dot(point(dx, dy), radius=radius, color=color) for dx, dy in positions])

        def heading(text):
            return lab(text, 34, TEXT, weight=BOLD).move_to([3.5, 1.15, 0])

        def detail(text, y_pos, color=TEXT):
            return lab(text, 28, color).move_to([3.5, y_pos, 0])

        body = cell_blob([cx, cy], r).set_stroke(opacity=0)
        body.set_z_index(-2)
        outline = Arc(radius=r, start_angle=np.pi - rim_angle, angle=np.pi + 2 * rim_angle,
                      arc_center=center, color=GREY, stroke_width=3)
        pipe = pipette([cx, y], h=h, tip_w=2 * half_tip, top_w=2.2, solution=ORANGE)
        left_flap, right_flap = patch_halves(0.13)
        seals = particles([(-half_tip, 0), (half_tip, 0)], GREEN, radius=0.095)
        from_pipe = particles([(-0.29, 0.76), (0.24, 1.00), (-0.43, 1.7), (0.45, 1.78)], ORANGE)
        from_cell = particles([(-0.17, -0.57), (0.29, -0.8), (-0.78, -1.38), (0.76, -1.56)], TEAL)
        title = heading("Sealed patch")
        self.add(body, outline, pipe, left_flap, right_flap, seals, from_pipe, from_cell, title)

        suction = arr(point(0, 0.53), point(0, 2.02), YELLOW, w=9, tip=0.30)
        suction_label = detail("Stronger suction", 0.44, YELLOW)
        bowed_left, bowed_right = patch_halves(0.48)
        self.at("a stronger pulse", lead=0.55)
        self.play(GrowArrow(suction), FadeIn(suction_label), pipe[0].animate.set_fill(ORANGE, opacity=0.55),
                  Transform(left_flap, bowed_left),
                  Transform(right_flap, bowed_right), run_time=0.55)

        torn = [edge((side * half_tip, 0), (side * 0.55, 0.18),
                     (side * 0.51, 0.20), (side * 0.46, 0.25)) for side in (-1, 1)]
        self.at("membrane breaks", lead=0.48)
        self.play(Transform(left_flap, torn[0]), Transform(right_flap, torn[1]),
                  pipe[0].animate.set_fill(ORANGE, opacity=0.33),
                  FadeOut(suction, shift=UP * 0.30), FadeOut(suction_label), run_time=0.42)
        opened = heading("Open patch")
        self.play(ReplacementTransform(title, opened), run_time=0.32)

        # Both colors pass through the new opening, then spread to either side.
        pipe_ends = [(-0.63, -1.75), (0.58, -1.31), (0.09, -2.12)]
        cell_ends = [(-0.36, 1.45), (0.33, 2.04)]
        exchange = [
            MoveAlongPath(dot, CubicBezier(dot.get_center(), point(0, middle), point(0, -middle), point(*end)))
            for dots, ends, middle in ((from_pipe, pipe_ends, 0.22), (from_cell, cell_ends, -0.22))
            for dot, end in zip(dots, ends)
        ]
        self.at("gains access", lead=0.35)
        self.play(LaggedStart(*exchange[:2], lag_ratio=0.16),
                  body.animate.set_fill(TEAL, opacity=0.28), run_time=1.5)
        self.at("whole cell mode", lead=0.58)
        whole = heading("Whole-cell mode")
        self.play(ReplacementTransform(opened, whole), run_time=0.43)
        source = detail("Pipette solution", 0.42, ORANGE)
        interior = detail("Cytoplasm", -0.20, TEAL)
        self.at("Ions and small molecules", lead=0.45)
        self.play(LaggedStart(*exchange[2:], lag_ratio=0.28), FadeIn(source), FadeIn(interior),
                  body.animate.set_fill(GREY, opacity=0.20), run_time=1.65)
        self.at("the cytoplasm", lead=0.3)
        self.play(from_pipe[0].animate.shift(LEFT * 0.21 + DOWN * 0.11),
                  from_pipe[1].animate.shift(RIGHT * 0.20 + DOWN * 0.12),
                  from_cell[0].animate.shift(UP * 0.22), run_time=0.7)

        withdrawal = 0.76
        pinch = 0.30
        attached = [edge((side * half_tip, 0), (side * 0.43, 0.08),
                         (side * 0.42, 0.61), (side * half_tip, withdrawal)) for side in (-1, 1)]
        self.at("Pull away", lead=0.40)
        self.play(pipe.animate.shift(UP * withdrawal), seals.animate.shift(UP * withdrawal),
                  from_pipe[-1].animate.shift(UP * withdrawal),
                  from_cell[0].animate.shift(UP * withdrawal), from_cell[1].animate.shift(UP * withdrawal),
                  Transform(left_flap, attached[0]), Transform(right_flap, attached[1]),
                  FadeOut(VGroup(whole, source, interior)), run_time=0.82)

        # Each strand constricts at its midpoint. The top flaps join each other at the
        # pipette, and the lower flaps join each other at the cell.
        sides = (-1, 1)
        lower = [edge((side * half_tip, 0), (side * 0.43, 0.02),
                      (side * 0.31, 0.11), (side * 0.30, pinch)) for side in sides]
        upper = [edge((side * 0.30, pinch), (side * 0.32, 0.55),
                      (side * 0.52, 0.66), (side * half_tip, withdrawal)) for side in sides]
        self.remove(left_flap, right_flap)
        self.add(*lower, *upper)
        closed_cell = [edge((side * half_tip, 0), (side * 0.47, 0.08),
                            (side * 0.24, 0.14), (0, 0.14)) for side in sides]
        closed_tip = [edge((0, withdrawal - 0.26), (side * 0.23, withdrawal - 0.26),
                           (side * 0.46, withdrawal - 0.06), (side * half_tip, withdrawal))
                      for side in sides]
        self.at("the membrane reseals", lead=0.78)
        self.play(*(Transform(old, new) for old, new in zip(lower + upper, closed_cell + closed_tip)),
                  run_time=0.72)

        outside = VGroup(*[edge((0, withdrawal - 0.34), (side * 0.24, withdrawal - 0.34),
                                (side * 0.48, withdrawal - 0.15), (side * 0.68, withdrawal - 0.04),
                                TEAL, 3) for side in sides])
        outside_label = detail("Extracellular face", 0.34, TEAL)
        bath_label = detail("Facing the bath", -0.25, TEAL)
        pointer = arr(outside_label.get_left() + LEFT * 0.16, point(0.71, withdrawal - 0.22),
                      TEAL, w=4, tip=0.18)
        self.at("extracellular face", lead=0.47)
        self.play(Create(outside), GrowArrow(pointer), FadeIn(outside_label), FadeIn(bath_label), run_time=0.5)
        outside_out = heading("Outside-out patch")
        self.at("outside -out patch", lead=0.5)
        self.play(FadeIn(outside_out), run_time=0.45)

        # Return to an intact membrane for the perforated configuration.
        perforated_pipe = pipette([cx, y], h=h, tip_w=2 * half_tip, top_w=2.2, solution=ORANGE)
        retained = particles([(-0.29, -0.62), (0.31, -0.82), (-0.78, -1.38), (0.76, -1.56)], TEAL)
        reservoir = particles([(-0.29, 0.76), (0.24, 1.0), (-0.43, 1.7), (0.45, 1.78)], ORANGE)
        self.at("Perforated patch uses", lead=0.5)
        self.play(FadeOut(VGroup(pipe, seals, from_cell, from_pipe, *lower, *upper, outside, pointer,
                                 outside_label, bath_label, outside_out)),
                  body.animate.set_fill(GREY, opacity=0.10), run_time=0.28)
        intact_patch = VGroup(*patch_halves(0.13))
        self.add(perforated_pipe, reservoir, retained, intact_patch)
        perforated = heading("Perforated patch")
        self.play(FadeIn(perforated), run_time=0.4)

        pore_xs = [cx - 0.38, cx, cx + 0.38]
        perforated_patch = membrane(cx - half_tip, cx + half_tip, y + 0.07, holes=pore_xs, h=0.18, hole_w=0.22)
        pores = VGroup(*[Chan(x, y + 0.07, scale=0.28, closed=False) for x in pore_xs])
        pore_names = detail("Gramicidin or nystatin", 0.42, PURPLE)
        self.at("a pore former", lead=0.40)
        self.play(FadeOut(intact_patch), FadeIn(perforated_patch), FadeIn(pores), FadeIn(pore_names),
                  run_time=0.5)
        pulse = cur_arrows(cx, y + 0.57, y - 0.52, n=3, spread=0.38)
        access = detail("Electrical access", -0.22, YELLOW)
        self.at("electrical access", lead=0.38)
        self.play(LaggedStart(*(GrowArrow(arrow) for arrow in pulse), lag_ratio=0.18), FadeIn(access),
                  body.animate.set_fill(TEAL, opacity=0.25), run_time=0.48)
        keep = detail("Most cell contents stay", -0.91, TEAL)
        self.at("while the cell keeps", lead=0.40)
        self.play(FadeOut(pulse), body.animate.set_fill(GREY, opacity=0.10),
                  Indicate(retained, color=TEAL, scale_factor=1.11), FadeIn(keep),
                  run_time=0.65)

        amplifier = chip("Amplifier", BLUE, 30).move_to([3.5, 2.33, 0])
        wire = poly([[cx, y + h - 0.53], [cx, 2.86], [1.57, 2.86], [1.57, 2.33],
                     [amplifier.get_left()[0], 2.33]], BLUE, 3)
        mode = heading("Voltage clamp")
        set_voltage = detail("Set voltage", 0.25, YELLOW)
        record_current = detail("Record current", -0.42, YELLOW)
        self.at("The amplifier can", lead=0.5)
        self.play(FadeOut(VGroup(perforated, pore_names, access, keep)), FadeIn(amplifier), Create(wire),
                  run_time=0.32)
        self.play(FadeIn(VGroup(mode, set_voltage, record_current)), run_time=0.28)
        current_clamp = heading("Current clamp")
        set_current = detail("Set current", 0.25, YELLOW)
        record_voltage = detail("Record voltage", -0.42, YELLOW)
        self.at("do the reverse", lead=0.22)
        self.play(FadeOut(VGroup(mode, set_voltage, record_current)), run_time=0.22)
        self.play(FadeIn(VGroup(current_clamp, set_current, record_voltage)), run_time=0.26)
        self.at("set the current", lead=0.40)
        self.play(Indicate(set_current, color=YELLOW, scale_factor=1.16), run_time=0.46)
        self.at("record the voltage", lead=0.38)
        self.play(Indicate(record_voltage, color=YELLOW, scale_factor=1.16), run_time=0.46)
        self.finish()


# ---------------------------------------------------------------------------------------------
class S05Reading(SpokenScene):
    """read an idealised single-channel trace: level, step height, open fraction; control vs drug."""

    def construct(self):
        x0, x1 = -4.4, 3.4
        sx = x1 - x0
        d = -1.0
        RC = 5.0                      # right column centre

        def X(t):
            return x0 + t * sx

        y1 = 0.9
        g1 = VGroup()
        iv1 = [(0.08, 0.16), (0.37, 0.43), (0.71, 0.77)]
        a = poly([[X(0), y1], [X(0.08), y1]])
        b = poly([[X(0.08), y1], [X(0.08), y1 + d], [X(0.16), y1 + d]])
        c = poly([[X(0.16), y1 + d], [X(0.16), y1], [X(0.37), y1]])
        rest = poly([[X(0.37), y1], [X(0.37), y1 + d], [X(0.43), y1 + d], [X(0.43), y1], [X(0.71), y1], [X(0.71), y1 + d],
                     [X(0.77), y1 + d], [X(0.77), y1], [X(1.0), y1]])
        zero_l = lab("closed", 24, GREY).move_to([-5.45, y1, 0])
        open_l = lab("open", 24, GREY).move_to([-5.45, y1 + d, 0])
        zline = DashedLine([x0 - 0.1, y1, 0], [x1, y1, 0], color=GREY, stroke_width=2)

        self.at("The trace sits")
        hdr = lab("Reading one record", 32, TEXT, weight=BOLD).move_to([-2.6, 3.2, 0])
        self.play(FadeIn(zline), FadeIn(hdr), run_time=0.3)
        self.at("sits at zero")
        self.play(FadeIn(zero_l), Create(a, run_time=0.7, rate_func=linear))
        self.at("steps to a fixed level")
        self.play(FadeIn(open_l), Create(b, run_time=0.8, rate_func=linear))
        self.at("and steps back")
        self.play(Create(c, run_time=0.7, rate_func=linear))
        g1.add(zline, zero_l, open_l, a, b, c, rest)

        self.at("The step height")
        self.play(Create(rest, run_time=1.0, rate_func=linear))
        brace = DoubleArrow([X(0.08) - 0.28, y1, 0], [X(0.08) - 0.28, y1 + d, 0], buff=0, color=YELLOW, stroke_width=4, tip_length=0.15)
        i_l = lines("unitary", "current, i", size=26, color=YELLOW, buff=0.05, align=ORIGIN).move_to([X(0.57), y1 + d / 2, 0])
        self.play(GrowFromCenter(brace), FadeIn(i_l), run_time=0.5)
        g1.add(brace)

        self.at("The fraction of time")
        shades = VGroup(*[Rectangle(width=(b2 - a2) * sx, height=-d, stroke_width=0, fill_color=GREEN, fill_opacity=0.35)
                          .move_to([X((a2 + b2) / 2), y1 + d / 2, 0]) for a2, b2 in iv1])
        po = lab("open probability: fraction of time open", 26, GREEN, weight=BOLD).move_to([X(0.5), y1 + d - 0.55, 0])
        self.play(FadeOut(i_l), FadeIn(shades), FadeIn(po), run_time=0.6)
        g1.add(shades)

        self.at("In this idealized example")
        tagx = lab("IDEALIZED EXAMPLE", 24, GOLD, weight=BOLD).move_to([4.5, 3.2, 0])
        lv = M("−2 pA", 28, YELLOW).move_to([-5.4, y1 + d - 0.55, 0])
        self.play(FadeIn(tagx), FadeIn(lv), run_time=0.4)
        g1.add(lv)
        self.at("milliseconds of one second")
        t200 = M("open 200 ms of 1 s", 26, GREEN).move_to([X(0.5), y1 + d - 0.55, 0])
        self.play(ReplacementTransform(po, t200), run_time=0.4)
        g1.add(t200)
        self.at("Open probability is")
        p1 = M("P_o = 0.2", 30, GREEN, weight=BOLD).move_to([RC, y1 + d / 2, 0])
        self.play(FadeIn(p1, scale=1.1), run_time=0.4)
        g1.add(p1)

        # --- after a drug
        self.at("After a drug")
        self.play(g1.animate.shift(UP * 1.0), run_time=0.5)
        y2 = -1.0
        iv2 = [(0.05, 0.20), (0.30, 0.45), (0.55, 0.70), (0.80, 0.85)]
        pts = [[X(0), y2]]
        for a2, b2 in iv2:
            pts += [[X(a2), y2], [X(a2), y2 + d], [X(b2), y2 + d], [X(b2), y2]]
        pts.append([X(1.0), y2])
        tr2 = poly(pts)
        zline2 = DashedLine([x0 - 0.1, y2, 0], [x1, y2, 0], color=GREY, stroke_width=2)
        drug = lab("after a drug", 26, ORANGE, weight=BOLD).move_to([-4.6, y2 + 0.5, 0])
        lv2 = M("−2 pA", 28, YELLOW).move_to([-5.4, y2 + d - 0.55, 0])
        self.play(FadeIn(zline2), FadeIn(drug), FadeIn(lv2), Create(tr2, run_time=1.6, rate_func=linear))
        shades2 = VGroup(*[Rectangle(width=(b2 - a2) * sx, height=-d, stroke_width=0, fill_color=GREEN, fill_opacity=0.35)
                           .move_to([X((a2 + b2) / 2), y2 + d / 2, 0]) for a2, b2 in iv2])
        self.play(FadeIn(shades2), run_time=0.3)
        self.at("milliseconds a second")
        t500 = M("open 500 ms of 1 s", 26, GREEN).move_to([X(0.5), y2 + d - 0.55, 0])
        self.play(FadeIn(t500), run_time=0.4)
        self.at("Open probability is", nth=1)
        p2 = M("P_o = 0.5", 30, GREEN, weight=BOLD).move_to([RC, y2 + d / 2, 0])
        self.play(FadeIn(p2, scale=1.1), run_time=0.4)

        self.at("The drug changed gating")
        c1 = chip("gating changed", GREEN, 26).move_to([-2.4, -3.2, 0])
        c2 = chip("level (i) unchanged", YELLOW, 26).move_to([2.3, -3.2, 0])
        self.play(FadeIn(c1, shift=UP * 0.15), run_time=0.5)
        self.at("not conduction")
        self.play(FadeIn(c2, shift=UP * 0.15), run_time=0.5)
        self.finish()

# ---------------------------------------------------------------------------------------------
class S06Pitfalls(SpokenScene):
    """A lost closure, then the GABA-A reversal and the effect of pipette chloride."""

    def construct(self):
        def caption(text, x, y, color=TEXT, size=28):
            return lab(text, size, color).move_to([x, y, 0])

        # One simulated channel record before and after the short closures are lost.
        def trace_x(t):
            return -5.3 + 10.6 * t

        def trace(y, short_closures, color):
            open_y = y - 0.78
            start, stop = trace_x(0.08), trace_x(0.9)
            points = [[trace_x(0), y], [start, y], [start, open_y]]
            for t in short_closures:
                x, end = trace_x(t), trace_x(t + 0.025)
                points.extend([[x, open_y], [x, y], [end, y], [end, open_y]])
            points.extend([[stop, open_y], [stop, y], [trace_x(1), y]])
            return poly(points, color, 5)

        raw = trace(1.5, (0.3, 0.5, 0.7), GREY)
        raw_label = caption("What the channel did", 0, 2.12)
        schematic = caption("Schematic", 0, 3.16)
        filtered = trace(-0.82, (), YELLOW)
        filtered_label = caption("What the recording shows", 0, -0.20, YELLOW)
        report = chip("Report filter and sampling rate", GREEN, 28).move_to([0, -2.85, 0])
        self.add(raw_label, schematic, raw)
        closure_ticks = VGroup(*[
            poly([[trace_x(t), 0.72], [trace_x(t), 1.5], [trace_x(t + 0.025), 1.5],
                  [trace_x(t + 0.025), 0.72]], RED, 5)
            for t in (0.3, 0.5, 0.7)
        ])
        self.at("closures shorter", lead=0.45)
        self.play(FadeIn(closure_ticks), run_time=0.45)
        self.at("vanish from the trace", lead=0.45)
        self.play(FadeIn(filtered_label), Create(filtered, rate_func=linear), run_time=0.95)
        self.at("so report the filter", lead=0.35)
        self.play(FadeIn(report), run_time=0.4)

        radius, cell_y = 1.30, -0.68
        cell_top = cell_y + radius
        left_x, right_x = -3.23, 3.23
        cell_a = cell_blob([left_x, cell_y], radius)
        p_a = pipette([left_x, cell_top - 0.05], h=2.18, tip_w=0.82, top_w=1.64, solution=ORANGE)
        open_tip = Line([left_x - 0.37, cell_top, 0], [left_x + 0.37, cell_top, 0],
                        color=BG, stroke_width=7)
        native = chip("Cl⁻", TEAL, 30).move_to([left_x, cell_y - 0.28, 0])
        recipe = chip("Cl⁻", ORANGE, 30).move_to([left_x, cell_top + 1.1, 0])
        whole_cell = caption("Whole-cell", left_x, 3.17, size=32)
        whole_setup = VGroup(cell_a, open_tip, p_a, native, recipe, whole_cell)
        preview = whole_setup.copy().shift(RIGHT * (right_x - left_x))
        recipe_label = caption("Reversal follows the recipe", left_x, -2.68, ORANGE)

        self.at("And a conventional", lead=0.35)
        self.play(FadeOut(VGroup(raw, raw_label, schematic, closure_ticks, filtered, filtered_label, report)),
                  run_time=0.27)
        self.play(FadeIn(preview), run_time=0.4)
        self.at("the cell's chloride", lead=0.46)
        self.play(Indicate(preview[3], color=TEAL, scale_factor=1.13), run_time=0.51)

        # Keep chloride motion and conventional current in separate, labeled regions.
        receptor_x = -3.3
        g_mem = membrane(-6.15, -0.55, 0, holes=[receptor_x], h=0.37, hole_w=1.65)
        receptor = Chan(receptor_x, 0, scale=2.0)
        outside = caption("Outside", -5.18, 0.78)
        inside = caption("Inside", -5.18, -0.78)
        receptor_title = caption("GABA-A receptor", receptor_x, 2.85, PURPLE, size=32)
        gaba = chip("GABA", ORANGE, 28).move_to([-4.88, 1.95, 0])
        ligand = Dot([-4.32, 1.46, 0], radius=0.12, color=ORANGE)
        chloride = caption("Chloride (Cl⁻)", -1.72, -1.9, TEAL)
        self.at("is the main inhibitory", lead=0.72)
        self.play(FadeIn(g_mem), FadeIn(receptor), FadeIn(outside), FadeIn(inside), run_time=0.4)
        self.play(FadeIn(gaba), FadeIn(ligand), run_time=0.33)
        self.at("brain and the", lead=0.47)
        self.play(FadeOut(preview), FadeIn(receptor_title),
                  ligand.animate.move_to([receptor_x - 0.54, 0.64, 0]), run_time=0.5)
        self.play(receptor.open(), FadeIn(chloride), run_time=0.28)

        rail_y = -0.77
        rail = Line([1.10, rail_y, 0], [6, rail_y, 0], color=GREY, stroke_width=3)
        tick = Line([3.55, rail_y - 0.18, 0], [3.55, rail_y + 0.18, 0], color=TEXT, stroke_width=3)
        marker = Dot([1.84, rail_y, 0], radius=0.11, color=YELLOW)
        scale = caption("Membrane voltage", 3.55, -0.27)
        voltage_schematic = caption("Schematic", 3.55, 3.20)
        below = caption("Below reversal", 3.55, -1.46)
        at_reversal = caption("At reversal", 3.55, -1.46)
        above = caption("Above reversal", 3.55, -1.46)
        inward = caption("Inward current", 3.55, 0.47, YELLOW)
        zero = caption("Zero net current", 3.55, 0.63, YELLOW, size=36)
        outward = caption("Outward current", 3.55, 0.47, YELLOW)
        down = arr([3.55, 2.64, 0], [3.55, 0.94, 0], YELLOW, w=9, tip=0.28)
        up = arr([3.55, 0.94, 0], [3.55, 2.64, 0], YELLOW, w=9, tip=0.28)

        def chloride_packet(start_y):
            return VGroup(*[Dot([receptor_x + dx, start_y + dy, 0], radius=0.085, color=TEAL)
                            for dx, dy in ((-0.075, -0.18), (0.076, 0.17))])

        going_out = chloride_packet(-1.17)
        going_in = chloride_packet(1.17)
        self.at("a chloride channel", lead=0.43)
        self.play(FadeIn(going_out), FadeIn(VGroup(rail, tick, marker, scale, below, inward, voltage_schematic)),
                  GrowArrow(down), run_time=0.45)
        self.play(going_out.animate.shift(UP * 2.34), run_time=1.18, rate_func=linear)

        self.at("the net current", lead=0.56)
        self.play(marker.animate.move_to([3.55, rail_y, 0]), FadeOut(below), FadeOut(inward), FadeOut(down),
                  FadeOut(going_out), run_time=0.27)
        self.play(FadeIn(at_reversal), FadeIn(zero), run_time=0.28)
        self.at("reverses direction", lead=0.62)
        self.play(marker.animate.move_to([5.18, rail_y, 0]), FadeOut(at_reversal), FadeOut(zero), run_time=0.24)
        self.play(FadeIn(above), FadeIn(outward), GrowArrow(up), FadeIn(going_in), run_time=0.35)
        self.play(going_in.animate.shift(DOWN * 2.34), run_time=0.85, rate_func=linear)

        # Return to the previewed cell and show where its chloride comes from.
        self.at("now reflects", lead=0.68)
        self.play(FadeOut(VGroup(g_mem, receptor, outside, inside, receptor_title, gaba, ligand, chloride,
                                 rail, tick, marker, scale, above, outward, up, going_in, voltage_schematic)),
                  run_time=0.26)
        self.play(FadeIn(whole_setup), run_time=0.28)
        incoming = Dot([left_x, cell_top + 0.54, 0], radius=0.12, color=ORANGE)
        replaced = recipe.copy().move_to(native)
        self.add(incoming)
        self.play(FadeOut(native, shift=DOWN * 0.15), incoming.animate.move_to(replaced), run_time=0.60)
        self.play(FadeOut(incoming), FadeIn(replaced), FadeIn(recipe_label), run_time=0.35)

        cell_b = cell_blob([right_x, cell_y], radius)
        p_b = pipette([right_x, cell_top - 0.05], h=2.18, tip_w=0.82, top_w=1.64, solution=ORANGE)
        channels = VGroup(*[Chan(right_x + dx, cell_top - 0.01, scale=0.25, closed=False)
                            for dx in (-0.23, 0.0, 0.23)])
        native_b = chip("Cl⁻", TEAL, 30).move_to([right_x, cell_y - 0.28, 0])
        recipe_b = chip("Cl⁻", ORANGE, 30).move_to([right_x, cell_top + 1.1, 0])
        perforated = caption("Gramicidin perforated patch", right_x, 3.17, size=30)
        keeps = caption("Cell keeps its chloride", right_x, -2.68, TEAL)
        self.at("Gramicidin", lead=0.35)
        self.play(FadeIn(VGroup(cell_b, p_b, channels, native_b, recipe_b, perforated)), run_time=0.54)
        self.at("leaves the cell's chloride", lead=0.42)
        self.play(Indicate(native_b, color=TEAL, scale_factor=1.12), FadeIn(keeps), run_time=0.62)
        self.finish()


# ---------------------------------------------------------------------------------------------
class S07Origin(SpokenScene):
    """origin rows: 1976 and 1981."""

    def row(self, year, text_lines, tagtext, icon, y):
        yr = M(year, 44, GOLD, weight=BOLD).move_to([-5.0, y, 0])
        icon.scale(1.5).move_to([-2.4, y, 0])
        txt = lines(*text_lines, size=34, color=TEXT, buff=0.12)
        tg = tag(tagtext, size=26)
        grp = VGroup(txt, tg).arrange(DOWN, aligned_edge=LEFT, buff=0.16)
        grp = fit(grp, max_w=8.0, max_h=2.2)
        grp.move_to([-0.9 + grp.width / 2, y, 0])
        return yr, icon, grp

    def construct(self):
        ic76 = poly([[-0.9, 0.0], [-0.5, 0.0], [-0.5, -0.5], [-0.05, -0.5], [-0.05, 0.0], [0.25, 0.0], [0.25, -0.5], [0.55, -0.5],
                     [0.55, 0.0], [0.9, 0.0]], YELLOW, 4)
        pm = pipette([0, -0.45], h=0.9, tip_w=0.5, top_w=0.9)
        mm = membrane(-0.9, 0.9, -0.6, holes=[], h=0.2)
        gr = VGroup(Line([-0.25, -0.5, 0], [-0.55, -0.5, 0], color=GREEN, stroke_width=5),
                    Line([0.25, -0.5, 0], [0.55, -0.5, 0], color=GREEN, stroke_width=5))
        ic81 = VGroup(pm, mm, gr)
        ic81.shift(UP * 0.15)
        r76 = self.row("1976", ["Single-channel currents from", "denervated frog muscle"], "Neher & Sakmann, 1976", ic76, 1.6)
        r81 = self.row("1981", ["Gigaseal methods described, with", "excised patches and whole-cell recording"],
                       "Hamill, Marty, Neher, Sakmann & Sigworth, 1981", ic81, -1.5)

        self.at("recorded")
        yr, ic, tx = r76
        self.play(FadeIn(yr), FadeIn(tx[0]), run_time=0.6)
        self.at("Their records showed")
        self.play(Create(ic, run_time=1.2, rate_func=linear), FadeIn(tx[1]), run_time=1.2)
        self.at("described the")
        yr, ic, tx = r81
        self.play(FadeIn(yr), FadeIn(ic), FadeIn(tx), run_time=0.8)
        self.finish()


# ---------------------------------------------------------------------------------------------
class S08Unlocked(SpokenScene):
    """three separate panels: cell-attached glucose, excised inside-out ATP, excised outside-out serotonin; then the rule."""

    def construct(self):
        CX = [-4.2, 0.0, 4.2]
        tipy = 1.2
        TY = -2.55
        AMP = 0.6

        def steps(x0, x1, ty, ivs, amp=AMP, color=YELLOW):
            pts = [[x0, ty]]
            for a, b in ivs:
                pts += [[a, ty], [a, ty - amp], [b, ty - amp], [b, ty]]
            pts.append([x1, ty])
            return poly(pts, color, 5)

        def panel(cx, header, tag_lines, closed=True):
            hd = fit(lab(header, 28, TEXT, weight=BOLD), max_w=3.95).move_to([cx, 3.35, 0])
            tg = lines(*tag_lines, size=22, color=GREY, buff=0.03, align=ORIGIN)
            tg.move_to([cx, 2.95 if len(tag_lines) == 1 else 2.82, 0])
            box = RoundedRectangle(corner_radius=0.1, width=3.9, height=1.95, stroke_color=TEAL, stroke_width=2,
                                   fill_color=TEAL, fill_opacity=0.12).move_to([cx, 0.225, 0])
            pip = pipette([cx, tipy], h=1.15, tip_w=1.3, top_w=2.0)
            ch = Chan(cx, tipy, 1.1, closed=closed)
            mem = membrane(cx - 0.8, cx + 0.8, tipy, holes=[cx], h=0.3, hole_w=0.9)
            return VGroup(hd, tg), box, pip, ch, mem

        def two(a, b, color, pos):
            return lines(a, b, size=22, color=color, buff=0.04, align=ORIGIN).move_to(pos)

        W2 = 1.9   # half-width of each trace
        # ---------------- column 1: cell-attached, glucose
        c1 = CX[0]
        hd1, box1, pip1, ch1, mem1 = panel(c1, "Cell-attached", ["Rorsman & Trube, 1985"], closed=False)
        in1 = lab("cell", 22, TEAL).move_to([c1 - 1.5, -0.55, 0])
        glu = chip("20 mM glucose", ORANGE, 24).move_to([c1, 0.15, 0])
        t1a = steps(c1 - W2, c1, TY, [(c1 - 1.6, c1 - 1.35), (c1 - 1.05, c1 - 0.7), (c1 - 0.5, c1 - 0.2)])
        t1b = steps(c1, c1 + W2, TY, [(c1 + 1.0, c1 + 1.12)])
        b1 = DashedLine([c1 - W2, TY, 0], [c1 + W2, TY, 0], color=GREY, stroke_width=2)
        l1a = lab("before glucose", 22, GREY).move_to([c1 - 0.95, -1.3, 0])
        l1b = two("with glucose:", "suppressed", YELLOW, [c1 + 0.95, -2.0, 0])
        ex1 = lab("example traces", 22, GREY).move_to([c1, -3.38, 0])
        # ---------------- column 2: excised inside-out, ATP
        c2 = CX[1]
        hd2, box2, pip2, ch2, mem2 = panel(c2, "Excised, inside-out", ["Rorsman & Trube, 1985"], closed=False)
        in2 = lab("bath", 22, TEAL).move_to([c2 - 1.5, -0.55, 0])
        face2 = lab("cytoplasmic face", 24, GREEN).move_to([c2, 0.72, 0])
        atp = chip("3 mM ATP", ORANGE, 24).move_to([c2, 0.15, 0])
        x1, x2, x3_ = c2 - 0.9, c2 + 0.1, c2 + W2
        t2a = steps(c2 - W2, x1, TY, [(c2 - 1.6, c2 - 1.3)])
        t2b = poly([[x1, TY], [x2, TY]], YELLOW, 5)
        t2c = steps(x2, x3_, TY, [(c2 + 0.4, c2 + 0.7), (c2 + 1.0, c2 + 1.3), (c2 + 1.55, c2 + 1.7)])
        b2 = DashedLine([c2 - W2, TY, 0], [c2 + W2, TY, 0], color=GREY, stroke_width=2)
        l2a = two("before", "ATP", GREY, [c2 - 1.4, -1.3, 0])
        l2b = two("with", "ATP", YELLOW, [c2 - 0.4, -2.0, 0])
        l2c = two("ATP washed out:", "openings return", GREEN, [c2 + 1.0, -1.3, 0])
        ex2 = lab("example traces", 22, GREY).move_to([c2, -3.38, 0])
        # ---------------- column 3: excised outside-out, serotonin
        c3 = CX[2]
        hd3, box3, pip3, ch3, mem3 = panel(c3, "Excised, outside-out", ["Derkach, Surprenant", "& North, 1989"], closed=True)
        in3 = lab("bath", 22, TEAL).move_to([c3 - 1.5, -0.55, 0])
        face3 = lab("extracellular face", 24, GREEN).move_to([c3, 0.72, 0])
        ser = chip("serotonin", ORANGE, 24).move_to([c3, 0.15, 0])
        t3 = steps(c3 - W2, c3 + W2, TY, [(c3 - 1.55, c3 - 1.25), (c3 - 0.8, c3 - 0.55), (c3 - 0.1, c3 + 0.45), (c3 + 0.95, c3 + 1.2)])
        b3 = DashedLine([c3 - W2, TY, 0], [c3 + W2, TY, 0], color=GREY, stroke_width=2)
        l3 = lab("5-HT3: unitary currents", 22, YELLOW).move_to([c3, -1.05, 0])
        ex3 = lab("example traces", 22, GREY).move_to([c3, -3.38, 0])
        x3 = lines("no cytoplasm in the patch:", "evidence that the receptor", "is itself a channel", size=22, color=TEXT, buff=0.04, align=ORIGIN)
        x3 = x3.move_to([c3, -1.85, 0])

        # ---- scene
        self.at("found that")
        self.play(FadeIn(hd1), FadeIn(box1), FadeIn(pip1), FadeIn(mem1), FadeIn(ch1), FadeIn(in1), FadeIn(b1), FadeIn(ex1),
                  FadeIn(t1a), FadeIn(l1a), run_time=0.7)
        self.at("millimolar glucose")
        self.play(FadeIn(glu, shift=UP * 0.1), run_time=0.4)
        self.at("suppressed potassium channel activity")
        self.play(Create(t1b, run_time=0.8, rate_func=linear), FadeIn(l1b), run_time=0.8)
        self.at("millimolar ATP")
        self.play(FadeIn(hd2), FadeIn(box2), FadeIn(pip2), FadeIn(mem2), FadeIn(ch2), FadeIn(in2), FadeIn(b2), FadeIn(ex2),
                  FadeIn(t2a), FadeIn(l2a), run_time=0.7)
        self.at("on the cytoplasmic face")
        self.play(FadeIn(face2), FadeIn(atp, shift=UP * 0.2), run_time=0.6)
        self.at("reversibly")
        self.play(ch2.close(), Create(t2b, run_time=0.7, rate_func=linear), FadeIn(l2b), run_time=0.7)
        self.at("The excised patch")
        self.play(ch2.open(), FadeOut(atp), Create(t2c, run_time=0.8, rate_func=linear), FadeIn(l2c), run_time=0.8)

        self.at("recorded")
        self.play(FadeIn(hd3), FadeIn(box3), FadeIn(pip3), FadeIn(mem3), FadeIn(ch3), FadeIn(in3), FadeIn(b3), FadeIn(ex3),
                  run_time=0.7)
        self.at("unitary currents")
        self.play(FadeIn(face3), FadeIn(ser, shift=UP * 0.2), run_time=0.6)
        self.at("enteric neurons")
        self.play(ch3.open(), Create(t3, run_time=1.2, rate_func=linear), FadeIn(l3), run_time=1.2)
        self.at("Serotonin opening single channels")
        self.play(FadeIn(x3), run_time=0.6)

        # --- the rule
        self.at("Keep this rule")
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=0.6)
        rule = lines("A current from cultured cells, or", "from cells engineered to make the", "channel, belongs to that preparation", "and protocol, not to a living animal.",
                     size=38, color=TEXT, buff=0.2, align=ORIGIN)
        rule_box = SurroundingRectangle(rule, color=GOLD, stroke_width=3, buff=0.45, corner_radius=0.2)
        head = lab("KEEP THIS RULE", 26, GOLD, weight=BOLD).next_to(rule_box, UP, buff=0.25)
        grp = VGroup(rule, rule_box, head).move_to([0, 0, 0])
        self.play(FadeIn(head), Create(rule_box), run_time=0.5)
        self.at("A current from cultured")
        self.play(FadeIn(rule, shift=UP * 0.15), run_time=1.0)
        self.finish()


# ---------------------------------------------------------------------------------------------
class S09End(EndCard):
    LINE = "Currents from cultured or engineered cells belong to that preparation and protocol."
