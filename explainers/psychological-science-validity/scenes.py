"""What Makes a Fair Test? — Psychology as Science: Design, Control and Validity.

COLOUR MAP (one colour per concept across the entire film):
- WHITE (TEXT = #E8EAF0): neutral text, shared controls, hallway route & coin
- BLUE  (#5C9DFF):        active condition (old-age words, sugar drink)
- GOLD  (#D4A843):        comparison / control condition (neutral words, sweetener placebo)
- TEAL  (#3FB8C0):        recorded evidence, timing, infrared beams, valid checks
- RED   (#FC6255):        confounds, self-selection, expectancy & demand bias

CARRIED WORLD:
- A 16:9 dark-slate (#29303C) hallway corridor on dark ground (#0f1117), with start and finish
  thresholds that split into two lanes for group comparisons and host the cards, walkers,
  timers, beams, gauges, and coded cups.

WHAT CHANGES IN EACH SPOKEN SCENE (computed / synced to narration):
- s00_hook:             Card flips to reveal "bingo"; BLUE student walks hallway via gait-phase ValueTracker while TEAL timer hand sweeps; GOLD neutral card + peer walker + computed ratio bars (8.28 vs 7.30) show "1996: Nearly 1 s slower" and "Priming".
- s02_twist:            Carried 1996 delay bar sits beside hallway; staff holds opaque sleeved card; TEAL infrared beams switch on across thresholds; student walks through beams; delay bar height collapses via ValueTracker to 0 beside "No delay"; split question "Which result do you trust?" centers over 1996 vs 2012.
- s03_frame:            WHITE five-check route line draws across hallway; stations 1-5 light up in order as named; stations 1-3 brighten in TEAL while 4-5 soften in GREY; strip tucks cleanly to top header band.
- s04_measure:          Top strip highlights station 1 then clears; Hypothesis card appears; scrambled tiles ("g n b i o") snap into "bingo" beside live sweeping TEAL timer under "Operational definitions"; second walker repeats walk below with identical timer sweep; card hinges open to "Aging ideas?" bridged by WHITE "Construct validity".
- s05_cause:            Two TEAL gauges ("Screen time", "Sleep") move inversely from one ValueTracker u (0.2->0.82 vs 0.8->0.18) linked by "Correlation"; RED "Third factor ?" badge + dashed arrows appear; gauges clear and two-lane hallway deals BLUE "Old-age words" and GOLD "Control group: Neutral words".
- s06_random:           Six schematic walkers (3 brisk >>, 3 slow >) clump by choice into BLUE/GOLD lanes ("Self-selection"); reset behind spinning WHITE coin; rng(7) flip sorts walkers into balanced lanes (2 brisk+1 slow vs 1 brisk+2 slow), tests one uneven draw (3 brisk vs 3 slow), and settles back to balanced lanes.
- s07_predict:          BLUE and GOLD cards sit side by side under shared WHITE instruction sheet; GOLD unclips to receive RED "Different instructions" tab; coin balances on edge under "Would another flip help?" (matches S08Think backdrop).
- s09_confounds:        Coin flips and swaps two walkers across lanes while RED "Different instructions" tab stays on GOLD card and becomes "Confound"; GOLD + RED arrows converge with "?" toward TEAL timer; RED tab slides away so shared WHITE sheet clasps both under TEAL "Internal validity".
- s10_bias:             Walker approaches researcher holding live sweeping TEAL stopwatch at finish line; RED hesitation ring pulses at stopwatch thumb ("Experimenter expectancy bias"); clears, then RED speech-cue arc travels from staff to walker who turns toward it ("Demand characteristics").
- s11_blinding_placebo: BLUE and GOLD cards transform into opaque WHITE "Double blind" sleeves, morph into coded cups A & B between child and observer; balanced expectation cues appear; viewer-only key reveals BLUE "Sugar drink" behind A and GOLD "Sweetener drink" ("Placebo") behind B, then closes back to opaque cups.
- s12_payoff:           Side-by-side computed bar charts (same 0-9 s scale): 1996 hand-stopwatch bars animate from 0 to 8.28 s (BLUE) and 7.30 s (GOLD) with live counters; 2012 infrared beams ignite and bars animate from 0 to 6.27 s (BLUE) and 6.39 s (GOLD) with "No reliable difference".
- s13_close:            Mini 1996 vs 2012 bars fade into "?" over 1996 stopwatch icon; five-check strip returns with checks 1-3 glowing TEAL + checkmarks and 4-5 in GREY; strip clears to coded cups A & B on festive table edge under "Sugar and wild energy?".
"""
from bp_parts import *

# Richer cobalt blue so BLUE and TEAL are unmistakably distinct on dark ground
BLUE = "#5C9DFF"
SLATE = "#29303C"
SLATE_LINE = "#465166"

IMG = next(
    p for p in [
        Path(__file__).resolve().parent / "img",
        Path("/Volumes/Work/film-bakeoff/queue-films/fair-test-redo-notes/people/img"),
    ]
    if p.exists()
)

# Normalized (x, y) offset of the stopwatch face from center in researcher_hold.png
_SW_NORM_X = -0.373
_SW_NORM_Y = 0.292


# ------------------------------------------------------------------ shared world & helpers
def make_hallway(lanes=1, width=11.8, height=4.1, center=(0, -0.3, 0), show_thresholds=True):
    """Build the carried dark-slate (#29303C) hallway corridor stage."""
    cx, cy, _ = center
    left, right = cx - width / 2, cx + width / 2
    bot, top = cy - height / 2, cy + height / 2
    floor = Rectangle(width=width, height=height, fill_color=SLATE, fill_opacity=0.62,
                      stroke_color=SLATE_LINE, stroke_width=2.5).move_to(center)
    band_frac = 0.14 if lanes == 2 else 0.25
    floor_band = Rectangle(width=width, height=height * band_frac, fill_color="#1F2530", fill_opacity=0.85,
                           stroke_width=0).move_to([cx, bot + height * (band_frac / 2), 0])
    horizon = Line([left, bot + height * band_frac, 0], [right, bot + height * band_frac, 0],
                   color=SLATE_LINE, stroke_width=2)
    g = VGroup(floor, floor_band, horizon)
    if lanes == 2:
        mid_y = cy + 0.05
        lane_div = DashedLine([left + 0.25, mid_y, 0], [right - 0.25, mid_y, 0],
                              color=SLATE_LINE, stroke_width=2, dash_length=0.22)
        g.add(lane_div)
    sx = left + 1.35
    fx = right - 1.35
    if show_thresholds:
        start_line = DashedLine([sx, bot + 0.12, 0], [sx, top - 0.12, 0],
                                color=GREY, stroke_width=2.5, dash_length=0.16)
        fin_line = DashedLine([fx, bot + 0.12, 0], [fx, top - 0.12, 0],
                              color=TEAL, stroke_width=2.5, dash_length=0.16)
        g.add(start_line, fin_line)
    g.start_x, g.finish_x = sx, fx
    g.floor = floor
    g.floor_y = bot + height * band_frac
    g.layout_ok = True  # corridor backdrop behind subjects
    return g


def load_person(filename, height=1.7, facing=None, ring_color=None):
    """Load a finished transparent PNG person illustration, optionally mirrored or with a feet ring."""
    img = ImageMobject(str(IMG / filename)).set_height(height)
    if facing == 1 and filename in ("researcher_hold.png", "observer_clip.png"):
        img.pixel_array = img.pixel_array[:, ::-1].copy()
    elif facing == -1 and filename in ("student_walk.png", "child_cup.png"):
        img.pixel_array = img.pixel_array[:, ::-1].copy()
    if ring_color is None:
        return img
    ring = Ellipse(
        width=max(0.85, img.width * 0.92),
        height=0.20,
        stroke_color=ring_color,
        stroke_width=4,
        fill_color=ring_color,
        fill_opacity=0.22,
    )
    ring.move_to([img.get_center()[0], img.get_bottom()[1] + 0.04, 0])
    g = Group(ring, img)
    g.ring = ring
    g.img = img
    return g


def place_feet_on(mob, x, y_floor):
    """Place a person illustration (or ringed group) with feet resting on y_floor."""
    mob.move_to([x, y_floor + mob.height / 2, 0])
    return mob


def make_participant_token(brisk=True, radius=0.32):
    """Round schematic participant token with brisk (>>) or slow (>) chevron badge."""
    col = TEAL if brisk else GREY
    circ = Circle(
        radius=radius,
        fill_color=col,
        fill_opacity=0.88,
        stroke_color=TEXT,
        stroke_width=2.5,
    )
    chevrons = 2 if brisk else 1
    offsets = [-0.075, 0.055] if chevrons == 2 else [-0.01]
    badge = VGroup()
    for ox in offsets:
        ch = VMobject(color=TEXT, stroke_width=4.5)
        ch.set_points_as_corners([
            [ox - 0.06, 0.11, 0],
            [ox + 0.06, 0.0, 0],
            [ox - 0.06, -0.11, 0],
        ])
        badge.add(ch)
    return VGroup(circ, badge)


def make_word_card(text, color=BLUE, width=2.4, height=1.05, size=28, text_color=TEXT, fill_opacity=0.20):
    """A crisp rounded condition card sized safely around its label."""
    lab = fit_text(text, max_w=width - 0.3, size=size, color=text_color, max_lines=2)
    w = max(width, lab.width + 0.45)
    h = max(height, lab.height + 0.36)
    box = RoundedRectangle(corner_radius=0.16, width=w, height=h,
                           stroke_color=color, stroke_width=3, fill_color=color, fill_opacity=fill_opacity)
    g = VGroup(box, lab.move_to(box))
    g.box, g.label = box, lab
    return g


def make_timer_dial(progress_tracker, center, radius=0.68, color=TEAL, label=None):
    """Stopwatch/timer dial with sweeping arc and hand driven by progress_tracker (0..1)."""
    c = np.array(center, dtype=float)
    rim = Circle(radius=radius, stroke_color=color, stroke_width=4, fill_color=BG, fill_opacity=0.88).move_to(c)
    crown = RoundedRectangle(corner_radius=0.04, width=radius * 0.36, height=radius * 0.22,
                             fill_color=color, fill_opacity=0.9, stroke_width=0).move_to(c + UP * (radius + radius * 0.14))
    ticks = VGroup()
    for i in range(12):
        ang = PI / 2 - i * TAU / 12
        r0 = radius * (0.76 if i % 3 == 0 else 0.84)
        ticks.add(Line(c + r0 * np.array([np.cos(ang), np.sin(ang), 0]),
                       c + radius * 0.92 * np.array([np.cos(ang), np.sin(ang), 0]),
                       color=SLATE_LINE, stroke_width=2.5 if i % 3 == 0 else 1.5))
    arc = always_redraw(lambda: Arc(
        radius=radius * 0.68, start_angle=PI / 2,
        angle=-max(0.001, float(progress_tracker.get_value())) * TAU,
        arc_center=c, stroke_color=color, stroke_width=6
    ))
    hand = always_redraw(lambda: Line(
        c, c + radius * 0.62 * np.array([
            np.cos(PI / 2 - float(progress_tracker.get_value()) * TAU),
            np.sin(PI / 2 - float(progress_tracker.get_value()) * TAU),
            0.0,
        ]),
        color=TEXT, stroke_width=4
    ))
    pin = Dot(c, radius=0.06, color=color)
    g = VGroup(crown, rim, ticks, arc, hand, pin)
    if label:
        lab = T(label, 24, color).next_to(rim, DOWN, buff=0.16)
        g.add(lab)
    return g


def make_five_checks(y=0.1, active_count=0, dim_after=None, checkmarks=False, compact=False):
    """Five-station horizontal route line with segments between circles (never crossing digits)."""
    names = [
        "1. Measure\nthe idea",
        "2. Isolate\nthe cause",
        "3. Block\nthe bias",
        "4. Who was\nstudied",
        "5. Does it\nrepeat",
    ]
    xs = np.linspace(-4.8, 4.8, 5)
    r = 0.21 if compact else 0.27
    segments = VGroup(*[
        Line([xs[i] + r + 0.02, y, 0], [xs[i + 1] - r - 0.02, y, 0], color=TEXT, stroke_width=3)
        for i in range(4)
    ])
    nodes, labels = VGroup(), VGroup()
    for i, (x, name) in enumerate(zip(xs, names)):
        idx = i + 1
        is_dim = dim_after is not None and idx > dim_after
        is_lit = idx <= active_count and not is_dim
        col = TEAL if is_lit else (GREY if is_dim else TEXT)
        circ = Circle(radius=r, stroke_color=col, stroke_width=3,
                      fill_color=col if is_lit else BG, fill_opacity=0.28 if is_lit else 0.95).move_to([x, y, 0])
        if checkmarks and idx <= (dim_after or 3):
            inner = VMobject(color=TEAL, stroke_width=4.5)
            inner.set_points_as_corners([
                [x - 0.10, y - 0.01, 0],
                [x - 0.02, y - 0.09, 0],
                [x + 0.12, y + 0.09, 0],
            ])
        else:
            inner = M(str(idx), 24 if not compact else 22, col).move_to(circ)
        nodes.add(VGroup(circ, inner))

        side = DOWN if compact else (UP if i % 2 == 0 else DOWN)
        lab = T(name, 22 if compact else 26, col, line_spacing=0.82)
        lab.next_to(circ, side, buff=0.14 if compact else 0.20)
        labels.add(lab)

    g = VGroup(segments, nodes, labels)
    g.line, g.nodes, g.labels = segments, nodes, labels
    return g


def make_coded_cup(code, center, height=1.75, reveal_color=None, reveal_text=None, placebo_tag=False):
    """Opaque coded cup marked only 'A' or 'B', with optional viewer-only key card behind."""
    cx, cy, _ = center
    cup = Polygon(
        [cx - 0.56, cy + 0.65, 0],
        [cx + 0.56, cy + 0.65, 0],
        [cx + 0.42, cy - 0.72, 0],
        [cx - 0.42, cy - 0.72, 0],
        fill_color=TEXT, fill_opacity=0.92, stroke_color=GREY, stroke_width=3,
    )
    lid = RoundedRectangle(corner_radius=0.06, width=1.24, height=0.20,
                           fill_color="#CFD4DF", fill_opacity=1.0, stroke_color=GREY, stroke_width=2.5).move_to([cx, cy + 0.72, 0])
    straw = Line([cx + 0.12, cy + 0.82, 0], [cx + 0.28, cy + 1.15, 0], color=TEAL, stroke_width=5)
    letter = M(code, 38, BG).move_to([cx, cy - 0.05, 0])
    front = VGroup(straw, cup, lid, letter)
    front.scale(height / 1.9, about_point=[cx, cy, 0])

    g = VGroup(front)
    g.front = front
    g.bottom_y = cup.get_bottom()[1]
    if reveal_text:
        tag = boxed_label(reveal_text, reveal_color or BLUE, size=26, pad=0.18)
        tag.move_to([cx, cy + height * 0.88, 0])
        g.key = VGroup(tag)
        if placebo_tag:
            pt = boxed_label("Placebo", GOLD, size=24, pad=0.14).next_to(tag, UP, buff=0.14)
            g.key.add(pt)
    return g


def make_coin(center, radius=0.45, label=None):
    """A crisp WHITE coin with geometric emblem (no small Text inside) so 3D flips never fail size checks."""
    c = np.array(center, dtype=float)
    outer = Circle(radius=radius, stroke_color=TEXT, stroke_width=4, fill_color=TEXT, fill_opacity=0.16).move_to(c)
    inner = Circle(radius=radius * 0.72, stroke_color=TEXT, stroke_width=2).move_to(c)
    # Geometric diamond emblem inside coin
    r_d = radius * 0.34
    diamond = Polygon(c + UP * r_d, c + RIGHT * r_d, c + DOWN * r_d, c + LEFT * r_d,
                      stroke_color=TEXT, stroke_width=3, fill_color=TEXT, fill_opacity=0.35)
    coin = VGroup(outer, inner, diamond)
    g = VGroup(coin)
    g.coin = coin
    if label:
        lab = T(label, 28, TEXT).next_to(coin, RIGHT, buff=0.22)
        g.add(lab)
        g.label = lab
    return g


def make_gauge(label, tracker, center, color=TEAL, radius=1.22):
    """Side-by-side gauge whose needle tracks `tracker` (0..1) smoothly."""
    c = np.array(center, dtype=float)
    track = Arc(radius=radius, start_angle=PI, angle=-PI, arc_center=c, stroke_color=SLATE_LINE, stroke_width=12)
    v = lambda: float(np.clip(tracker.get_value(), 0.02, 0.98))
    arc = always_redraw(lambda: Arc(radius=radius, start_angle=PI, angle=-PI * v(),
                                    arc_center=c, stroke_color=color, stroke_width=12))
    needle = always_redraw(lambda: Line(
        c,
        c + 0.84 * radius * np.array([np.cos(PI - PI * v()), np.sin(PI - PI * v()), 0.0]),
        color=TEXT, stroke_width=5,
    ))
    hub = Dot(c, radius=0.08, color=TEXT)
    lab = T(label, 28, color).move_to(c + DOWN * 0.52)
    return VGroup(track, arc, needle, hub, lab)


def make_elbow(p0, p1, x_mid, color=TEXT, stroke_width=3):
    """Clean orthogonal elbow line routing around boxes."""
    m = VMobject(color=color, stroke_width=stroke_width)
    m.set_points_as_corners([p0, [x_mid, p0[1], 0], [x_mid, p1[1], 0], p1])
    return m


# ------------------------------------------------------------------ scenes
class S00Hook(SpokenScene):
    def construct(self):
        hall = make_hallway(lanes=1, width=11.8, height=3.6, center=(0, -0.65, 0))
        x_start = hall.start_x + 0.35
        x_fin = hall.finish_x - 0.95
        timer_t = ValueTracker(0.0)

        student = place_feet_on(load_person("student_walk.png", height=1.75), x_start, hall.floor_y)
        # Card back uses a geometric card-back pattern (no Text squished during flip)
        card_back_box = RoundedRectangle(corner_radius=0.16, width=2.35, height=1.15,
                                         stroke_color=BLUE, stroke_width=3, fill_color=BLUE, fill_opacity=0.25).move_to([-4.45, 2.6, 0])
        card_back_inner = RoundedRectangle(corner_radius=0.10, width=1.95, height=0.78,
                                           stroke_color=BLUE, stroke_width=2).move_to(card_back_box)
        card_back = VGroup(card_back_box, card_back_inner)
        card_front = make_word_card("bingo", color=BLUE, width=2.35, height=1.15, size=30, text_color=TEXT)
        card_front.move_to([-4.45, 2.6, 0])

        timer = make_timer_dial(timer_t, center=[hall.finish_x + 0.55, 0.25, 0], radius=0.68, color=TEAL)

        self.play(FadeIn(hall), FadeIn(card_back), FadeIn(student), FadeIn(timer), run_time=0.5)
        self.play(card_back.animate.stretch(0.05, 0), run_time=0.22)
        self.remove(card_back)
        card_front.stretch(0.05, 0)
        self.add(card_front)
        self.play(card_front.animate.stretch(20.0, 0), run_time=0.25)

        self.play(
            student.animate(rate_func=linear).set_x(x_start + 2.8),
            timer_t.animate(rate_func=linear).set_value(0.38),
            run_time=1.8,
        )

        self.at("In 1996")
        badge_1996 = boxed_label("1996", TEAL, size=28, pad=0.16).move_to([5.15, 2.65, 0])
        self.play(FadeIn(badge_1996, shift=DOWN * 0.1), run_time=0.45)

        self.at("unscrambled")
        scrambled = M("g n b i o", 24, BLUE).move_to(card_front)
        self.play(FadeOut(card_front.label, run_time=0.2), FadeIn(scrambled, run_time=0.2))
        self.play(FadeOut(scrambled, run_time=0.25), FadeIn(card_front.label, run_time=0.25))

        self.at("walking a hallway")
        self.play(
            student.animate(rate_func=linear).set_x(x_fin - 0.55),
            timer_t.animate(rate_func=linear).set_value(0.85),
            run_time=2.0,
        )

        gold_card = make_word_card("Neutral words", color=GOLD, width=2.2, height=1.0, size=26, text_color=TEXT)
        gold_card.move_to([-1.45, 2.6, 0])
        # Peer walker walks smoothly across foreground path with gold feet ring, finishing ahead of student
        peer = place_feet_on(load_person("student_walk.png", height=1.60, ring_color=GOLD), x_start, hall.floor_y - 0.35)
        bar_bg = RoundedRectangle(corner_radius=0.12, width=3.2, height=1.1,
                                  stroke_color=TEAL, stroke_width=2, fill_color=BG, fill_opacity=0.88).move_to([2.05, 2.65, 0])
        b_prog = ValueTracker(0.01)
        g_prog = ValueTracker(0.01)
        blue_bar = always_redraw(lambda: Rectangle(
            width=max(0.05, 2.55 * (8.28 / 8.5) * b_prog.get_value()), height=0.24,
            fill_color=BLUE, fill_opacity=0.9, stroke_width=0
        ).move_to([bar_bg.get_left()[0] + 0.25 + max(0.05, 2.55 * (8.28 / 8.5) * b_prog.get_value()) / 2,
                   bar_bg.get_center()[1] + 0.20, 0]))
        gold_bar = always_redraw(lambda: Rectangle(
            width=max(0.05, 2.55 * (7.30 / 8.5) * g_prog.get_value()), height=0.24,
            fill_color=GOLD, fill_opacity=0.9, stroke_width=0
        ).move_to([bar_bg.get_left()[0] + 0.25 + max(0.05, 2.55 * (7.30 / 8.5) * g_prog.get_value()) / 2,
                   bar_bg.get_center()[1] - 0.20, 0]))
        delay_lbl = T("1996: Nearly 1 s slower", 26, TEAL).next_to(bar_bg, DOWN, buff=0.14)
        self.play(FadeIn(gold_card, shift=RIGHT * 0.15), FadeIn(bar_bg), FadeIn(peer), run_time=0.4)

        self.at("nearly a second")
        self.add(blue_bar, gold_bar)
        x_peer_mid = x_start + 0.38 * (x_fin + 0.22 - x_start)
        self.play(
            peer.animate(rate_func=linear).set_x(x_peer_mid),
            b_prog.animate.set_value(1.0),
            g_prog.animate.set_value(1.0),
            FadeIn(delay_lbl),
            run_time=0.85,
        )
        self.play(
            peer.animate(rate_func=linear).set_x(x_fin + 0.22),
            run_time=1.55,
        )

        self.at("is priming")
        priming_tag = boxed_label("Priming", BLUE, size=32, pad=0.2).move_to([0.0, -3.0, 0])
        self.play(FadeIn(priming_tag, shift=UP * 0.15), card_front.box.animate.set_stroke(BLUE, width=5), run_time=0.6)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Psychology as Science: Design, Control and Validity"
    TITLE = "What Makes a Fair Test?"


class S02Twist(SpokenScene):
    def construct(self):
        hall = make_hallway(lanes=1, width=11.8, height=4.0, center=(0, -0.45, 0), show_thresholds=False)
        beam_sx = -3.65
        beam_fx = hall.finish_x
        badge_2012 = boxed_label("2012 repeat", TEAL, size=28, pad=0.16).move_to([-4.6, 2.75, 0])

        gap_val = ValueTracker(1.0)
        bar_anchor = np.array([3.6, 2.65, 0])
        delay_box = RoundedRectangle(corner_radius=0.12, width=4.4, height=1.05,
                                     stroke_color=TEAL, stroke_width=2, fill_color=BG, fill_opacity=0.88).move_to(bar_anchor)
        gold_ref = Rectangle(width=2.1, height=0.22, fill_color=GOLD, fill_opacity=0.85, stroke_width=0)
        gold_ref.move_to([delay_box.get_left()[0] + 0.25 + gold_ref.width / 2, bar_anchor[1] - 0.18, 0])
        blue_dyn = always_redraw(lambda: Rectangle(
            width=2.1 + 0.85 * gap_val.get_value(), height=0.22,
            fill_color=BLUE, fill_opacity=0.9, stroke_width=0
        ).move_to([delay_box.get_left()[0] + 0.25 + (2.1 + 0.85 * gap_val.get_value()) / 2, bar_anchor[1] + 0.18, 0]))
        delay_txt = T("1996 delay", 26, BLUE).next_to(delay_box, LEFT, buff=0.25)

        self.play(FadeIn(hall), FadeIn(badge_2012), FadeIn(delay_box), FadeIn(gold_ref), FadeIn(blue_dyn), FadeIn(delay_txt), run_time=0.65)

        self.at("another lab")
        self.play(badge_2012.box.animate.set_stroke(TEAL, width=4), run_time=0.5)

        self.at("Staff unaware")
        staff = place_feet_on(load_person("observer_clip.png", height=1.75, facing=1), -5.25, hall.floor_y)  # 2012: no stopwatch (infrared timing)
        sleeve = RoundedRectangle(corner_radius=0.1, width=0.84, height=0.62,
                                  fill_color=TEXT, fill_opacity=0.94, stroke_color=GREY, stroke_width=2)
        sleeve.move_to(staff.get_right() + RIGHT * 0.52 + UP * 0.15)
        sleeve_q = M("?", 28, BG).move_to(sleeve)
        sleeve_grp = VGroup(sleeve, sleeve_q)
        self.play(FadeIn(staff, shift=RIGHT * 0.2), FadeIn(sleeve_grp), run_time=0.6)

        self.at("automatic infrared beams")
        beam_s = Line([beam_sx, hall.floor_y - 0.45, 0], [beam_sx, hall.floor.get_top()[1] - 0.15, 0], color=TEAL, stroke_width=4)
        beam_f = Line([beam_fx, hall.floor_y - 0.45, 0], [beam_fx, hall.floor.get_top()[1] - 0.15, 0], color=TEAL, stroke_width=4)
        em_s = Dot([beam_sx, hall.floor.get_top()[1] - 0.15, 0], radius=0.09, color=TEAL)
        em_f = Dot([beam_fx, hall.floor.get_top()[1] - 0.15, 0], radius=0.09, color=TEAL)
        beams_lbl = T("Infrared beams", 26, TEAL).next_to(hall.floor, UP, buff=0.14).align_to(beam_f, RIGHT)
        self.play(Create(beam_s), Create(beam_f), FadeIn(em_s), FadeIn(em_f), FadeIn(beams_lbl), run_time=0.65)

        self.at("to time walks")
        walker = place_feet_on(load_person("student_walk.png", height=1.75), beam_sx + 0.2, hall.floor_y)
        self.play(FadeIn(walker), run_time=0.25)
        self.play(
            walker.animate(rate_func=linear).set_x(beam_fx + 0.72),
            run_time=1.85,
        )

        self.at("The delay vanished")
        no_delay = T("No delay", 28, TEAL).move_to(delay_txt)
        self.play(
            gap_val.animate.set_value(0.0),
            swap(delay_txt, no_delay, run_time=0.55),
            run_time=0.9,
        )

        self.at("Which result do you trust")
        corridor_items = Group(hall, badge_2012, staff, sleeve_grp, beam_s, beam_f, em_s, em_f, beams_lbl, walker,
                               delay_box, gold_ref, blue_dyn, no_delay)
        q = T("Which result do you trust?", 38, TEXT).move_to([0, 1.35, 0])
        m1996 = boxed_label("1996: Nearly 1 s slower", BLUE, size=30, pad=0.26).move_to([-3.2, -0.4, 0])
        m2012 = boxed_label("2012: No delay", TEAL, size=30, pad=0.26).move_to([3.2, -0.4, 0])
        vs = M("vs", 30, TEXT).move_to([0, -0.4, 0])
        self.play(FadeOut(corridor_items, run_time=0.45))
        self.play(FadeIn(q, shift=UP * 0.12), FadeIn(m1996, shift=RIGHT * 0.15), FadeIn(vs), FadeIn(m2012, shift=LEFT * 0.15), run_time=0.75)
        self.finish()


class S03Frame(SpokenScene):
    def construct(self):
        hall = make_hallway(lanes=1, width=11.8, height=4.0, center=(0, -0.65, 0), show_thresholds=False)
        strip = make_five_checks(y=-0.15, active_count=0)
        strip.nodes.set_opacity(0)
        strip.labels.set_opacity(0)

        self.play(FadeIn(hall), Create(strip.line), run_time=0.8)

        self.at("measures the intended")
        idea_box = boxed_label("Intended idea", TEAL, size=28, pad=0.18).move_to([-3.2, 2.2, 0])
        self.play(FadeIn(idea_box, shift=DOWN * 0.1), run_time=0.55)

        self.at("keeps other causes")
        other_box = boxed_label("Other causes out", TEXT, size=28, pad=0.18).move_to([3.0, 2.2, 0])
        self.play(FadeIn(other_box, shift=DOWN * 0.1), run_time=0.6)

        self.at("Five checks apply")
        self.play(FadeOut(idea_box), FadeOut(other_box), run_time=0.35)
        strip.nodes.set_opacity(1)
        self.play(FadeIn(strip.nodes), run_time=0.5)

        cues = ["measure the idea", "isolate the cause", "block the bias", "who is studied", "does it repeat"]
        focus_ring = Circle(radius=0.35, stroke_color=GOLD, stroke_width=4).move_to(strip.nodes[0])
        for i, c in enumerate(cues):
            self.at(c)
            strip.labels[i].set_opacity(1)
            anims = [
                strip.nodes[i][0].animate.set_fill(TEAL, opacity=0.38).set_stroke(TEAL, width=4),
                strip.nodes[i][1].animate.set_color(TEAL),
                FadeIn(strip.labels[i].set_color(TEAL), shift=UP * 0.14 if i % 2 == 0 else DOWN * 0.14),
            ]
            if i == 0:
                anims.append(Create(focus_ring))
            else:
                anims.append(strip.line[i - 1].animate.set_color(TEAL).set_stroke(width=5))
                anims.append(focus_ring.animate.move_to(strip.nodes[i]))
            self.play(*anims, run_time=0.75)

        self.at("The first three")
        top_strip = make_five_checks(y=3.05, active_count=3, dim_after=3, compact=True)
        self.play(FadeOut(focus_ring, run_time=0.25), Transform(strip, top_strip), run_time=0.85)
        self.finish()


class S04Measure(SpokenScene):
    def construct(self):
        top_strip = make_five_checks(y=3.05, active_count=3, dim_after=3, compact=True)
        hall = make_hallway(lanes=1, width=11.8, height=4.1, center=(0, -0.65, 0), show_thresholds=True)
        self.add(top_strip, hall)

        ring = Circle(radius=0.26, stroke_color=GOLD, stroke_width=4).move_to(top_strip.nodes[0])
        self.play(Create(ring), run_time=0.40)
        self.play(FadeOut(top_strip), FadeOut(ring), run_time=0.40)

        blue_card = make_word_card("Old-age words", color=BLUE, width=3.25, height=1.1, size=28, text_color=TEXT)
        blue_card.move_to([-2.35, 0.55, 0])
        t_val = ValueTracker(0.0)
        timer = make_timer_dial(t_val, center=[2.9, 0.72, 0], radius=0.64, color=TEAL)
        timer_lbl = T("Timer", 24, TEAL).next_to(timer[1], LEFT, buff=0.18)
        timer.add(timer_lbl)
        self.play(FadeIn(blue_card, shift=UP * 0.1), FadeIn(timer, shift=UP * 0.1), run_time=0.45)

        self.at("is a hypothesis")
        hyp_head = T("Hypothesis", 28, TEXT).move_to([-3.0, 3.05, 0])
        hyp_card = boxed_label("Old-age words slow walking", TEXT, size=26, pad=0.18).next_to(hyp_head, DOWN, buff=0.12)
        self.play(FadeIn(hyp_head), FadeIn(hyp_card, shift=DOWN * 0.1), run_time=0.65)

        self.at("Exact repeatable steps")
        rack = RoundedRectangle(corner_radius=0.14, width=3.55, height=1.1,
                                stroke_color=BLUE, stroke_width=3, fill_color=BLUE, fill_opacity=0.16).move_to([-2.35, 0.55, 0])
        scr_chars = ["g", "n", "b", "i", "o"]
        tiles = VGroup(*[boxed_label(ch, BLUE, size=26, box=(0.54, 0.56), pad=0.06) for ch in scr_chars])
        tiles.arrange(RIGHT, buff=0.10).move_to(rack)
        self.play(FadeOut(blue_card.label), run_time=0.12)
        self.remove(blue_card)
        flip_box = blue_card.box
        self.add(flip_box)
        self.play(flip_box.animate.stretch(0.05, 0), run_time=0.20)
        self.remove(flip_box)
        rack_only = rack.copy().stretch(0.05, 0)
        self.add(rack_only)
        self.play(rack_only.animate.stretch(20.0, 0), run_time=0.22)
        self.remove(rack_only)
        self.add(rack)
        self.play(FadeIn(tiles), run_time=0.20)

        self.at("the word task")
        order = [2, 3, 1, 0, 4]
        target_xs = [tiles[k].get_center()[0] for k in range(5)]
        self.play(
            *[tiles[idx].animate.move_to([target_xs[pos], rack.get_center()[1], 0]) for pos, idx in enumerate(order)],
            t_val.animate(rate_func=linear).set_value(0.25),
            run_time=0.7,
        )

        self.at("operational definitions")
        op_def = boxed_label("Operational definitions", TEAL, size=28, pad=0.18).move_to([2.9, 2.7, 0])
        arr_l = Arrow(op_def.get_left() + LEFT * 0.08, rack.get_top() + UP * 0.12 + RIGHT * 0.6, color=TEAL, stroke_width=3, buff=0.08)
        arr_r = Arrow(op_def.get_bottom() + DOWN * 0.08, timer[0].get_top() + UP * 0.10, color=TEAL, stroke_width=3, buff=0.08)
        self.play(FadeIn(op_def), Create(arr_l), Create(arr_r), run_time=0.7)

        self.at("Yet repeatable")
        t_val.set_value(0.0)
        walker2 = place_feet_on(
            load_person("student_walk.png", height=1.50, ring_color=GOLD),
            hall.start_x + 0.1,
            hall.floor_y,
        )
        self.play(FadeIn(walker2), run_time=0.15)
        self.play(
            walker2.animate(rate_func=linear).set_x(hall.finish_x - 0.5),
            t_val.animate(rate_func=linear).set_value(0.85),
            run_time=1.05,
        )

        self.at("the same as valid")
        hinged = boxed_label("Aging ideas?", BLUE, size=30, pad=0.22).move_to([2.2, 0.85, 0])
        self.play(
            FadeOut(walker2), FadeOut(hyp_head), FadeOut(hyp_card),
            FadeOut(op_def), FadeOut(arr_l), FadeOut(arr_r), FadeOut(timer),
            rack.animate.move_to([-2.2, 0.35, 0]),
            tiles.animate.move_to([-2.2, 0.35, 0]),
            run_time=0.45,
        )
        bracket = VMobject(color=TEXT, stroke_width=3.5)
        bracket.set_points_as_corners([
            [-2.2, 1.05, 0],
            [-2.2, 1.78, 0],
            [2.2, 1.78, 0],
            [2.2, 1.42, 0],
        ])
        cv_tick = Line([0.0, 1.78, 0], [0.0, 2.05, 0], color=TEXT, stroke_width=3.5)
        cv_lbl = boxed_label("Construct validity", TEXT, size=30, pad=0.20).move_to([0.0, 2.52, 0])
        self.play(FadeIn(hinged, shift=RIGHT * 0.2), Create(bracket), Create(cv_tick), FadeIn(cv_lbl), run_time=0.75)

        self.at("Construct validity")
        self.play(cv_lbl.box.animate.set_stroke(TEXT, width=4.5), run_time=0.5)

        self.at("aging ideas")
        self.play(hinged.box.animate.set_stroke(BLUE, width=5), rate_func=there_and_back, run_time=0.8)

        self.at("boredom")
        bored_lbl = boxed_label("Or boredom?", RED, size=28, pad=0.20).move_to([2.2, -0.45, 0])
        rival_branch = DashedVMobject(
            VMobject(color=RED, stroke_width=3).set_points_as_corners([
                [2.2, 1.78, 0],
                [3.75, 1.78, 0],
                [3.75, -0.45, 0],
                [bored_lbl.get_right()[0] + 0.08, -0.45, 0],
            ]),
            num_dashes=16,
        )
        self.play(Create(rival_branch), FadeIn(bored_lbl, shift=DOWN * 0.1), run_time=0.45)
        self.finish()


class S05Cause(SpokenScene):
    def construct(self):
        hall = make_hallway(lanes=1, width=11.8, height=4.2, center=(0, -0.35, 0), show_thresholds=True)
        st2 = boxed_label("2. Isolate the cause", TEAL, size=26, pad=0.14).move_to([-4.2, 2.95, 0])
        self.add(hall, st2)

        u = ValueTracker(0.20)
        g_ice = make_gauge("Ice-cream sales", u, center=[-2.75, -0.25, 0], color=TEAL, radius=1.15)
        g_sun = make_gauge("Sunburns", u, center=[2.75, -0.25, 0], color=TEAL, radius=1.15)

        corr_arrow = DoubleArrow([-1.25, -0.05, 0], [1.25, -0.05, 0], color=TEXT, stroke_width=4, buff=0.0)
        corr_lbl = T("Correlation", 30, TEXT).next_to(corr_arrow, DOWN, buff=0.22)

        self.play(FadeIn(g_ice), FadeIn(g_sun), run_time=0.55)
        self.play(u.animate(rate_func=linear).set_value(0.84), run_time=2.2)
        self.play(u.animate(rate_func=linear).set_value(0.28), run_time=1.4)

        self.at("is a correlation")
        self.play(GrowFromCenter(corr_arrow), FadeIn(corr_lbl), run_time=0.6)

        self.at("direction open")
        self.play(
            u.animate(rate_func=there_and_back).set_value(0.84),
            corr_arrow.animate.set_stroke(width=5.5),
            run_time=1.35,
        )

        self.at("a third factor")
        third = boxed_label("?", RED, size=36, pad=0.22).move_to([0.0, 2.35, 0])
        d_l = DashedLine(third.get_bottom() + LEFT * 0.25 + DOWN * 0.08, [-2.7, 1.15, 0], color=RED, stroke_width=3.5, dash_length=0.14)
        d_r = DashedLine(third.get_bottom() + RIGHT * 0.25 + DOWN * 0.08, [2.7, 1.15, 0], color=RED, stroke_width=3.5, dash_length=0.14)
        tip_l = Triangle(fill_color=RED, fill_opacity=1.0, stroke_width=0).scale(0.11).rotate(-155 * DEGREES).move_to([-2.7, 1.15, 0])
        tip_r = Triangle(fill_color=RED, fill_opacity=1.0, stroke_width=0).scale(0.11).rotate(155 * DEGREES).move_to([2.7, 1.15, 0])
        self.play(FadeIn(third, shift=DOWN * 0.1), Create(d_l), Create(d_r), FadeIn(tip_l), FadeIn(tip_r), run_time=0.65)

        self.at("An experiment")
        self.play(
            FadeOut(g_ice), FadeOut(g_sun), FadeOut(corr_arrow), FadeOut(corr_lbl),
            FadeOut(third), FadeOut(d_l), FadeOut(d_r), FadeOut(tip_l), FadeOut(tip_r),
            run_time=0.45,
        )

        hall2 = make_hallway(lanes=2, width=11.8, height=4.2, center=(0, -0.35, 0), show_thresholds=False)
        self.remove(hall)
        self.add(hall2)
        exp_head = boxed_label("Experiment", TEXT, size=30, pad=0.18).move_to([0.0, 2.75, 0])
        rack = RoundedRectangle(corner_radius=0.12, width=1.1, height=2.1,
                                stroke_color=TEXT, stroke_width=3, fill_color=SLATE, fill_opacity=0.9).move_to([-4.6, -0.2, 0])
        blue_card = make_word_card("Old-age words", color=BLUE, width=3.1, height=1.0, size=28, text_color=TEXT).move_to(rack)
        gold_card = make_word_card("Control group: Neutral words", color=GOLD, width=3.8, height=1.0, size=26, text_color=TEXT).move_to(rack)
        self.play(FadeIn(exp_head), FadeIn(rack), run_time=0.35)
        self.play(Rotate(rack, -0.14), run_time=0.2)
        self.play(Rotate(rack, 0.14), blue_card.animate.move_to([0.6, 0.85, 0]), run_time=0.6)

        self.at("control group neutral words")
        self.play(Rotate(rack, -0.14), run_time=0.18)
        self.play(Rotate(rack, 0.14), gold_card.animate.move_to([0.6, -0.95, 0]), run_time=0.65)
        self.finish()


class S06Random(SpokenScene):
    def construct(self):
        hall = make_hallway(lanes=2, width=11.8, height=4.3, center=(0, -0.3, 0), show_thresholds=False)
        blue_lane_lbl = boxed_label("Old-age words", BLUE, size=26, pad=0.14).move_to([3.95, 0.85, 0])
        gold_lane_lbl = boxed_label("Neutral words", GOLD, size=26, pad=0.14).move_to([3.95, -1.05, 0])
        self.add(hall, blue_lane_lbl, gold_lane_lbl)

        walkers = VGroup()
        traits = ["brisk", "brisk", "brisk", "slow", "slow", "slow"]
        start_xs = [-4.9, -4.15, -3.4, -4.9, -4.15, -3.4]
        start_ys = [0.75, 0.75, 0.75, -1.05, -1.05, -1.05]
        for i, tr in enumerate(traits):
            is_b = tr == "brisk"
            w = make_participant_token(brisk=is_b, radius=0.32)
            w.move_to([start_xs[i], start_ys[i], 0])
            walkers.add(w)
        self.play(FadeIn(walkers), run_time=0.55)

        self.at("pick groups")
        brisk_spots = [[-1.1, 0.85, 0], [-0.05, 0.85, 0], [1.0, 0.85, 0]]
        slow_spots = [[-1.1, -1.05, 0], [-0.05, -1.05, 0], [1.0, -1.05, 0]]
        self.play(
            *[walkers[i].animate.move_to(brisk_spots[i]) for i in range(3)],
            *[walkers[3 + i].animate.move_to(slow_spots[i]) for i in range(3)],
            run_time=1.0,
        )

        self.at("self selection")
        ss_tag = boxed_label("Self-selection", RED, size=28, pad=0.18).move_to([0.0, 2.75, 0])
        self.play(FadeIn(ss_tag, shift=DOWN * 0.1), run_time=0.45)

        self.at("Random assignment")
        coin = make_coin(center=[-2.4, 2.75, 0], radius=0.42, label="Random assignment")
        self.play(
            FadeOut(ss_tag),
            *[walkers[i].animate.move_to([start_xs[i], start_ys[i], 0]) for i in range(6)],
            FadeIn(coin),
            run_time=0.85,
        )

        self.at("a coin flip")
        self.play(coin.coin.animate.stretch(0.08, 1), run_time=0.22)
        self.play(coin.coin.animate.stretch(1.0 / 0.08, 1), run_time=0.28)

        self.at("balance traits")
        rng = np.random.default_rng(7)
        perm = rng.permutation(6)
        b_slots = [[-1.1, 0.85, 0], [-0.05, 0.85, 0], [1.0, 0.85, 0]]
        g_slots = [[-1.1, -1.05, 0], [-0.05, -1.05, 0], [1.0, -1.05, 0]]
        self.play(
            *[walkers[idx].animate.move_to(b_slots[k]) for k, idx in enumerate(perm[:3])],
            *[walkers[idx].animate.move_to(g_slots[k]) for k, idx in enumerate(perm[3:])],
            run_time=1.35,
        )

        self.at("one draw can land uneven")
        uneven_lbl = boxed_label("Uneven draw possible", GOLD, size=26, pad=0.14).move_to([0.0, -3.0, 0])
        self.play(coin.coin.animate.stretch(0.08, 1), FadeIn(uneven_lbl), run_time=0.3)
        self.play(
            coin.coin.animate.stretch(1.0 / 0.08, 1),
            *[walkers[i].animate.move_to(b_slots[i]) for i in range(3)],
            *[walkers[3 + i].animate.move_to(g_slots[i]) for i in range(3)],
            run_time=0.55,
        )
        self.wait(0.8)
        self.play(
            FadeOut(uneven_lbl),
            *[walkers[idx].animate.move_to(b_slots[k]) for k, idx in enumerate(perm[:3])],
            *[walkers[idx].animate.move_to(g_slots[k]) for k, idx in enumerate(perm[3:])],
            run_time=0.75,
        )
        self.finish()


def _s07_backdrop():
    """Shared builder for S07Predict end state and S08Think backdrop."""
    hall = make_hallway(lanes=2, width=11.8, height=4.0, center=(0, -0.05, 0), show_thresholds=False)
    sheet = RoundedRectangle(corner_radius=0.14, width=5.6, height=0.82,
                             stroke_color=TEXT, stroke_width=3, fill_color=TEXT, fill_opacity=0.12).move_to([-1.2, 2.55, 0])
    sheet_lbl = T("Shared instructions", 28, TEXT).move_to(sheet)
    blue_card = make_word_card("Old-age words", color=BLUE, width=3.1, height=1.1, size=28).move_to([-3.0, 0.85, 0])
    gold_card = make_word_card("Neutral words", color=GOLD, width=3.1, height=1.1, size=28).move_to([0.6, 0.85, 0])
    clip_b = Line(sheet.get_bottom() + LEFT * 1.8, blue_card.get_top(), color=TEXT, stroke_width=3)
    diff_tab = boxed_label("Different instructions", RED, size=26, pad=0.16).move_to([0.6, -0.85, 0])
    coin = Circle(radius=0.52, stroke_color=TEXT, stroke_width=4, fill_color=TEXT, fill_opacity=0.2).move_to([4.1, 1.25, 0])
    coin.stretch(0.16, 0)
    coin_lbl = T("Flip again?", 26, TEXT).next_to(coin, DOWN, buff=0.16)
    return VGroup(hall, sheet, sheet_lbl, clip_b, blue_card, gold_card, diff_tab, coin, coin_lbl)


class S07Predict(SpokenScene):
    def construct(self):
        hall = make_hallway(lanes=2, width=11.8, height=4.0, center=(0, -0.05, 0), show_thresholds=False)
        sheet = RoundedRectangle(corner_radius=0.14, width=5.6, height=0.82,
                                 stroke_color=TEXT, stroke_width=3, fill_color=TEXT, fill_opacity=0.12).move_to([-1.2, 2.55, 0])
        sheet_lbl = T("Shared instructions", 28, TEXT).move_to(sheet)
        blue_card = make_word_card("Old-age words", color=BLUE, width=3.1, height=1.1, size=28).move_to([-3.0, 0.85, 0])
        gold_card = make_word_card("Neutral words", color=GOLD, width=3.1, height=1.1, size=28).move_to([0.6, 0.85, 0])
        clip_b = Line(sheet.get_bottom() + LEFT * 1.8, blue_card.get_top(), color=TEXT, stroke_width=3)
        clip_g = Line(sheet.get_bottom() + RIGHT * 1.8, gold_card.get_top(), color=TEXT, stroke_width=3)
        w1 = make_participant_token(brisk=True, radius=0.32).move_to([-4.2, -0.85, 0])
        w2 = make_participant_token(brisk=False, radius=0.32).move_to([-3.2, -0.85, 0])
        self.play(FadeIn(hall), FadeIn(sheet), FadeIn(sheet_lbl), FadeIn(blue_card), FadeIn(gold_card),
                  Create(clip_b), Create(clip_g), FadeIn(w1), FadeIn(w2), run_time=0.8)
        # Walk starting-trait badges into testing area as "balances starting traits" is spoken
        self.play(w1.animate.shift(RIGHT * 2.2), w2.animate.shift(RIGHT * 2.2), run_time=1.8)

        self.at("not differences added")
        self.play(FadeOut(w1, shift=RIGHT * 1.2), FadeOut(w2, shift=RIGHT * 1.2), run_time=1.1)

        self.at("different instructions")
        diff_tab = boxed_label("Different instructions", RED, size=26, pad=0.16).move_to([0.6, -2.5, 0])
        self.play(FadeOut(clip_g), diff_tab.animate.move_to([0.6, -0.85, 0]), run_time=1.0)

        self.at("Could flipping the coin")
        coin_face = Circle(radius=0.52, stroke_color=TEXT, stroke_width=4, fill_color=TEXT, fill_opacity=0.2).move_to([4.1, 1.25, 0])
        coin_lbl = T("Flip again?", 26, TEXT).next_to(coin_face, DOWN, buff=0.16)
        q = question_card("Would another flip help?", color=TEXT, size=30, y=-3.05)
        self.play(FadeIn(coin_face), FadeIn(coin_lbl), FadeIn(q, shift=UP * 0.15), run_time=0.7)
        self.play(coin_face.animate.stretch(0.16, 0), run_time=1.4)
        self.finish()


class S08Think(PredictPause):
    QUESTION = "Would another flip help?"
    OPTIONS = ()
    CARD = {"color": TEXT, "size": 30, "y": -3.05}
    SECONDS = 4.1

    def backdrop(self):
        return _s07_backdrop()


class S09Confounds(SpokenScene):
    def construct(self):
        hall = make_hallway(lanes=2, width=11.8, height=4.3, center=(0, -0.38, 0), show_thresholds=False)
        sheet = RoundedRectangle(corner_radius=0.14, width=5.6, height=0.82,
                                 stroke_color=TEXT, stroke_width=3, fill_color=TEXT, fill_opacity=0.12).move_to([-1.2, 2.6, 0])
        sheet_lbl = T("Shared instructions", 28, TEXT).move_to(sheet)
        blue_card = make_word_card("Old-age words", color=BLUE, width=3.1, height=1.0, size=28).move_to([-3.2, 0.85, 0])
        gold_card = make_word_card("Neutral words", color=GOLD, width=3.1, height=0.78, size=26).move_to([-3.2, -0.78, 0])
        clip_b = Line(sheet.get_bottom() + LEFT * 2.0, blue_card.get_top(), color=TEXT, stroke_width=3)
        diff_tab = boxed_label("Different instructions", RED, size=26, pad=0.14).move_to([-3.2, -1.58, 0])
        coin = make_coin(center=[4.6, 2.6, 0], radius=0.42)

        w_top = load_person("student_walk.png", height=1.45).move_to([0.2, 0.72, 0])
        w_bot = load_person("student_walk.png", height=1.45, ring_color=GOLD).move_to([0.2, -1.10, 0])
        self.add(hall, sheet, sheet_lbl, clip_b, blue_card, gold_card, diff_tab, coin, w_top, w_bot)

        # Flip coin and swap walkers while RED tab stays fixed on GOLD card
        self.play(
            coin.coin.animate.stretch(0.08, 0),
            w_top.animate.move_to([0.2, -1.10, 0]),
            w_bot.animate.move_to([0.2, 0.72, 0]),
            run_time=1.0,
        )
        self.play(coin.coin.animate.stretch(1.0 / 0.08, 0), run_time=0.35)

        self.at("a confound")
        conf_tab = boxed_label("Confound", RED, size=26, pad=0.14).move_to(diff_tab)
        self.play(swap(diff_tab, conf_tab, run_time=0.65))

        self.at("either could shift")
        t_val = ValueTracker(0.15)
        timer = make_timer_dial(t_val, center=[4.4, -0.35, 0], radius=0.74, color=TEAL)
        q_g = M("?", 30, GOLD).move_to([2.9, -0.78, 0])
        q_r = M("?", 30, RED).move_to([2.9, -1.58, 0])
        arr_g = Arrow(gold_card.get_right() + RIGHT * 0.1, q_g.get_left() + LEFT * 0.12, color=GOLD, stroke_width=3.5, buff=0.04)
        arr_r = Arrow(conf_tab.get_right() + RIGHT * 0.1, q_r.get_left() + LEFT * 0.12, color=RED, stroke_width=3.5, buff=0.04)
        self.play(
            w_top.animate.move_to([1.2, 0.72, 0]),
            w_bot.animate.move_to([0.0, 0.72, 0]),
            FadeIn(timer), Create(arr_g), Create(arr_r), FadeIn(q_g), FadeIn(q_r),
            run_time=0.95,
        )

        self.at("Internal validity")
        iv_badge = boxed_label("Internal validity", TEAL, size=30, pad=0.22).move_to([0.0, -3.0, 0])
        # Route clip_g cleanly around left edge of blue_card so it never crosses Old-age words
        clip_g = make_elbow(sheet.get_left() + LEFT * 0.02, gold_card.get_left() + LEFT * 0.02,
                            x_mid=-5.25, color=TEXT, stroke_width=3)
        self.play(
            FadeOut(conf_tab, shift=RIGHT * 1.5),
            FadeOut(arr_r), FadeOut(q_r), FadeOut(q_g), FadeOut(arr_g),
            run_time=0.75,
        )
        self.play(Create(clip_g), FadeIn(iv_badge, shift=UP * 0.12), t_val.animate.set_value(0.85), run_time=0.9)
        self.finish()


class S10Bias(SpokenScene):
    def construct(self):
        hall = make_hallway(lanes=1, width=11.8, height=4.1, center=(0, -0.25, 0), show_thresholds=True)
        st3 = boxed_label("3. Block the bias", TEAL, size=26, pad=0.14).move_to([-4.2, 2.95, 0])
        self.add(hall, st3)

        researcher = place_feet_on(load_person("researcher_hold.png", height=1.80), hall.finish_x + 0.15, hall.floor_y)
        sw_pos = researcher.get_center() + np.array([_SW_NORM_X * researcher.width, _SW_NORM_Y * researcher.height, 0.0])

        wx = ValueTracker(hall.start_x + 0.1)
        walker = place_feet_on(load_person("student_walk.png", height=1.75), wx.get_value(), hall.floor_y)
        walker.add_updater(lambda m: m.set_x(wx.get_value()))
        self.play(FadeIn(researcher), FadeIn(walker), run_time=0.6)

        # Walker walks BEFORE "stopwatch click" so cue lands cleanly on time
        self.play(
            wx.animate(rate_func=linear).set_value(hall.finish_x - 1.45),
            run_time=4.4,
        )

        self.at("stopwatch click")
        ring = Circle(radius=0.18, stroke_color=RED, stroke_width=4.5).move_to(sw_pos)
        self.play(Create(ring), run_time=0.35)
        self.play(ring.animate.scale(1.35), rate_func=there_and_back, run_time=0.55)

        self.at("experimenter expectancy bias")
        eeb_lbl = boxed_label("Experimenter expectancy bias", RED, size=28, pad=0.18).move_to([1.2, 2.55, 0])
        self.play(FadeIn(eeb_lbl, shift=DOWN * 0.1), run_time=0.55)

        self.at("guess about the goal")
        self.play(FadeOut(ring), FadeOut(eeb_lbl), run_time=0.3)
        cue_arc = CurvedArrow(
            researcher.get_top() + LEFT * 0.25 + DOWN * 0.22,
            [walker.get_right()[0] + 0.15, walker.get_top()[1] + 0.05, 0],
            angle=0.55,
            color=RED,
            stroke_width=5,
            tip_length=0.22,
        )
        self.play(Create(cue_arc), run_time=0.6)
        self.play(wx.animate.set_value(wx.get_value() + 0.30), run_time=0.5)

        self.at("Demand characteristics")
        dc_lbl = boxed_label("Demand characteristics", RED, size=28, pad=0.18).move_to([0.4, 2.55, 0])
        self.play(FadeOut(cue_arc, run_time=0.3), FadeIn(dc_lbl, shift=DOWN * 0.1, run_time=0.5))
        walker.clear_updaters()
        self.finish()


class S11BlindingPlacebo(SpokenScene):
    def construct(self):
        hall = make_hallway(lanes=1, width=11.8, height=4.2, center=(0, -0.25, 0), show_thresholds=False)
        blue_card = make_word_card("Old-age words", color=BLUE, width=3.1, height=1.1, size=28).move_to([-2.8, 0.9, 0])
        gold_card = make_word_card("Neutral words", color=GOLD, width=3.1, height=1.1, size=28).move_to([2.8, 0.9, 0])
        self.add(hall, blue_card, gold_card)

        self.at("hides assignments")
        sl_l = RoundedRectangle(corner_radius=0.16, width=3.3, height=1.25,
                                stroke_color=TEXT, stroke_width=3, fill_color=TEXT, fill_opacity=0.95).move_to(blue_card)
        sl_r = sl_l.copy().move_to(gold_card)
        sl_l_lbl = T("Double blind", 28, BG).move_to(sl_l)
        sl_r_lbl = T("Double blind", 28, BG).move_to(sl_r)
        sleeve_l = VGroup(sl_l, sl_l_lbl)
        sleeve_r = VGroup(sl_r, sl_r_lbl)
        roles = T("Hidden from: participant  |  staff  |  scorer", 26, TEXT).move_to([0, -1.6, 0])
        # Use ReplacementTransform so old text and new sleeve text never overlap
        self.play(
            ReplacementTransform(blue_card, sleeve_l),
            ReplacementTransform(gold_card, sleeve_r),
            FadeIn(roles),
            run_time=0.9,
        )

        self.at("Expecting treatment")
        cup_a = make_coded_cup("A", center=[-1.55, -0.55, 0], height=1.50, reveal_color=BLUE, reveal_text="Sugar drink")
        cup_b = make_coded_cup("B", center=[1.55, -0.55, 0], height=1.50, reveal_color=GOLD, reveal_text="Sweetener drink", placebo_tag=True)
        table = Line([-3.4, cup_a.bottom_y, 0], [3.4, cup_a.bottom_y, 0], color=SLATE_LINE, stroke_width=6)
        child = place_feet_on(load_person("child_cup.png", height=1.75), -4.5, -1.45)
        observer = place_feet_on(load_person("observer_clip.png", height=2.15), 4.5, -1.45)
        self.play(
            FadeOut(roles),
            ReplacementTransform(sleeve_l, cup_a.front),
            ReplacementTransform(sleeve_r, cup_b.front),
            FadeIn(table), FadeIn(child), FadeIn(observer),
            run_time=1.0,
        )

        self.at("a placebo")
        pl_badge = boxed_label("Placebo: matched inactive substitute", GOLD, size=26, pad=0.16).move_to([0.0, -2.95, 0])
        eq_a = Arrow([-3.1, 0.25, 0], [-2.2, 0.25, 0], color=GOLD, stroke_width=3.5)
        eq_b = Arrow([3.1, 0.25, 0], [2.2, 0.25, 0], color=GOLD, stroke_width=3.5)
        self.play(FadeIn(pl_badge, shift=UP * 0.1), Create(eq_a), Create(eq_b), run_time=0.75)

        self.at("In sugar tests")
        self.play(FadeOut(pl_badge), FadeOut(eq_a), FadeOut(eq_b), run_time=0.35)

        self.at("sugar or sweetener cups")
        self.play(FadeIn(cup_a.key, shift=UP * 0.15), FadeIn(cup_b.key, shift=UP * 0.15), run_time=0.75)

        self.at("neither child nor observer")
        both_lbl = T("Neither child nor observer knows", 28, TEXT).move_to([0.0, -2.95, 0])
        self.play(FadeOut(cup_a.key, shift=DOWN * 0.15), FadeOut(cup_b.key, shift=DOWN * 0.15), FadeIn(both_lbl), run_time=0.75)
        self.finish()


class S12Payoff(SpokenScene):
    def construct(self):
        tp = TwoPanel("1996: Stopwatch, 30 students", "2012: Infrared beams, 120 students", colors=(TEXT, TEAL),
                      top=3.15, bottom=-2.35, gap=0.45, width=12.4, size=26)
        left_panel = VGroup(tp.left_frame, tp.left_head)
        right_panel = VGroup(tp.right_frame, tp.right_head)

        p_l = Plot(box=(-5.3, -1.0, -1.65, 1.85), xr=(0, 3), yr=(0, 9),
                   xticks=[], yticks=[(0, "0"), (3, "3"), (6, "6"), (9, "9")], ylabel="s", size=24, label_size=24)
        p_r = Plot(box=(1.1, 5.4, -1.65, 1.85), xr=(0, 3), yr=(0, 9),
                   xticks=[], yticks=[(0, "0"), (3, "3"), (6, "6"), (9, "9")], ylabel="s", size=24, label_size=24)

        sw_icon = VGroup(
            Circle(radius=0.28, stroke_color=TEXT, stroke_width=3, fill_color=BG, fill_opacity=0.9),
            Line([0, 0, 0], [0.12, 0.14, 0], color=TEXT, stroke_width=3),
        ).move_to([-1.2, 1.85, 0])

        b96 = ValueTracker(0.01)
        g96 = ValueTracker(0.01)
        b12 = ValueTracker(0.01)
        g12 = ValueTracker(0.01)

        def make_bar(plot, x_pos, val_tracker, final_val, col):
            x_left = plot.pt(x_pos - 0.35, 0)[0]
            x_right = plot.pt(x_pos + 0.35, 0)[0]
            w = x_right - x_left
            y0 = plot.pt(x_pos, 0)[1]
            bar = always_redraw(lambda: Rectangle(
                width=w, height=max(0.02, plot.pt(x_pos, val_tracker.get_value())[1] - y0),
                fill_color=col, fill_opacity=0.88, stroke_color=col, stroke_width=2
            ).move_to([plot.pt(x_pos, 0)[0], y0 + max(0.02, plot.pt(x_pos, val_tracker.get_value())[1] - y0) / 2, 0]))
            num = M(f"{final_val:.2f} s", 24, col).move_to(
                [plot.pt(x_pos, 0)[0], plot.pt(x_pos, final_val)[1] + 0.25, 0]
            )
            return bar, num

        bar_b96, num_b96 = make_bar(p_l, 1.0, b96, 8.28, BLUE)
        bar_g96, num_g96 = make_bar(p_l, 2.1, g96, 7.30, GOLD)
        lbl_b96 = T("Old-age", 24, BLUE).next_to(p_l.pt(1.0, 0), DOWN, buff=0.14)
        lbl_g96 = T("Neutral", 24, GOLD).next_to(p_l.pt(2.1, 0), DOWN, buff=0.14)

        self.at("1996")
        self.play(FadeIn(left_panel), FadeIn(p_l), FadeIn(sw_icon), FadeIn(lbl_b96), FadeIn(lbl_g96), run_time=0.55)

        self.at("stopwatch")
        self.play(Rotate(sw_icon[1], -0.45, about_point=sw_icon[0].get_center()), rate_func=there_and_back, run_time=0.6)

        self.at("30 students")
        self.add(bar_b96, bar_g96)
        self.play(b96.animate.set_value(8.28), g96.animate.set_value(7.30), run_time=1.0)
        self.play(FadeIn(num_b96), FadeIn(num_g96), run_time=0.25)

        self.at("2012")
        lbl_b12 = T("Old-age", 24, BLUE).next_to(p_r.pt(1.0, 0), DOWN, buff=0.14)
        lbl_g12 = T("Neutral", 24, GOLD).next_to(p_r.pt(2.1, 0), DOWN, buff=0.14)
        beam_l = DashedLine(p_r.pt(0.25, 0), p_r.pt(0.25, 8.8), color=TEAL, stroke_width=4, dash_length=0.18)
        beam_r = DashedLine(p_r.pt(2.75, 0), p_r.pt(2.75, 8.8), color=TEAL, stroke_width=4, dash_length=0.18)
        em_l = Dot(p_r.pt(0.25, 8.8), radius=0.09, color=TEAL)
        em_r = Dot(p_r.pt(2.75, 8.8), radius=0.09, color=TEAL)
        self.play(
            FadeIn(right_panel), FadeIn(p_r), FadeIn(lbl_b12), FadeIn(lbl_g12),
            Create(beam_l), Create(beam_r), FadeIn(em_l), FadeIn(em_r),
            run_time=0.75,
        )

        self.at("infrared beams")
        self.play(
            beam_l.animate.set_stroke(width=6),
            beam_r.animate.set_stroke(width=6),
            rate_func=there_and_back,
            run_time=0.7,
        )

        self.at("Result")
        bar_b12, num_b12 = make_bar(p_r, 1.0, b12, 6.27, BLUE)
        bar_g12, num_g12 = make_bar(p_r, 2.1, g12, 6.39, GOLD)
        self.add(bar_b12, bar_g12)
        self.play(
            tp.right_frame.animate(rate_func=there_and_back).set_stroke(TEAL, width=4),
            b12.animate.set_value(6.27),
            g12.animate.set_value(6.39),
            run_time=0.85,
        )
        self.play(FadeIn(num_b12), FadeIn(num_g12), run_time=0.25)

        self.at("no reliable difference")
        no_diff = boxed_label("No reliable difference", TEAL, size=26, pad=0.14).move_to([3.2, -2.95, 0])
        self.play(FadeIn(no_diff, shift=UP * 0.1), run_time=0.45)
        self.finish()


class S13Close(SpokenScene):
    def construct(self):
        # Start with compact 1996 vs 2012 bars + stopwatch icon, fade bars into "?" over stopwatch
        b1 = Rectangle(width=0.65, height=1.9, fill_color=BLUE, fill_opacity=0.85, stroke_width=0).move_to([-2.4, -0.1, 0])
        g1 = Rectangle(width=0.65, height=1.6, fill_color=GOLD, fill_opacity=0.85, stroke_width=0).move_to([-1.5, -0.25, 0])
        b2 = Rectangle(width=0.65, height=1.35, fill_color=BLUE, fill_opacity=0.85, stroke_width=0).move_to([1.5, -0.37, 0])
        g2 = Rectangle(width=0.65, height=1.40, fill_color=GOLD, fill_opacity=0.85, stroke_width=0).move_to([2.4, -0.35, 0])
        bars = VGroup(b1, g1, b2, g2)
        sw_big = VGroup(
            Circle(radius=0.85, stroke_color=TEXT, stroke_width=4, fill_color=BG, fill_opacity=0.9),
            Line([0, 0, 0], [0.32, 0.38, 0], color=TEXT, stroke_width=4),
        ).move_to([0, -0.25, 0])
        self.play(FadeIn(bars), FadeIn(sw_big), run_time=0.5)

        self.at("failed a stricter repeat")
        q_big = M("?", 52, TEAL).move_to([0, 1.35, 0])
        lbl_96 = T("Why 1996 differed?", 30, TEXT).move_to([0, -1.7, 0])
        self.play(FadeOut(bars), FadeIn(q_big, shift=DOWN * 0.1), FadeIn(lbl_96), run_time=0.75)

        self.at("proving why")
        hl_ring = Circle(radius=0.98, stroke_color=TEAL, stroke_width=3.5).move_to(sw_big)
        self.play(Create(hl_ring), q_big.animate.set_color(GOLD), run_time=1.0)

        self.at("Judge claims by their checks")
        hall = make_hallway(lanes=1, width=11.8, height=4.1, center=(0, -0.25, 0), show_thresholds=False)
        strip = make_five_checks(y=0.05, active_count=3, dim_after=3, checkmarks=True)
        self.play(FadeOut(q_big), FadeOut(lbl_96), FadeOut(sw_big), FadeOut(hl_ring), FadeIn(hall), FadeIn(strip), run_time=0.8)

        self.at("At a birthday party")
        cup_a = make_coded_cup("A", center=[-1.55, -0.15, 0], height=1.75)
        cup_b = make_coded_cup("B", center=[1.55, -0.15, 0], height=1.75)
        table_top = Rectangle(width=8.2, height=0.32, fill_color=GOLD, fill_opacity=0.35,
                              stroke_color=GOLD, stroke_width=2.5).move_to([0, cup_a.bottom_y - 0.16, 0])
        q_sugar = T("Sugar and wild energy?", 36, TEXT).move_to([0, 2.45, 0])
        self.play(FadeOut(strip), FadeIn(table_top), FadeIn(cup_a), FadeIn(cup_b), FadeIn(q_sugar, shift=UP * 0.12), run_time=0.85)

        self.at("does sugar make kids wild")
        q_a = M("?", 32, GOLD).next_to(cup_a, UP, buff=0.15)
        q_b = M("?", 32, GOLD).next_to(cup_b, UP, buff=0.15)
        self.play(q_sugar.animate.set_color(GOLD), FadeIn(q_a, shift=DOWN * 0.1), FadeIn(q_b, shift=DOWN * 0.1), run_time=1.1)

        self.at("fair test tell")
        ft_badge = T("How would a fair test tell?", 28, TEAL).move_to([0.0, -3.0, 0])
        self.play(FadeIn(ft_badge, shift=UP * 0.12), run_time=0.8)
        self.finish()


class S14End(EndCard):
    LINE = "Measure the idea. Isolate the cause. Block the bias."
