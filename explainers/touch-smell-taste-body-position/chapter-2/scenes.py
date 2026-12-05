"""Inside Tracking and Reading Sensor Density, chapter 2.

Color map: teal mechanical touch, orange temperature, red damage, gold taste,
green smell, purple proprioception, amber vestibular, light blue sight, white brain.
The figure, curb and brain hub share fixed landmarks across the balance sequence.
"""

from bp_parts import *
from bp_style import EndCard


PURPLE = "#A888E0"
AMBER = "#FFAF56"
VISION = "#9DD9FF"
SKIN = "#50617B"
EDGE = "#8597B2"
PAVEMENT = "#263B52"
PAVEMENT_EDGE = "#61778E"
HUB = np.array([4.68, 2.16, 0.0])
FORMULA = "fiber density = total fibers ÷ skin area (cm²)"
QUESTION = "Sight or landing pressure?"
OPTIONS = ("sight", "landing pressure")
WHOLE_FIBERS, WHOLE_AREA = 230_000, 15_000
TIP_FIBERS, TIP_AREA = 5_061, 21
WHOLE_DENSITY = round(WHOLE_FIBERS / WHOLE_AREA)
TIP_DENSITY = round(TIP_FIBERS / TIP_AREA)


def xy(x, y):
    return np.array([x, y, 0.0])


def silhouette(points, fill=SKIN, stroke=EDGE, width=2.5):
    outline = VMobject(
        fill_color=fill, fill_opacity=1, stroke_color=stroke, stroke_width=width
    )
    outline.set_points_smoothly([xy(*p) for p in (*points, points[0])])
    return outline


def trace(points, color, width=3, opacity=1):
    line = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity)
    line.set_points_smoothly([np.asarray(p) for p in points])
    return line


def oval(w, h, center, fill=SKIN, stroke=EDGE, width=2.5):
    return Ellipse(
        width=w, height=h, fill_color=fill, fill_opacity=1,
        stroke_color=stroke, stroke_width=width
    ).move_to(center)


def segment(start, end, thickness, fill=SKIN):
    axis = end - start
    return oval(np.linalg.norm(axis) + thickness * 0.48, thickness, (start + end) / 2,
                fill=fill).rotate(angle_of_vector(axis))


def brain():
    shell = silhouette(
        [(-0.90, -0.10), (-0.92, 0.30), (-0.64, 0.58), (-0.32, 0.68),
         (0.05, 0.76), (0.47, 0.64), (0.81, 0.43), (0.95, 0.07),
         (0.72, -0.29), (0.30, -0.38), (0.04, -0.63), (-0.18, -0.61),
         (-0.29, -0.34), (-0.62, -0.32)],
        fill="#4C576B", stroke=WHITE, width=3.5
    )
    folds = VGroup(
        trace([xy(-0.8, 0.20), xy(-0.52, 0.24), xy(-0.31, 0.12), xy(-0.29, -0.16)], WHITE, 2),
        trace([xy(-0.35, 0.57), xy(-0.18, 0.39), xy(0.08, 0.32), xy(0.22, 0.12)], WHITE, 2),
        trace([xy(0.17, 0.62), xy(0.37, 0.43), xy(0.66, 0.37)], WHITE, 2),
        trace([xy(0.78, 0.09), xy(0.50, 0.13), xy(0.35, -0.04), xy(0.36, -0.28)], WHITE, 2),
    )
    return VGroup(shell, folds).scale(0.83).shift(HUB)


def body(pose="rest", eyes_closed=False):
    """Front-facing chapter silhouette. Only limbs and eyelids change with pose."""
    torso = silhouette(
        [(-2.42, 1.17), (-1.60, 1.48), (-0.78, 1.17), (-0.90, 0.60),
         (-1.06, -0.24), (-0.93, -0.90), (-1.34, -1.05), (-1.89, -1.05),
         (-2.28, -0.85), (-2.15, -0.18), (-2.28, 0.56)]
    )
    neck = oval(0.48, 0.65, xy(-1.60, 1.47))
    head = oval(1.25, 1.51, xy(-1.60, 2.22))
    ears = VGroup(oval(0.20, 0.36, xy(-2.23, 2.17)), oval(0.20, 0.36, xy(-0.97, 2.17)))
    eyes = VGroup(*[
        oval(0.16, 0.035 if eyes_closed else 0.11, xy(x, 2.33), TEXT, TEXT, 1)
        for x in (-1.84, -1.36)
    ])
    nose = trace([xy(-1.59, 2.28), xy(-1.67, 2.13), xy(-1.57, 2.10)], EDGE, 1.6)
    mouth = Line(xy(-1.76, 1.97), xy(-1.45, 1.97), color=EDGE, stroke_width=2)

    arm_poses = {
        "rest": ((-2.91, 0.28), (-3.13, -0.54), (-0.29, 0.26), (-0.04, -0.49)),
        "ready": ((-3.02, 0.35), (-2.84, 0.69), (-0.19, 0.35), (-0.36, 0.70)),
        "touch": ((-2.77, 0.37), (-1.86, 0.68), (-0.41, 0.37), (-1.34, 0.68)),
        "stride": ((-2.99, 0.23), (-3.43, -0.31), (-0.06, 0.54), (0.41, 0.16)),
        "hover": ((-2.85, 0.19), (-3.36, -0.48), (-0.08, 0.62), (0.39, 0.28)),
        "land": ((-2.82, 0.12), (-3.15, -0.50), (-0.12, 0.45), (0.30, 0.04)),
        "steady": ((-2.88, 0.44), (-3.61, 0.31), (-0.17, 0.53), (0.57, 0.54)),
        "palms": ((-2.91, 0.47), (-3.55, 0.81), (-0.28, 0.47), (0.35, 0.81)),
    }
    arms, hands, tips = VGroup(), VGroup(), []
    bends = arm_poses[pose]
    for i, sx in enumerate((-2.30, -0.91)):
        shoulder, elbow, wrist = xy(sx, 1.02), xy(*bends[i * 2]), xy(*bends[i * 2 + 1])
        along = normalize(wrist - elbow)
        arms.add(VGroup(segment(shoulder, elbow, 0.53), segment(elbow, wrist, 0.41)))
        hands.add(oval(0.42, 0.34, wrist + along * 0.12).rotate(angle_of_vector(along)))
        tip = wrist + along * 0.32
        hands.add(oval(0.23, 0.106, wrist + along * 0.265).rotate(angle_of_vector(along)))
        tips.append(tip)

    foot_poses = {
        "stride": ((-2.30, -1.53), (-2.77, -2.16), (-0.60, -1.42), (0.55, -1.87)),
        "hover": ((-2.31, -1.57), (-2.57, -2.16), (-0.61, -1.66), (0.90, -2.29)),
        "land": ((-2.27, -1.53), (-2.52, -2.16), (-0.50, -1.86), (1.10, -2.78)),
        "steady": ((-2.25, -1.55), (-2.50, -2.16), (-0.30, -1.92), (1.10, -2.78)),
    }
    legs, shoes = VGroup(), VGroup()
    feet = foot_poses.get(pose, ((-1.99, -1.58), (-2.12, -2.16), (-1.18, -1.58), (-1.07, -2.16)))
    for i, hx in enumerate((-1.98, -1.22)):
        hip, knee, ankle = xy(hx, -0.78), xy(*feet[i * 2]), xy(*feet[i * 2 + 1])
        legs.add(VGroup(segment(hip, knee, 0.64), segment(knee, ankle, 0.48)))
        shoes.add(oval(0.69, 0.32, ankle + xy(0.19 if i else -0.09, -0.08),
                       fill="#6F819C"))
    face = VGroup(ears, head, eyes, nose, mouth)
    figure = VGroup(legs, shoes, neck, torso, face, arms, hands)
    figure.face, figure.shoes, figure.hands = face, shoes, hands
    figure.legs, figure.torso, figure.arms = legs, torso, arms
    figure.tips = tips
    return figure


def curb():
    upper = Polygon(
        xy(-6.43, -2.40), xy(-0.55, -2.40), xy(0.25, -2.77), xy(-6.43, -2.77),
        color=PAVEMENT_EDGE, stroke_width=2.5, fill_color="#41566D", fill_opacity=1
    )
    lower = Polygon(
        xy(-6.43, -2.77), xy(0.25, -2.77), xy(1.06, -3.02), xy(6.43, -3.02),
        xy(6.43, -3.62), xy(-6.43, -3.62),
        color=PAVEMENT_EDGE, stroke_width=2.5, fill_color=PAVEMENT, fill_opacity=1
    )
    riser = Polygon(
        xy(-0.55, -2.40), xy(0.25, -2.77), xy(1.06, -3.02), xy(0.25, -3.02),
        color=PAVEMENT_EDGE, stroke_width=2.5, fill_color="#374C64", fill_opacity=1
    )
    return VGroup(lower, upper, riser)


def curb_tag():
    return scope_tag(size=28, color=TEXT).shift(UP * 0.62)


def predict_world():
    return VGroup(curb(), body("hover"), brain(), curb_tag())


def predict_card():
    card = question_card(QUESTION, OPTIONS, y=3.38, size=36, chip_size=30,
                         chips_at=xy(3.64, 0.53), left=-5.89)
    for option in card.chips:
        marker = Circle(radius=0.088, color=TEXT, stroke_width=2.5)
        marker.next_to(option, LEFT, buff=0.20)
        option.add(marker)
    return card


def route(points, color, width=4):
    return trace(points, color, width, opacity=0.66)


def transmit(path, color, seconds, count=3, spacing=0.24, radius=0.089):
    """A finite train of impulses travels along a sensory pathway."""
    def move_packet(packet, alpha):
        head = 1.34 * alpha
        packet[0].pointwise_become_partial(path, np.clip(head - 0.34, 0, 1), min(head, 1))
        packet[1].move_to(packet[0].get_end())
        packet[1].set_opacity(min(1, (1.34 - head) / 0.34))

    packets = []
    for _ in range(count):
        ribbon = path.copy().set_stroke(color, width=23, opacity=0.92)
        head = Dot(path.get_start(), radius=max(0.12, radius), color=color)
        packets.append(UpdateFromAlphaFunc(VGroup(ribbon, head), move_packet,
                                           rate_func=linear, remover=True))
    return LaggedStart(*packets, lag_ratio=spacing, run_time=seconds)


def relay_paths():
    return {
        "sight": route([xy(-1.36, 2.33), xy(0.10, 2.68), xy(2.15, 2.75), xy(4.05, 2.42)], VISION),
        "pressure": route([xy(1.28, -2.94), xy(2.29, -2.15), xy(2.64, -0.74),
                           xy(3.63, 0.54), xy(4.46, 1.75)], TEAL),
        "ear": route([xy(-0.99, 2.13), xy(0.84, 2.12), xy(2.50, 2.16), xy(4.05, 2.20)], AMBER),
        "limb": route([xy(-0.53, 0.56), xy(0.92, 0.87), xy(2.60, 1.05), xy(4.15, 1.98)], PURPLE),
    }


class S00LinkAndHook(SpokenScene):
    def construct(self):
        figure, hub, tag = body(), brain(), curb_tag()
        clues = [
            (route([xy(-0.39, 0.27), xy(1.03, 0.78), xy(2.90, 1.10), xy(4.16, 1.92)], TEAL), TEAL),
            (route([xy(-1.50, 1.96), xy(0.83, 1.57), xy(2.90, 1.68), xy(4.02, 2.11)], GOLD), GOLD),
            (route([xy(-1.58, 2.13), xy(0.84, 2.34), xy(2.84, 2.56), xy(4.05, 2.38)], GREEN), GREEN),
        ]
        self.add(figure, hub, tag)
        self.at("skin mouth and nose")
        self.play(LaggedStart(*[Create(p) for p, _ in clues], lag_ratio=0.46), run_time=1.7)
        self.at("send outside clues", lead=0)
        self.play(*[transmit(p, c, 2.5) for p, c in clues])
        self.at("yet how do your")
        self.play(*[FadeOut(p) for p, _ in clues],
                  Transform(figure, body("ready", eyes_closed=True)), run_time=0.52)
        self.at("your fingertips meet", lead=0)
        self.play(Transform(figure, body("touch", eyes_closed=True)), run_time=2.1)
        self.at("and how do you")
        ground = curb()
        self.play(FadeIn(ground, shift=UP * 0.28), Transform(figure, body("stride")), run_time=1.9)
        self.bring_to_back(ground)
        mark = T("?", 54, WHITE).move_to(xy(2.96, 2.10))
        self.at("without staring")
        self.play(Transform(figure, body("hover")), FadeIn(mark, scale=0.7), run_time=1.5)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Touch, Smell, Taste and Body Position"
    TITLE = "Inside Tracking and Reading Sensor Density"

    def construct(self):
        figure = body("touch", eyes_closed=True)
        hub = brain()
        arm = route([xy(-2.75, 0.37), xy(-2.36, 0.49), xy(-1.77, 0.66)], PURPLE, 5)
        ear = Dot(xy(-1.01, 2.15), radius=0.10, color=AMBER)
        title = T("Inside Tracking and\nReading Sensor Density", 42, font=TITLE_FONT,
                  line_spacing=0.9).move_to(xy(3.00, 0.20))
        # The line break is display-only. TITLE keeps the script's exact wording.
        lesson = T(self.LESSON, 28, TEXT).move_to(xy(3.0, -1.17))
        rule = Line(xy(2.06, -0.67), xy(3.94, -0.67), stroke_width=3, color=GOLD)
        self.add(figure, hub, ear, arm)
        self.play(FadeIn(title), FadeIn(lesson), GrowFromCenter(rule), run_time=0.47)
        self.play(transmit(arm, PURPLE, 1.37, count=1))
        self.wait(0.16)


def arm_cross_section(wrist):
    shoulder, elbow = xy(-4.48, 1.90), xy(-3.51, -1.04)
    upper = segment(shoulder, elbow, 1.72)
    fore = segment(elbow, wrist, 1.40)
    hand = oval(0.91, 0.68, wrist + xy(0.34, 0.15)).rotate(angle_of_vector(wrist - elbow))
    finger = oval(0.60, 0.22, wrist + xy(0.64, 0.32)).rotate(angle_of_vector(wrist - elbow))
    belly = segment(shoulder + xy(0.30, -0.26), elbow + xy(-0.15, 0.51), 0.81, fill="#735A87")
    tendon = segment(elbow + xy(-0.13, 0.58), elbow + xy(0.35, 0.11), 0.25, fill="#CBBADA")
    joint = oval(0.76, 0.65, elbow, fill="#B0A7BD")
    sketch = VGroup(upper, fore, hand, finger, joint, tendon, belly)
    return sketch


def spindle(stretch):
    return VGroup(*[
        ParametricFunction(
            lambda t, dx=dx: xy(-4.25 + dx + 0.47 * t + 0.083 * np.sin(t * TAU * 3),
                               1.37 - stretch * t), t_range=[0, 1, 0.04],
            color=PURPLE, stroke_width=4
        ) for dx in (-0.15, 0.15)
    ])


class S02Proprioception(SpokenScene):
    def construct(self):
        old, hub = body("touch", eyes_closed=True), brain()
        flexed, extended = xy(-0.80, 0.63), xy(0.56, 1.37)
        arm = arm_cross_section(flexed)
        control = VGroup(
            RoundedRectangle(width=0.88, height=1.34, corner_radius=0.11, color=EDGE,
                             fill_color=PAVEMENT, fill_opacity=1),
            RoundedRectangle(width=0.38, height=0.62, corner_radius=0.06,
                             color=EDGE, fill_color=SKIN, fill_opacity=1)
        ).move_to(xy(1.95, 1.64))
        coils = spindle(1.26)
        tag = scope_tag(size=28, color=TEXT)
        self.add(old, hub)
        self.at("your internal sense")
        self.play(FadeOut(old), FadeIn(arm, scale=0.84), run_time=1.15)
        self.at("limb position and movement")
        self.play(Transform(arm, arm_cross_section(xy(-1.10, 0.04))), run_time=1.52)
        self.at("lets you reach")
        self.play(FadeIn(control), Transform(arm, arm_cross_section(extended)), run_time=2.23)
        self.at("in the dark", lead=0)
        self.play(FadeIn(coils), run_time=0.64)

        main = route([xy(-3.83, 0.86), xy(-2.36, 1.76), xy(0.16, 2.62),
                      xy(1.95, 2.76), xy(4.01, 2.38)], PURPLE, 7)
        main_label = T("muscle stretch sensors", 32, PURPLE).move_to(xy(-2.61, 3.08))
        self.at("muscle stretch sensors")
        self.play(FadeIn(main_label), Transform(coils, spindle(1.72)), run_time=1.02)
        self.at("send the main signals")
        self.play(LaggedStart(Create(main), transmit(main, PURPLE, 1.85, radius=0.11),
                              lag_ratio=0.45), run_time=2.25)
        tendon = Dot(xy(-3.51, -0.57), radius=0.16, color=PURPLE)
        tendon_label = T("tendon sensors", 32, PURPLE).move_to(xy(-1.98, -2.33))
        tendon_line = route([tendon.get_center(), xy(-2.25, 0.17), xy(0.74, 1.13), xy(4.11, 2.00)],
                            PURPLE)
        self.at("tendon sensors report")
        self.play(swap(main_label, tendon_label, 0.75), FadeIn(tendon, scale=0.45),
                  FadeOut(main), FadeOut(control), run_time=0.75)
        self.at("how hard muscles pull")
        self.play(Transform(arm, arm_cross_section(xy(-0.18, 0.70))),
                  Create(tendon_line), run_time=1.03)
        self.play(transmit(tendon_line, PURPLE, 1.55, count=2))
        points = [xy(-3.58, -1.12), xy(-2.06, -0.76)]
        extras = VGroup(*[Dot(p, radius=0.113, color=PURPLE) for p in points])
        extra_label = T("joint + skin cues", 32, PURPLE).move_to(xy(-0.36, -2.31))
        extra_lines = [
            route([p, xy(-1.02, -0.23 + i * 0.42), xy(1.56, 0.45 + i * 0.46),
                   xy(4.15, 1.82 + 0.13 * i)], PURPLE, 2.6)
            for i, p in enumerate(points)
        ]
        self.at("skin and joint sensors")
        self.play(swap(tendon_label, extra_label, 0.75), FadeOut(tendon_line),
                  FadeIn(extras, scale=0.42), FadeIn(tag), run_time=0.75)
        self.at("add extra cues")
        self.play(*[Create(p) for p in extra_lines], run_time=0.47)
        self.play(*[transmit(p, PURPLE, 1.56, count=2, radius=0.07) for p in extra_lines])
        self.finish()


def ear_loops():
    base = xy(-2.53, -0.13)
    loops = VGroup()
    for w, h, angle, opacity in ((4.82, 4.66, 0, 0.35),
                                 (4.82, 1.42, 57 * DEGREES, 0.30),
                                 (4.82, 1.34, -56 * DEGREES, 0.24)):
        band = Ellipse(width=w, height=h, color=AMBER, stroke_width=27,
                       stroke_opacity=opacity).rotate(angle).shift(base)
        inner = band.copy().set_stroke(AMBER, width=3, opacity=0.93)
        loops.add(VGroup(band, inner))
    return loops


def gravity_organs():
    return VGroup(
        oval(1.27, 0.83, xy(0.11, -0.76), "#806044", AMBER, 3.5).rotate(-0.32),
        oval(0.82, 1.05, xy(0.97, -1.39), "#806044", AMBER, 3.5).rotate(-0.34),
        VGroup(*[Dot(xy(x, y), radius=0.064, color=AMBER) for x, y in
                 ((-0.20, -0.64), (0.04, -0.56), (0.28, -0.52),
                  (0.72, -1.36), (0.91, -1.27), (1.06, -1.20))])
    )


class S03Vestibular(SpokenScene):
    def construct(self):
        figure, hub = body("touch"), brain()
        head = figure.face
        origin = Dot(xy(-0.97, 2.12), radius=0.13, color=AMBER)
        self.add(figure, hub, scope_tag(size=28, color=TEXT))
        self.at("tracks limbs")
        self.play(Transform(figure, body("rest")), run_time=1.37)
        self.at("inner ear organs")
        self.play(FadeIn(origin, scale=0.5), run_time=0.55)
        system = T("vestibular system", 34, AMBER).move_to(xy(2.24, 0.69))
        self.at("the vestibular system")
        self.play(FadeIn(system), run_time=0.68)
        self.at("track your head")
        close_head = head.copy().scale(2.95).move_to(xy(-2.65, -0.16))
        enlarged_ear = origin.copy().scale(1.77).move_to(close_head[0][1])
        body_parts = [part for part in figure if part is not head]
        self.remove(figure)
        self.add(*body_parts, head, origin)
        self.play(FadeOut(*body_parts), Transform(head, close_head),
                  Transform(origin, enlarged_ear), run_time=1.43)
        head_and_ear = VGroup(head, origin)
        self.at("they detect turns")
        self.play(head_and_ear.animate.stretch(0.72, 0).rotate(-0.27), run_time=1.29)
        self.at("tilt and straight")
        self.play(Rotate(head_and_ear, 0.48), run_time=1.34)
        self.at("riding an elevator")
        self.play(head_and_ear.animate.shift(UP * 0.73), run_time=1.76)
        loops, chambers = ear_loops(), gravity_organs()
        canals_label = T("semicircular canals", 32, AMBER).move_to(xy(-2.52, 2.95))
        self.at("each inner ear")
        self.play(FadeOut(head_and_ear), FadeOut(system),
                  LaggedStart(*[FadeIn(g, scale=0.75) for g in loops], lag_ratio=0.38),
                  run_time=1.83)
        self.at("semicircular canals")
        self.play(FadeIn(canals_label), run_time=0.57)
        self.at("the loops sit")
        self.play(loops[0][0].animate.set_stroke(opacity=0.80), run_time=1.03)
        self.at("different angles", lead=0)
        self.play(loops[0][0].animate.set_stroke(opacity=0.35),
                  loops[1][0].animate.set_stroke(opacity=0.77), run_time=1.08)
        self.at("pick up different turns")
        self.play(loops[1][0].animate.set_stroke(opacity=0.30),
                  loops[2][0].animate.set_stroke(opacity=0.77), run_time=1.10)
        self.at("nearby gravity organs", lead=0.55)
        self.play(FadeIn(chambers, scale=0.83), loops[2][0].animate.set_stroke(opacity=0.24),
                  run_time=0.72)
        gravity_label = T("gravity organs", 32, AMBER).move_to(xy(1.00, -2.38))
        self.at("gravity organs sense")
        self.play(FadeIn(gravity_label), run_time=0.58)
        p = route([xy(0.82, -0.91), xy(2.44, -0.34), xy(3.47, 0.67), xy(4.43, 1.75)], AMBER)
        self.at("sense tilt and straight")
        self.play(Create(p), chambers.animate.rotate(0.14).shift(UP * 0.12), run_time=0.63)
        self.play(transmit(p, AMBER, 1.35))
        self.finish()


CANAL_CENTER = xy(-2.40, -0.10)
CANAL_X, CANAL_Y = 2.34, 2.25
HAIR_CELL_BASE = xy(-0.78, -0.48)


def canal_point(angle):
    return CANAL_CENTER + xy(CANAL_X * np.cos(angle), CANAL_Y * np.sin(angle))


def canal_shell(angle=0):
    wall = oval(5.95, 5.66, CANAL_CENTER, "#77583C", AMBER, 3.2)
    fluid = oval(5.41, 5.10, CANAL_CENTER, "#40475B", "#BA8B60", 2.3)
    inner = oval(3.55, 3.50, CANAL_CENTER, BG, AMBER, 3)
    seam = Line(xy(-3.81, 2.10), xy(-4.02, 2.39), color=AMBER, stroke_width=6)
    return VGroup(wall, fluid, inner, seam).rotate(angle, about_point=CANAL_CENTER)


def canal_fluid(displacement):
    angles = (-3.02, -2.74, -2.29, -1.97, -1.58, -1.23, -0.91,
              0.41, 0.68, 0.94, 1.30, 1.65, 1.91, 2.30, 2.59, 2.99)
    return VGroup(*[Dot(canal_point(a + displacement), radius=0.13 if i % 3 else 0.17,
                         color="#F5DFBA") for i, a in enumerate(angles)])


def cupula(deflection, turn):
    # Keep the edge at the sensory cells fixed. The farther edge follows the fluid.
    root_x, outer_x = -0.65, 0.15
    resting_outline = [
        (root_x, -0.61), (root_x, -0.26), (root_x, 0.32), (-0.49, 0.33),
        (-0.19, 0.25), (0.04, 0.15), (outer_x, 0.06), (outer_x, -0.12),
        (0.06, -0.32), (-0.14, -0.42), (-0.43, -0.57),
    ]
    flap = silhouette(
        [(x, y + deflection * (x - root_x) / (outer_x - root_x))
         for x, y in resting_outline],
        fill="#976D45", stroke=AMBER, width=3
    )
    return flap.rotate(turn, about_point=CANAL_CENTER)


def hair_cells(bend, turn):
    cells = VGroup()
    for j in range(4):
        center = HAIR_CELL_BASE + UP * (0.22 * j)
        y = center[1]
        cell = oval(0.30, 0.20, center, "#D3A56E", AMBER, 1.6)
        hairs = VGroup(*[
            trace([xy(-0.65, y + dy), xy(-0.56, y + dy + bend * 0.15),
                   xy(-0.47, y + dy + bend * 0.52)], "#FFDA9E", 2.3)
            for dy in (-0.044, 0.015, 0.065)
        ])
        cells.add(VGroup(cell, hairs))
    return cells.rotate(turn, about_point=CANAL_CENTER)


def canal_nerve(turn):
    base = HAIR_CELL_BASE + xy(-0.06, -0.05)
    near_cells = [base, xy(-0.83, -0.90), xy(-0.54, -1.12)]
    anchored = [CANAL_CENTER + rotate_vector(p - CANAL_CENTER, turn) for p in near_cells]
    return route([*anchored, xy(1.42, -1.50), xy(3.11, 0.43), xy(4.42, 1.80)], AMBER, 5)


class S04CanalMechanism(SpokenScene):
    def construct(self):
        hub, loops = brain(), ear_loops()
        self.add(hub, loops, scope_tag(size=28, color=TEXT))
        shell, dots = canal_shell(), canal_fluid(0)
        flap, sensors = cupula(0, 0), hair_cells(0, 0)
        nerve = canal_nerve(0)
        self.at("how do fluid loops")
        self.play(FadeOut(loops), FadeIn(shell, scale=0.78), run_time=0.8)
        self.play(FadeIn(dots), Create(nerve), FadeIn(flap), FadeIn(sensors), run_time=0.82)
        self.play(transmit(nerve, AMBER, 1.55, count=2, spacing=0.80))
        turn = -0.39
        self.at("head starts turning")
        self.play(Transform(shell, canal_shell(turn)),
                  Transform(flap, cupula(0, turn)),
                  Transform(sensors, hair_cells(0, turn)),
                  Transform(nerve, canal_nerve(turn)), run_time=1.67)
        self.at("fluid lags behind")
        self.play(Transform(dots, canal_fluid(0.33)), run_time=1.32)
        flap_label = T("gel-like flap", 32, AMBER).move_to(xy(2.60, 1.62))
        self.at("pushes a gel like flap")
        self.play(Transform(flap, cupula(0.49, turn)), Transform(dots, canal_fluid(0.45)),
                  FadeIn(flap_label), run_time=1.75)
        hair_label = T("hair-like\nprojections", 32, AMBER).move_to(xy(2.38, -2.29))
        self.at("that push bends")
        self.play(Transform(sensors, hair_cells(0.41, turn)),
                  Transform(flap, cupula(0.64, turn)), Transform(dots, canal_fluid(0.52)),
                  run_time=1.35)
        self.at("hair like projections")
        self.play(swap(flap_label, hair_label, 0.90), run_time=0.90)
        bend = hair_cells(0.41, turn)
        self.at("sensory cells")
        self.play(Transform(sensors, bend.set_stroke(AMBER, width=2.1)), run_time=1.40)
        self.at("those bent projections")
        self.play(nerve.animate.set_stroke(AMBER, width=6.5, opacity=0.92), run_time=0.97)
        self.at("change the turning signals")
        self.play(transmit(nerve, AMBER, 3.15, count=5, spacing=0.21))
        self.finish()


class S05PredictBalance(SpokenScene):
    def construct(self):
        ground, figure, hub, tag = predict_world()
        figure.become(body("rest"))
        card = predict_card()
        self.add(ground, figure, hub, tag)
        self.at("now imagine stepping")
        self.play(Transform(figure, body("stride")), run_time=1.84)
        self.at("dim curb at dusk")
        self.play(Transform(figure, body("hover")), run_time=1.89)
        self.at("your shoe is still")
        shoe_outline = figure.shoes[1].copy().set_fill(opacity=0).set_stroke(WHITE, width=6)
        gap = Line(xy(1.26, -2.53), xy(1.26, -2.95), color=TEXT, stroke_width=5)
        stops = VGroup(*[
            Line(xy(1.11, y), xy(1.41, y), color=TEXT, stroke_width=5)
            for y in (-2.53, -2.95)
        ])
        gap_mark = VGroup(gap, stops)
        self.play(Create(shoe_outline), run_time=0.87)
        self.at("above the lower sidewalk")
        pavement_outline = Line(xy(0.74, -3.04), xy(2.36, -3.04), color=TEXT, stroke_width=6)
        self.play(Create(gap_mark), Create(pavement_outline),
                  ground[0].animate.set_fill("#4B657F"), run_time=1.30)
        self.at("which clue can help")
        self.play(FadeIn(card.question), FadeOut(shoe_outline), FadeOut(gap_mark),
                  FadeOut(pavement_outline), ground[0].animate.set_fill(PAVEMENT),
                  run_time=1.23)
        self.at("before you land")
        self.play(FadeIn(card.chips[0], shift=LEFT * 0.43, scale=0.72), run_time=1.11)
        self.at("pressure from landing", lead=0)
        self.play(FadeIn(card.chips[1], shift=LEFT * 0.61, scale=0.72), run_time=1.87)
        self.finish()


class S06PredictPause(NarratedScene):
    def construct(self):
        self.add(predict_world(), predict_card())
        self.wait(4.5)


class S07RevealAndIdea(SpokenScene):
    def construct(self):
        ground, figure, hub, tag = predict_world()
        q, paths = predict_card(), relay_paths()
        sight, landing, ear, limb = (paths[k] for k in ("sight", "pressure", "ear", "limb"))
        self.add(ground, figure, hub, tag, q.question, *q.chips)
        self.at("sight helps you plan")
        option = q.chips[0]
        self.play(option[0].animate.set_fill(VISION, opacity=0.83).set_stroke(VISION),
                  option[1].animate.set_color(BG), option[2].animate.set_color(VISION),
                  Create(sight), run_time=0.65)
        self.play(transmit(sight, VISION, 1.93, count=2))
        pressure = T("landing pressure", 32, TEAL).move_to(xy(4.53, -1.95))
        self.at("pressure under that shoe")
        self.play(FadeOut(q.question), *[FadeOut(o) for o in q.chips], run_time=0.52)
        self.at("once you land")
        self.play(Transform(figure, body("land")), run_time=0.66)
        contact = Dot(landing.get_start(), radius=0.13, color=TEAL)
        self.play(FadeIn(contact, scale=0.5), FadeIn(pressure), Create(landing), run_time=0.41)
        self.play(transmit(landing, TEAL, 0.85, count=2))
        self.at("your brain pairs")
        self.play(FadeOut(pressure), hub[0].animate.set_fill("#697785"), run_time=0.68)
        self.at("with inner ear and")
        self.play(Create(ear), run_time=0.62)
        self.at("limb signals for balance")
        self.play(Create(limb), Transform(figure, body("steady")),
                  transmit(ear, AMBER, 1.72, count=2), run_time=1.72)
        self.at("where sensors sit")
        sources = VGroup(*[
            Dot(path.get_start(), radius=0.115, color=color)
            for path, color in ((sight, VISION), (ear, AMBER), (limb, PURPLE))
        ])
        self.play(LaggedStart(*[FadeIn(d, scale=0.55) for d in sources], lag_ratio=0.65), run_time=1.05)
        self.at("how tightly they pack")
        skin = VGroup(*[Dot(landing.get_start() + xy(dx, dy), radius=0.054, color=TEAL)
                        for dx, dy in ((-0.20, 0.04), (-0.15, 0.13), (0.15, 0.06), (0.21, 0.15))])
        self.play(FadeIn(skin, scale=0.67), run_time=1.05)
        self.at("brain combines signals")
        self.play(*[transmit(p, c, 1.75, count=3, radius=0.078)
                    for p, c in ((sight, VISION), (landing, TEAL), (ear, AMBER), (limb, PURPLE))])
        self.at("help guide movement", lead=0)
        self.play(hub[0].animate.set_fill("#9AA7B7"), run_time=0.72)
        self.finish()


def backpack():
    shell = silhouette(
        [(-5.77, -2.65), (-6.07, -0.96), (-5.80, 0.74), (-4.86, 1.53),
         (-3.26, 1.77), (-1.72, 1.50), (-0.77, 0.62), (-0.60, -1.07),
         (-0.84, -2.61), (-2.02, -2.98), (-4.48, -2.98)],
        fill="#31465E", stroke=EDGE, width=3
    )
    opening = oval(4.78, 2.28, xy(-3.35, 0.26), "#181E2C", EDGE, 3)
    pocket = trace([xy(-5.70, -1.64), xy(-4.60, -1.89), xy(-2.16, -1.89),
                    xy(-0.94, -1.61)], EDGE, 2.4)
    return VGroup(shell, opening, pocket)


def key(center):
    metal = Polygon(
        xy(-0.16, 0.18), xy(1.38, 0.18), xy(1.49, -0.10), xy(1.23, -0.12),
        xy(1.23, -0.40), xy(0.96, -0.40), xy(0.96, -0.23), xy(0.71, -0.23),
        xy(0.71, -0.36), xy(0.48, -0.36), xy(0.48, -0.15), xy(-0.16, -0.15),
        stroke_color="#D0D6E1", stroke_width=3.0, fill_color="#8595AC", fill_opacity=1
    )
    head = oval(0.81, 0.90, xy(-0.42, 0.02), "#8595AC", "#D0D6E1", 3)
    hole = oval(0.29, 0.25, xy(-0.47, 0.02), "#181E2C", "#D0D6E1", 1.8)
    return VGroup(metal, head, hole).shift(center)


def reaching_hand(tip):
    elbow = xy(-5.91, 2.72)
    wrist = tip + xy(-0.78, 0.61)
    palm = oval(0.92, 0.71, wrist + xy(0.24, -0.15)).rotate(-0.72)
    finger = segment(wrist + xy(0.43, -0.27), tip, 0.22)
    return VGroup(segment(elbow, wrist, 0.61), palm, finger)


def skin_patch(center, width, columns, rows):
    tile = RoundedRectangle(width=width, height=width, corner_radius=0.12,
                            color=TEAL, stroke_width=3, fill_color="#224953", fill_opacity=1)
    tile.move_to(center)
    sites = VGroup(*[
        Dot(center + xy(x, y), radius=0.082, color=TEAL)
        for y in np.linspace(-width * 0.36, width * 0.36, rows)
        for x in np.linspace(-width * 0.36, width * 0.36, columns)
    ])
    return VGroup(tile, sites)


def formula_bar():
    return boxed_label(FORMULA, TEAL, size=32, pad=0.26).move_to(xy(0.0, 3.31))


class S08DensityFormula(SpokenScene):
    def construct(self):
        bag, hub = backpack(), brain()
        key_at = xy(-3.24, 0.33)
        metal, hand = key(key_at), reaching_hand(xy(-3.92, 1.45))
        self.add(bag, metal, hand, hub, scope_tag(size=28, color=TEXT))
        self.at("back to the key")
        self.play(Transform(hand, reaching_hand(xy(-2.69, 0.94))), run_time=2.33)
        prop = route([xy(-5.59, 2.48), xy(-3.56, 2.75), xy(0.65, 2.79), xy(4.01, 2.42)], PURPLE)
        self.at("tracks your hand")
        self.play(Create(prop), Transform(hand, reaching_hand(xy(-2.40, 0.51))), run_time=1.25)
        self.play(transmit(prop, PURPLE, 1.05, count=2))
        points = [key_at + xy(0.46, 0.18), key_at + xy(0.79, 0.18), key_at + xy(1.14, 0.18)]
        receptors = VGroup(*[Dot(p, radius=0.078, color=TEAL) for p in points])
        self.at("touch receptors feel edges")
        self.play(LaggedStart(*[FadeIn(d, scale=0.45) for d in receptors], lag_ratio=0.56),
                  run_time=1.07)
        fibers = [route([p, xy(-0.71, 0.34 + i * 0.20), xy(2.35, 0.75 + i * 0.25),
                         xy(4.12, 1.97 + i * 0.15)], TEAL, 2.65) for i, p in enumerate(points)]
        fiber_label = T("touch nerve fibers", 32, TEAL).move_to(xy(2.32, -0.47))
        self.at("nerve fibers are threads")
        self.play(FadeOut(prop), *[Create(p) for p in fibers], run_time=1.00)
        self.at("carrying those touch signals")
        self.play(FadeIn(fiber_label), *[transmit(p, TEAL, 2.1, count=2, radius=0.075) for p in fibers])
        small = skin_patch(xy(0.51, -0.94), 1.38, 3, 3)
        big = skin_patch(xy(4.03, -0.53), 3.68, 4, 4)
        self.at("many fibers can sit")
        self.play(FadeOut(fiber_label), FadeOut(hub), *[FadeOut(p) for p in fibers],
                  FadeIn(small[0]), run_time=0.65)
        self.play(FadeIn(small[1]), FadeIn(big[0], scale=0.68), run_time=0.64)
        self.at("far apart across")
        self.play(LaggedStart(*[FadeIn(d, scale=0.5) for d in big[1]], lag_ratio=0.10),
                  run_time=1.98)
        self.at("fiber density equals")
        formula = formula_bar()
        self.play(FadeOut(small), FadeIn(formula), run_time=0.88)
        self.at("total fibers divided")
        self.play(FadeOut(big[1], target_position=xy(0.49, 2.61), scale=0.56),
                  run_time=1.31)
        self.at("skin area in square")
        self.play(FadeOut(big[0], target_position=xy(2.56, 2.59), scale=0.34),
                  run_time=1.36)
        self.finish()


def density_chart():
    plot = Plot(box=(0.45, 5.97, -1.88, -0.46), xr=(0, 250), yr=(0, 1),
                xticks=[0, 50, 100, 150, 200, 250], xlabel="fibers/cm²",
                color=TEXT, size=28, label_size=28)
    return plot


def density_bar(plot, value, y, color):
    left = plot.pt(0, 0)[0] + 0.045
    width = plot.pt(value, 0)[0] - plot.pt(0, 0)[0]
    return Rectangle(width=width, height=0.41, stroke_width=0, fill_color=color,
                     fill_opacity=1).move_to(xy(left + width / 2, y))


def estimate_tag():
    return scope_tag("computed from model estimates", size=28, color=TEXT)


def young_adult():
    figure = body("palms").shift(xy(-2.53, -0.30))
    figure.torso.set_fill("#4B6E7D")
    for limbs in (figure.legs, figure.arms):
        for limb in limbs:
            for section in limb:
                section.set_fill("#4B6E7D")
    return figure


def calculation_panel():
    return RoundedRectangle(width=7.46, height=5.48, corner_radius=0.23,
                            stroke_width=2.3, stroke_color="#4A637A",
                            fill_color="#1E3044", fill_opacity=1).move_to(xy(2.79, -0.17))


def fraction_bar():
    return Line(xy(0.37, 1.33), xy(3.54, 1.33), color=TEXT, stroke_width=2.5)


def fraction_entry(text, y, size=32):
    entry = boxed_label(text, TEXT, size=size, pad=0.17, stroke=0,
                        fill_opacity=0.20)
    return entry.move_to(xy(1.96, y))


def numeric_result(text):
    badge = boxed_label(text, TEXT, size=34, pad=0.12, fill_opacity=1)
    badge.box.set_fill("#285A65").set_stroke(TEAL, width=2.5)
    return badge.move_to(xy(3.50, 0.025))


def study_pages():
    sheets = VGroup()
    for x in (1.10, 2.76, 4.42):
        page = RoundedRectangle(width=1.16, height=1.46, corner_radius=0.08,
                                stroke_color=EDGE, stroke_width=2.1,
                                fill_color=SKIN, fill_opacity=1).move_to(xy(x, 0.54))
        for y in (-0.28, 0, 0.28):
            row = Line(LEFT * 0.30, RIGHT * 0.30, color=TEXT, stroke_width=2.0)
            page.add(row.move_to(page.get_center() + UP * y))
        sheets.add(page)
    return sheets


class S09WholeBodyMath(SpokenScene):
    def construct(self):
        figure, panel, plot = young_adult(), calculation_panel(), density_chart()
        label = T("typical young adult", 32, TEXT).move_to(xy(-4.18, -3.15))
        assumptions = estimate_tag()
        self.add(formula_bar())
        self.at("researchers combined human")
        sheets = study_pages()
        self.add(figure, panel)
        self.play(LaggedStart(*[FadeIn(page, shift=UP * 0.17) for page in sheets], lag_ratio=0.52),
                  run_time=1.69)
        self.at("into one model")
        self.play(*[page.animate.move_to(xy(2.76 + 0.09 * i, 0.54 + 0.06 * i))
                    for i, page in enumerate(sheets)],
                  FadeIn(assumptions), run_time=1.10)
        self.at("typical young adult")
        self.play(FadeOut(sheets), FadeIn(label), run_time=0.82)
        num = fraction_entry(f"{WHOLE_FIBERS:,} fibers", 1.95)
        den = fraction_entry(f"{WHOLE_AREA:,} cm²", 0.73)
        line = fraction_bar()
        self.at("230 ,000 touch fibers", lead=0)
        self.play(FadeIn(num, shift=RIGHT * 1.48, scale=0.67), run_time=1.48)
        self.at("divide by about")
        self.play(Create(line), run_time=0.70)
        self.at("15 ,000 square", lead=0)
        self.play(FadeIn(den, shift=RIGHT * 1.42, scale=0.61), run_time=0.95)
        self.at("centimeters", lead=0)
        self.play(Create(plot.axes), FadeIn(plot.ticks), FadeIn(plot.tick_labels),
                  FadeIn(plot.xlabel), run_time=0.92)
        bar = density_bar(plot, WHOLE_DENSITY, -1.51, "#4B9399")
        equals = numeric_result(f"≈ {WHOLE_DENSITY} fibers/cm²")
        self.at("that gives about", lead=0.2)
        self.play(FadeIn(equals, scale=0.52), GrowFromEdge(bar, LEFT),
                  figure.torso.animate.set_fill("#528B96"), run_time=0.8)
        self.finish()


def fingertip_closeup():
    """Palm-side view of one hand with a highlight confined to the fingertip pads."""
    palm = silhouette(
        [(-0.58, -0.78), (-0.77, -0.30), (-1.11, -0.03), (-1.14, 0.25),
         (-0.91, 0.32), (-0.60, 0.04), (-0.57, 0.65), (-0.48, 0.99),
         (-0.28, 1.02), (-0.21, 0.75), (-0.14, 1.17), (0.08, 1.20),
         (0.18, 0.80), (0.26, 1.06), (0.48, 1.04), (0.53, 0.56),
         (0.67, 0.74), (0.86, 0.66), (0.81, 0.01), (0.59, -0.46),
         (0.51, -0.81)], fill="#455C72"
    ).shift(xy(5.16, 1.19))
    pads = VGroup(*[
        oval(w, h, xy(5.16 + x, 1.19 + y), TEAL, TEAL, 2)
        for x, y, w, h in ((-1.01, 0.18, 0.23, 0.27), (-0.40, 0.88, 0.22, 0.30),
                           (0.00, 1.06, 0.23, 0.31), (0.39, 0.91, 0.23, 0.29),
                           (0.73, 0.56, 0.22, 0.28))
    ])
    return palm, pads


class S10FingertipMath(SpokenScene):
    def construct(self):
        figure, panel, plot = young_adult(), calculation_panel(), density_chart()
        whole = density_bar(plot, WHOLE_DENSITY, -1.51, "#4B9399")
        fraction = fraction_bar()
        old_num = fraction_entry(f"{WHOLE_FIBERS:,} fibers", 1.95)
        old_den = fraction_entry(f"{WHOLE_AREA:,} cm²", 0.73)
        old_result = numeric_result(f"≈ {WHOLE_DENSITY} fibers/cm²")
        old_label = T("typical young adult", 32, TEXT).move_to(xy(-4.18, -3.15))
        figure.torso.set_fill("#528B96")
        self.add(formula_bar(), estimate_tag(), figure, panel, plot, whole,
                 old_label, fraction, old_num, old_den, old_result)
        self.at("one hand's fingertips")
        tip = figure.tips[1] + xy(-2.53, -0.30)
        points = VGroup(*[Dot(tip + xy(dx, dy), radius=0.067, color=TEAL)
                          for dx, dy in ((-0.12, -0.08), (-0.03, -0.03), (0.05, 0.03), (0.02, 0.13))])
        glow = Circle(radius=0.31, color=TEAL, stroke_width=3.0).move_to(tip)
        tip_label = T("fingertips of one hand", 30, TEAL).move_to(xy(-4.07, -3.15))
        self.play(FadeOut(old_num), FadeOut(old_den), FadeOut(old_result),
                  swap(old_label, tip_label, 0.81), FadeIn(points, scale=0.4),
                  figure.torso.animate.set_fill("#4B6E7D"), Create(glow), run_time=0.86)
        whole_label = T("whole body", 28, TEXT).move_to(xy(2.00, -1.51))
        self.at("divide an estimated")
        self.play(FadeIn(whole_label), run_time=0.48)
        num = fraction_entry(f"{TIP_FIBERS:,} fibers", 1.95)
        inset, pads = fingertip_closeup()
        self.at("5 ,061 fibers", lead=0)
        self.play(FadeIn(num, shift=RIGHT * 0.77, scale=0.57), FadeIn(inset, scale=0.52),
                  run_time=1.55)
        den = fraction_entry(f"{TIP_AREA:,} cm²", 0.73)
        self.at("21 square centimeters", lead=0)
        self.play(FadeIn(den, shift=RIGHT * 0.74, scale=0.56),
                  LaggedStart(*[FadeIn(pad, scale=0.51) for pad in pads], lag_ratio=0.57),
                  run_time=2.43)
        result = numeric_result(f"≈ {TIP_DENSITY} fibers/cm²")
        tip_bar = density_bar(plot, TIP_DENSITY, -0.76, TEAL)
        self.at("that's about", lead=0.2)
        self.play(FadeIn(result, scale=0.58), GrowFromEdge(tip_bar, LEFT), run_time=0.85)

        num_name = T("fingertip density", 30, TEAL).move_to(xy(1.96, 1.95))
        den_name = T("whole-body average", 30, TEXT).move_to(xy(1.96, 0.73))
        self.at("compare densities")
        self.play(swap(num, num_name, 0.90), swap(den, den_name, 0.90),
                  FadeOut(result), FadeOut(inset), FadeOut(pads), run_time=0.90)
        self.at("dividing 241", lead=0)
        self.play(swap(num_name, fraction_entry(str(TIP_DENSITY), 1.95, size=48), 1.37),
                  tip_bar.animate.set_fill("#74D6DC"), run_time=1.37)
        self.at("whole body average", lead=0)
        self.play(swap(den_name, fraction_entry(str(WHOLE_DENSITY), 0.73, size=48), 1.52),
                  whole.animate.set_fill(TEAL), run_time=1.52)
        ratio = round(TIP_DENSITY / WHOLE_DENSITY)
        comparison = T(f"about {ratio}× as dense", 37, TEAL).move_to(xy(3.50, -0.035))
        # The bracket spans the difference between the two bars on the same data scale.
        bracket_y = -1.19
        start, end = plot.pt(WHOLE_DENSITY, 0)[0] + 0.045, plot.pt(TIP_DENSITY, 0)[0] + 0.045
        bracket = VGroup(
            Line(xy(start, bracket_y), xy(end, bracket_y), color=TEAL, stroke_width=2.5),
            Line(xy(start, bracket_y - 0.09), xy(start, bracket_y + 0.09), color=TEAL, stroke_width=2.5),
            Line(xy(end, bracket_y - 0.09), xy(end, bracket_y + 0.09), color=TEAL, stroke_width=2.5)
        )
        self.at("that's about", lead=0.2, nth=1)
        self.play(FadeIn(comparison), Create(bracket), run_time=0.6)
        self.finish()


def face_and_palms():
    face = oval(1.12, 1.35, xy(-1.60, 2.22), TEAL, TEAL, 3).set_fill(opacity=0.69)
    lips = oval(0.39, 0.12, xy(-1.61, 1.97), TEAL, TEAL, 2.8)
    palms = [
        oval(0.36, 0.28, xy(x, 0.86), TEAL, TEAL, 2.5).rotate(angle)
        for x, angle in ((-3.68, -0.35), (0.47, 0.35))
    ]
    return VGroup(*palms, VGroup(face, lips))


def handoff_icons():
    table = RoundedRectangle(width=2.25, height=1.60, corner_radius=0.11, color=EDGE,
                             stroke_width=3, fill_color=PAVEMENT, fill_opacity=1).move_to(xy(1.41, -1.88))
    grid = VGroup(
        *[Line(xy(0.33, y), xy(2.49, y), color=EDGE, stroke_width=2.4) for y in (-2.15, -1.63)],
        *[Line(xy(x, -2.64), xy(x, -1.12), color=EDGE, stroke_width=2.4) for x in (1.06, 1.77)]
    )
    watch = Circle(radius=0.68, color=EDGE, stroke_width=3,
                   fill_color=PAVEMENT, fill_opacity=1).move_to(xy(4.34, -1.85))
    crown = RoundedRectangle(width=0.34, height=0.20, corner_radius=0.04,
                             color=EDGE, stroke_width=2.6).move_to(xy(4.34, -1.04))
    hands = VGroup(Line(xy(4.34, -1.85), xy(4.34, -1.44), color=TEXT, stroke_width=2.7),
                   Line(xy(4.34, -1.85), xy(4.62, -1.96), color=TEXT, stroke_width=2.7))
    return VGroup(table, grid), VGroup(watch, crown, hands)


class S11ReturnHandoff(SpokenScene):
    def construct(self):
        figure, hub = body("palms"), brain()
        graph = density_chart()
        old_view = VGroup(calculation_panel(), graph,
                          density_bar(graph, TIP_DENSITY, -0.76, TEAL),
                          density_bar(graph, WHOLE_DENSITY, -1.51, "#4B9399"))
        old_figure = young_adult()
        self.add(old_view, old_figure)
        self.at("about a third")
        self.play(FadeOut(old_view), Transform(old_figure, figure), FadeIn(hub), run_time=0.96)
        badge = boxed_label("about 1/3 of fibers", TEAL, size=38, fill_opacity=0.38).move_to(xy(3.38, -1.46))
        self.play(FadeIn(badge), run_time=0.61)
        areas = face_and_palms()
        self.at("palm sides of both hands")
        self.play(LaggedStart(*[FadeIn(p, scale=0.62) for p in areas[:2]], lag_ratio=0.67),
                  run_time=1.25)
        self.at("and the face")
        self.play(FadeIn(areas[2], scale=0.76), run_time=1.01)
        self.at("remember these are model estimates")
        model = boxed_label("model estimates", TEAL, size=32).move_to(xy(3.58, -1.46))
        pages = study_pages()
        pages.scale(0.76).move_to(xy(3.03, -0.27))
        self.play(swap(badge, model, run_time=1.12),
                  LaggedStart(*[FadeIn(sheet, shift=UP * 0.31) for sheet in pages], lag_ratio=0.59),
                  run_time=1.29)
        self.at("not single person counts")
        self.play(*[page.animate.move_to(xy(3.03 + 0.13 * i, -0.18 + 0.055 * i))
                    for i, page in enumerate(pages)], run_time=1.38)
        p_touch = route([xy(0.60, 0.89), xy(1.40, 1.20), xy(3.05, 1.41), xy(4.24, 1.85)], TEAL)
        p_foot = route([xy(-1.08, -2.36), xy(-0.02, -1.90), xy(2.73, -0.26), xy(4.18, 1.74)], TEAL)
        p_ear = relay_paths()["ear"]
        p_limb = route([xy(-0.24, 0.49), xy(1.35, 0.63), xy(3.02, 0.89), xy(4.25, 1.91)], PURPLE)
        tag = scope_tag(size=28, color=TEXT)
        self.at("your brain puts")
        self.play(LaggedStart(Create(p_touch), Create(p_foot), lag_ratio=0.40),
                  FadeIn(tag), FadeOut(pages), FadeOut(model), run_time=0.93)
        self.at("those touch signals together")
        self.play(transmit(p_touch, TEAL, 1.20, count=2), transmit(p_foot, TEAL, 1.20, count=2))
        self.at("with internal cues")
        self.play(LaggedStart(Create(p_ear), Create(p_limb), lag_ratio=0.45),
                  FadeOut(areas), run_time=1.08)
        self.at("to guide you")
        self.play(transmit(p_ear, AMBER, 1.49, count=2), transmit(p_limb, PURPLE, 1.49, count=2))
        table, watch = handoff_icons()
        self.at("next compare more regions")
        self.play(FadeOut(*[p_touch, p_foot, p_ear, p_limb]), FadeIn(table[0]), Create(table[1]),
                  run_time=1.33)
        self.at("plan a fair balance test")
        self.play(FadeIn(watch[0]), Create(watch[1]), Create(watch[2]), run_time=1.36)
        self.finish()


class S12End(EndCard):
    LINE = "Internal sensors, dense fiber packing, and combined signals guide movement."
