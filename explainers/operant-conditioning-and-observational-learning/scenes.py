"""Operant conditioning in a demonstration room with one bench and observation screen."""

from bp_parts import *

# TEAL: actions. GOLD: rewards and readiness. RED: unpleasant consequences.
# BLUE: response records. PURPLE (#A888E0): observed or remembered actions, reserved
# for that concept. GREY and TEXT: equipment and neutral annotation.
PURPLE = "#A888E0"
WALL = "#1B202B"
SCREEN = "#101823"
BENCH = "#353D4A"
EDGE = "#566272"
CASING = "#3C485A"
PAPER = "#CBD4DE"
DOG = "#B48563"
DOG_LIGHT = "#E1B990"
DOG_DARK = "#825A49"
QUESTION = "Can pressing shorten lockout?"


def p(x, y):
    return np.array([x, y, 0.0])


def rounded(x, y, w, h, fill, edge=EDGE, radius=0.16, stroke=3):
    return RoundedRectangle(
        width=w, height=h, corner_radius=radius, stroke_color=edge,
        stroke_width=stroke, fill_color=fill, fill_opacity=1,
    ).move_to(p(x, y))


def segment(x0, y0, x1, y1, color, width=4):
    return Line(p(x0, y0), p(x1, y1), color=color, stroke_width=width)


def room():
    wall = rounded(0, 0.05, 13.05, 7.13, WALL, WALL, radius=0.24, stroke=0)
    bench = Polygon(
        p(-6.48, -1.79), p(6.48, -1.79), p(6.48, -3.49), p(-6.48, -3.49),
        stroke_width=0, fill_color=BENCH, fill_opacity=1,
    )
    screen = rounded(2.92, 0.46, 6.88, 5.40, SCREEN, EDGE, radius=0.20, stroke=4)
    return VGroup(wall, bench, screen)


def heading(text, color=TEXT, size=39, y=2.53):
    return fit_text(text, max_w=6.21, size=size, min_size=28, color=color, max_lines=2,
                    weight=BOLD).move_to(p(2.92, y))


def schematic():
    return scope_tag(size=28, color=TEXT).move_to(p(5.12, -1.86))


def tray():
    lip = rounded(-3.54, -2.60, 2.52, 0.64, WALL, GOLD, radius=0.19)
    well = rounded(-3.54, -2.54, 2.09, 0.29, BG, EDGE, radius=0.10, stroke=2)
    return VGroup(lip, well)


def treat():
    return VGroup(
        Ellipse(width=0.35, height=0.23, color=GOLD, fill_opacity=1, stroke_width=2),
        segment(-0.079, 0.018, 0.067, 0.042, "#806424", 2.2),
    )


def token():
    rim = Dot(radius=0.24, color=GOLD)
    face = Circle(radius=0.152, color="#806424", stroke_width=3)
    return VGroup(rim, face)


def dose():
    return VGroup(
        Circle(radius=0.24, color=GOLD, fill_color=GOLD, fill_opacity=0.22, stroke_width=3),
        segment(-0.105, 0, 0.105, 0, GOLD, 4),
        segment(0, -0.105, 0, 0.105, GOLD, 4),
    )


def drop(scene, item, start=(-3.54, -1.40), end=(-3.54, -2.53), duration=0.48):
    item.move_to(p(*start))
    scene.add(item)
    scene.play(item.animate.move_to(p(*end)), run_time=duration, rate_func=rate_functions.ease_in_quad)
    return item


LEVER_PIVOT = p(-2.18, 0.12)


def lever(fraction=0):
    angle = interpolate(PI / 2, -0.92, fraction)
    end = LEVER_PIVOT + 1.33 * p(np.cos(angle), np.sin(angle))
    arm = Line(LEVER_PIVOT, end, color=TEAL, stroke_width=18)
    return VGroup(arm, Dot(end, radius=0.24, color=TEAL), Dot(LEVER_PIVOT, radius=0.14, color=TEXT))


def reel_faces(travel=0.0):
    cards = VGroup()
    for i, x in enumerate((-4.60, -3.65, -2.70)):
        phase = abs(np.sin(travel * PI * (1.0 + 0.32 * i) + 0.64 * i))
        face = rounded(x, 1.89, 0.78, 0.90, interpolate_color(ManimColor(PAPER), ManimColor(EDGE), phase),
                       EDGE, radius=0.10)
        y = 1.69 + 0.40 * phase
        marker = VGroup(segment(x - 0.23, y - 0.09, x + 0.23, y - 0.09, SCREEN, 6),
                        segment(x - 0.23, y + 0.09, x + 0.23, y + 0.09, SCREEN, 6))
        cards.add(VGroup(face, marker))
    return cards


def slot(fraction=0):
    body = rounded(-3.65, 0.37, 3.64, 5.18, CASING, GREY, radius=0.26, stroke=4)
    hood = rounded(-3.65, 1.89, 3.06, 1.29, SCREEN, EDGE, radius=0.18)
    chute = rounded(-3.54, -1.80, 1.42, 0.34, BG, EDGE, radius=0.10)
    inset = rounded(-3.65, -0.33, 2.84, 1.47, BENCH, EDGE, radius=0.15)
    return VGroup(body, hood, reel_faces(), inset, chute), lever(fraction)


def roll_reels(reels, count=1):
    return UpdateFromAlphaFunc(reels, lambda m, a: m.become(reel_faces(a * count)))


def pull(scene, arm, reels, duration=0.84):
    lower = Transform(arm, lever(1), run_time=0.45 * duration)
    upper = Transform(arm, lever(), run_time=0.55 * duration)
    scene.play(Succession(lower, upper), roll_reels(reels, 1.7), run_time=duration)

def ellipse(x, y, w, h, color):
    return Ellipse(width=w, height=h, color=color, fill_opacity=1, stroke_width=0).move_to(p(x, y))


def dog(pose="stand", x=-4.58):
    """Side-on dog rig. The pose changes the weight, gaze and reach of the same dog."""
    seated = pose == "sit"
    raised = pose in ("look", "touch", "press")
    hip_y = -1.31 if seated else -0.46
    head_y = -0.08 if seated else 0.66 if raised else 0.28
    if pose == "press":
        head_y = 0.36
    tail = CubicBezier(p(-0.82, hip_y), p(-1.62, hip_y + 0.10), p(-1.53, 0.66), p(-1.29, 0.85))
    tail.set_stroke(DOG_DARK, 21)
    haunch = ellipse(-0.61, -1.44 if seated else -1.12, 1.05, 1.13 if seated else 1.91, DOG_DARK)
    back_foot = ellipse(-0.56, -1.96, 0.87, 0.29, DOG_LIGHT)
    body = ellipse(-0.07, hip_y + 0.03, 2.17, 1.31, DOG).rotate(0.42 if seated else 0.08)
    chest = ellipse(0.49, -0.67, 0.89, 1.32, DOG_LIGHT).rotate(-0.25)
    leg = rounded(0.42, -1.37, 0.29, 1.20, DOG_DARK, DOG_DARK, radius=0.13, stroke=0)
    foot = ellipse(0.49, -1.97, 0.55, 0.26, DOG_LIGHT)
    face = ellipse(0.61, head_y, 1.40, 1.31, DOG_LIGHT).rotate(0.14)
    snout = ellipse(1.12, head_y - 0.14, 0.84, 0.52, DOG_LIGHT)
    ear = ellipse(0.18, head_y + 0.17, 0.48, 0.93, DOG_DARK).rotate(-0.27)
    nose = ellipse(1.48, head_y - 0.09, 0.28, 0.26, SCREEN)
    eye = Dot(p(0.89 if raised else 0.79, head_y + 0.16), radius=0.067, color=SCREEN)
    if pose in ("touch", "press"):
        end = p(1.98, 0.10 if pose == "touch" else -0.11)
        leg_points = [p(0.58, -0.67), p(1.02, -0.47), end]
    else:
        end = p(0.92, -1.96)
        leg_points = [p(0.68, -0.61), p(0.79, -1.21), end]
    reaching_leg = VMobject(stroke_color=DOG, stroke_width=17).set_points_as_corners(leg_points)
    paw = ellipse(*end[:2], 0.46, 0.24, TEAL if pose in ("touch", "press") else DOG_LIGHT)
    return VGroup(tail, haunch, back_foot, body, chest, leg, foot, face, snout, ear, nose, eye,
                  reaching_leg, paw).shift(RIGHT * x)


def bell(pressed=False):
    dome = AnnularSector(
        inner_radius=0, outer_radius=0.77, angle=PI, start_angle=0,
        fill_color=GREY, fill_opacity=1, stroke_width=0,
    ).shift(p(-1.77, -1.03))
    lip = rounded(-1.77, -1.04, 1.68, 0.17, GREY, TEXT, radius=0.07, stroke=2)
    base = rounded(-1.77, -1.28, 1.84, 0.32, SCREEN, EDGE, radius=0.12)
    stem = rounded(-1.77, -0.20 if pressed else -0.08, 0.30, 0.29, TEAL, TEAL,
                   radius=0.11, stroke=0)
    hinge = p(-1.77, -0.52)
    clapper = VGroup(Line(hinge, p(-1.77, -0.88), color=WALL, stroke_width=6),
                     Dot(p(-1.77, -0.90), radius=0.105, color=WALL))
    if pressed:
        clapper.rotate(1.12, about_point=hinge)
    return VGroup(dome, lip, base, stem, clapper)


def ring_bell(scene, animal, chime, duration=0.48):
    scene.play(Transform(animal, dog("press", -3.99)), Transform(chime, bell(True)),
               run_time=duration)
    wave = VGroup(*[Arc(radius=r, start_angle=0.25, angle=0.91, arc_center=p(-1.76, -0.28),
                       stroke_width=4, color=TEAL) for r in (0.61, 0.91)])
    scene.play(Create(wave), run_time=0.23)
    scene.play(FadeOut(wave), Transform(chime, bell()), run_time=0.24)


def training(pose="stand", x=-4.58):
    return room(), dog(pose, x), bell(), tray()


def pen_and_paper():
    paper = rounded(-3.56, -0.11, 3.10, 3.69, PAPER, GREY, radius=0.13)
    pen = VGroup(segment(0, 0, 0.71, 1.29, TEAL, 17),
                 Polygon(p(0, 0), p(0.07, 0.35), p(0.24, 0.20),
                         fill_opacity=1, color=SCREEN, stroke_width=0))
    pen.shift(p(-4.5, 0.85))
    return paper, pen


def praise_bubble():
    face = rounded(-3.55, 2.42, 2.61, 0.80, GOLD, GOLD, radius=0.18, stroke=0)
    tip = Polygon(p(-4.28, 2.10), p(-3.94, 2.10), p(-4.28, 1.80),
                  color=GOLD, fill_opacity=1, stroke_width=0)
    return VGroup(tip, face, T("Praise", 32, SCREEN, weight=BOLD).move_to(face))


def aspirin():
    pill = rounded(-3.54, -0.08, 2.05, 0.89, PAPER, TEXT, radius=0.44)
    score = segment(-3.54, -0.42, -3.54, 0.26, EDGE, 3)
    return VGroup(pill, score).rotate(-0.30)


def headache():
    ring = Circle(radius=0.68, stroke_color=RED, stroke_width=4, fill_color=RED,
                  fill_opacity=0.12).move_to(p(-3.54, 1.63))
    bolt = Polygon(p(-3.51, 2.11), p(-3.85, 1.57), p(-3.58, 1.57),
                   p(-3.72, 1.17), p(-3.23, 1.77), p(-3.50, 1.77),
                   color=RED, stroke_width=0, fill_opacity=1)
    return VGroup(ring, bolt)


def phone():
    body = rounded(-3.54, 0.76, 1.46, 2.47, GOLD, GOLD, radius=0.24)
    glass = rounded(-3.54, 0.77, 1.22, 2.17, SCREEN, SCREEN, radius=0.17)
    return VGroup(body, glass, segment(-3.74, -0.12, -3.34, -0.12, GOLD, 3))


def doorstep():
    frame = rounded(-3.50, 0.37, 2.32, 3.88, EDGE, GREY, radius=0.12)
    door = rounded(-3.50, 0.37, 1.97, 3.62, CASING, EDGE, radius=0.07)
    sill = rounded(-3.50, -1.68, 2.80, 0.28, EDGE, GREY, radius=0.08)
    step = ellipse(-4.95, -1.62, 0.46, 0.76, TEAL).rotate(-0.39)
    return VGroup(frame, door, sill, step)


def track():
    oval = rounded(-3.59, -0.03, 4.29, 3.50, CASING, GREY, radius=1.42, stroke=4)
    inner = rounded(-3.59, -0.03, 2.94, 2.16, WALL, GREY, radius=1.01)
    start = segment(-3.62, -1.11, -3.62, -1.78, TEXT, 4)
    marker = Dot(p(-4.17, -1.44), radius=0.17, color=TEAL)
    extra = RoundedRectangle(width=3.60, height=2.82, corner_radius=1.24,
                             stroke_color=RED, stroke_width=8).move_to(oval)
    return VGroup(oval, inner, start, marker), extra


SPARSE = (-0.12, 1.02, 2.67, 4.16, 5.68)
DENSE = (-0.12, 0.43, 0.98, 1.47, 2.10, 2.68, 3.25, 3.80, 4.37, 5.02, 5.68)
BASELINE = (-0.12, 0.77, 1.71, 2.67, 3.68, 4.75, 5.68)


def tick_row(xs, y=0.05, color=BLUE, payouts=()):
    ticks = VGroup(*[segment(x, y - 0.36, x, y + 0.36, color, 7) for x in xs])
    rewards = VGroup(*[Dot(p(xs[i], y + 0.71), color=GOLD, radius=0.12) for i in payouts])
    return VGroup(segment(-0.25, y - 0.45, 5.97, y - 0.45, EDGE, 3), ticks, rewards)


def more_or_less(text, xs, y=0.05, color=BLUE):
    return VGroup(T(text, 32, TEXT).move_to(p(2.92, y + 0.80)), tick_row(xs, y, color))


def draw_ticks(scene, row, duration):
    scene.play(Create(row[0]), run_time=0.20)
    scene.play(LaggedStart(*[GrowFromCenter(tick) for tick in row[1]], lag_ratio=0.62),
               run_time=duration)
    scene.add(row)


def clock_face(fraction=0, x=-3.61, y=1.50, radius=1.08):
    center = p(x, y)
    rim = Circle(radius=radius, color=GREY, fill_color=SCREEN, fill_opacity=1, stroke_width=4).move_to(center)
    marks = VGroup(*[Line(center + r * radius * p(np.sin(a), np.cos(a)),
                          center + 0.86 * radius * p(np.sin(a), np.cos(a)),
                          color=TEXT, stroke_width=3)
                     for a, r in zip(np.linspace(0, TAU, 12, endpoint=False), [0.72, 0.77, 0.77] * 4)])
    a = fraction * TAU
    hand = Line(center, center + 0.72 * radius * p(np.sin(a), np.cos(a)), color=GOLD, stroke_width=7)
    elapsed = Sector(radius=0.83 * radius, start_angle=PI / 2, angle=-max(a, 0.0001),
                     fill_color=GOLD, fill_opacity=0.56, stroke_width=0).shift(center)
    return VGroup(rim, marks, hand, Dot(center, radius=0.08, color=GOLD), elapsed)


def shutter(opened=False):
    case = rounded(-3.54, -1.44, 1.87, 0.58, BG, EDGE, radius=0.12)
    if opened:
        slats = VGroup(*[segment(-4.28, -1.62 + 0.08 * j, -2.80, -1.62 + 0.08 * j, GOLD, 3)
                         for j in range(2)])
    else:
        slats = VGroup(*[segment(-4.27, -1.65 + 0.084 * j, -2.81, -1.65 + 0.084 * j, GREY, 3)
                         for j in range(6)])
    return VGroup(case, slats)


def button(fraction=0):
    surround = Circle(radius=0.54, color=EDGE, fill_color=SCREEN, fill_opacity=1,
                      stroke_width=5).move_to(p(-3.61, -0.36))
    plunger = Dot(p(-3.61, -0.36), color=TEAL, radius=interpolate(0.36, 0.24, fraction))
    return VGroup(surround, plunger)


def pump(fraction=0):
    body = slot()[0][0]
    return body, clock_face(fraction), button(), shutter()


def envelope():
    rect = rounded(0, 0, 0.58, 0.39, GOLD, GOLD, radius=0.06, stroke=0)
    return VGroup(rect, segment(-0.26, 0.155, 0, -0.015, SCREEN, 2),
                  segment(0, -0.015, 0.26, 0.155, SCREEN, 2))


def inbox():
    body = slot()[0][0]
    bezel = rounded(-3.65, 0.89, 2.98, 3.68, SCREEN, EDGE, radius=0.15)
    pocket = rounded(-3.54, -1.44, 1.87, 0.58, WALL, EDGE, radius=0.12)
    return VGroup(body, bezel, pocket)


# Schematic response times implementing the lesson's schedule patterns. Each
# response adds exactly one to the cumulative record. A payout marks the
# qualifying response, with no claim about a measured rate or a device setting.
GRAPH_END = 12.0
FR = tuple(cycle + t for cycle in (0, 3.12, 6.24, 9.36) for t in (0.36, 0.76, 1.16, 1.56))
VR = tuple(0.34 + 0.65 * i for i in range(18))
FI = tuple(cycle + t for cycle in (0, 6) for t in (2.42, 3.58, 4.42, 5.02, 5.45, 6))
VI = tuple(0.60 + 1.12 * i for i in range(11))
REPLY_READY = (1.40, 5.23, 7.77, 10.38)
DRY = (0.31, 0.94, 1.58, 2.37, 3.22, 4.17, 5.20, 6.43, 8.08, 10.36)


def ratio_rewards(events, counts):
    return tuple(events[i - 1] for i in np.cumsum(counts) if i <= len(events))


def interval_rewards(events, availability):
    return tuple(next(t for t in events if t >= ready) for ready in availability)


def schedule_plot():
    plot = Plot(box=(-0.06, 5.88, -1.13, 1.58), xr=(0, GRAPH_END), yr=(0, 18.8),
                xlabel="Time", label_size=28, color=TEXT)
    vertical_label = T("Total responses", 28, TEXT).move_to(p(0.94, 1.94))
    plot.add(vertical_label)
    return plot


def cumulative_points(plot, events, stop):
    points = [plot.pt(0, 0)]
    count = 0
    for time in events:
        if time > stop:
            break
        points.extend((plot.pt(time, count), plot.pt(time, count + 1)))
        count += 1
    points.append(plot.pt(stop, count))
    return points


def cumulative(plot, events, stop=GRAPH_END, opacity=1):
    return VMobject(stroke_color=BLUE, stroke_width=5.5, stroke_opacity=opacity).set_points_as_corners(
        cumulative_points(plot, events, stop)
    )


def reward_marks(plot, events, payouts):
    return VGroup(*[Dot(plot.pt(t, events.index(t) + 1), radius=0.095, color=GOLD) for t in payouts])


def progress_for(time, events, span):
    return max((max(0.0, 1.0 - abs(time - event) / span) for event in events), default=0)


def watch_record(scene, plot, events, payouts, duration, arm=None, reels=None,
                 face=None, press=None, gate=None, replies=()):
    """Build the step trace while the same clock drives its pen, responses and rewards."""
    clock = ValueTracker(0)
    line = cumulative(plot, events, 0)
    pen = plot.dot(clock.get_value, lambda: sum(t <= clock.get_value() for t in events),
                   color=BLUE, ring=TEXT, radius=0.112)
    marks = reward_marks(plot, events, payouts)
    line.add_updater(lambda m: m.set_points_as_corners(cumulative_points(plot, events, clock.get_value())))
    for mark, payout in zip(marks, payouts):
        mark.set_opacity(0)
        mark.add_updater(lambda m, payout=payout: m.set_opacity(float(clock.get_value() >= payout)))
    if arm is not None:
        arm.add_updater(lambda m: m.become(lever(progress_for(clock.get_value(), events, 0.29))))
    if reels is not None:
        reels.add_updater(lambda m: m.become(reel_faces(
            sum(np.clip((clock.get_value() - t) / 0.47, 0, 1) for t in events) * 1.16)))
    if face is not None:
        face.add_updater(lambda m: m.become(clock_face((clock.get_value() % 6) / 6)))
    if gate is not None:
        gate.add_updater(lambda m: m.become(shutter(any(
            payout - 0.12 <= clock.get_value() <= payout + 0.38 for payout in payouts))))
    if press is not None:
        press.add_updater(lambda m: m.become(button(progress_for(clock.get_value(), events, 0.32))))

    item = envelope() if replies else token().scale(0.68) if arm is not None else dose().scale(0.76)
    item.set_opacity(0)

    def deliver(mob):
        time = clock.get_value()
        for available, payout in zip(replies or payouts, payouts):
            if available <= time <= payout + 0.53:
                fall = np.clip((time - payout) / 0.28, 0, 1)
                mob.move_to(p(-3.54, interpolate(-1.32, -2.52, fall)))
                mob.set_opacity(1)
                return
        mob.set_opacity(0)

    item.add_updater(deliver)
    scene.add(line, pen, marks, item)
    scene.play(clock.animate.set_value(GRAPH_END), run_time=duration, rate_func=linear)
    for mob in (line, marks, item, arm, reels, press, gate, face, pen):
        if mob is not None:
            mob.clear_updaters(recursive=True)
    scene.remove(item, pen)
    return VGroup(line, marks)


class S00Hook(SpokenScene):
    def construct(self):
        cabinet, arm = slot(0.53)
        dish = tray()
        self.add(room(), cabinet, arm, dish)
        self.at("why keep pulling")
        hook = heading("Why keep pulling?", GOLD, size=44, y=0.61)
        self.play(Transform(arm, lever(1)), FadeIn(hook), run_time=0.46)
        self.play(Transform(arm, lever()), roll_reels(cabinet[2], 1.85), run_time=0.78)
        self.at("slot machine handle")
        pull(self, arm, cabinet[2], 1.53)
        self.at("nothing drops into")
        self.play(FadeOut(hook), dish[0].animate.set_stroke(GOLD, width=6), run_time=0.62)
        self.play(dish[0].animate.set_stroke(GOLD, width=3), run_time=0.50)
        self.at("someone pulls again")
        self.play(Transform(arm, lever(1)), run_time=0.74)
        self.at("right after an action")
        self.play(Transform(arm, lever(0.27)), roll_reels(cabinet[2], 1.85), run_time=1.10)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Operant Conditioning and Observational Learning"
    TITLE = "Operant Conditioning and Reinforcement Schedules"

    def construct(self):
        cabinet, arm = slot(0.27)
        cabinet[2].become(reel_faces(1.85))
        self.add(room(), cabinet, arm, tray())
        title = T(self.TITLE.replace(" and ", "\nand ").replace(" Schedules", "\nSchedules"), 40, TEXT, font=TITLE_FONT, line_spacing=0.85)
        title.move_to(p(2.92, 0.62))
        rule = segment(1.92, -0.87, 3.92, -0.87, GOLD)
        self.play(Transform(arm, lever()), FadeIn(title), GrowFromCenter(rule), run_time=0.72)
        self.wait(1.28)


class S02MoreOrLess(SpokenScene):
    def construct(self):
        def demo_dog(pose="stand"):
            return dog(pose).scale(1.14, about_point=p(-4.40, -2.06))

        animal, dish = demo_dog(), tray()
        self.add(room(), animal, dish)
        self.at("a dog sits")
        self.play(Transform(animal, demo_dog("sit")), run_time=0.68)
        self.at("a treat drops")
        food = drop(self, treat())
        tag = schematic()
        row = tick_row(BASELINE)
        self.at("changing a voluntary action")
        self.play(FadeIn(tag), Create(row[0]), GrowFromCenter(row[1][0]),
                  Transform(animal, demo_dog()), FadeOut(food), run_time=0.92)
        self.at("because of what follows")
        self.play(Transform(animal, demo_dog("sit")), GrowFromCenter(row[1][1]), run_time=0.73)
        operant = heading("Operant conditioning")
        self.at("operant conditioning")
        self.play(FadeIn(operant), LaggedStart(*[GrowFromCenter(t) for t in row[1][2:]], lag_ratio=0.62),
                  run_time=1.48)
        self.add(row)
        self.at("reinforcement makes")
        rein = heading("Reinforcement")
        self.play(swap(operant, rein, 0.50), FadeOut(row), run_time=0.50)
        dense = more_or_less("More frequent", DENSE)
        self.play(FadeIn(dense[0]), run_time=0.35)
        draw_ticks(self, dense[1], 2.06)
        self.at("punishment makes")
        punish = heading("Punishment")
        self.play(swap(rein, punish, 0.50), FadeOut(dense), run_time=0.50)
        sparse = more_or_less("Less frequent", SPARSE)
        self.play(FadeIn(sparse[0]), run_time=0.35)
        draw_ticks(self, sparse[1], 1.82)
        self.at("the dog's later behavior")
        overview = VGroup(more_or_less("More frequent", DENSE, y=0.78),
                          more_or_less("Less frequent", SPARSE, y=-0.98))
        self.play(FadeOut(punish), FadeOut(sparse), run_time=0.42)
        self.play(LaggedStart(FadeIn(overview[0], shift=LEFT * 0.25),
                              FadeIn(overview[1], shift=LEFT * 0.25), lag_ratio=0.36),
                  run_time=1.40)
        self.finish()


class S03AddingAndRemoving(SpokenScene):
    def construct(self):
        paper, pen = pen_and_paper()
        self.add(room(), paper, pen)
        yes, no = heading("Positive  ·  Added"), heading("Negative  ·  Removed")
        bubble = praise_bubble()
        self.at("positive means")
        stroke = segment(-4.51, 0.80, -2.66, 0.80, TEAL, 6)
        self.play(Create(stroke), pen.animate.shift(RIGHT * 1.81 + UP * 0.03), run_time=0.85)
        self.at("something is added")
        self.play(FadeIn(bubble, shift=DOWN * 0.23), run_time=0.58)
        self.play(FadeIn(yes), run_time=0.44)
        self.at("negative means")
        self.play(FadeOut(bubble, shift=LEFT * 0.97), run_time=0.68)
        self.play(swap(yes, no, 0.64))
        self.at("neither means")
        neutral = heading("Not good or bad", size=34, y=1.55)
        self.play(FadeIn(neutral), run_time=0.46)
        self.at("praise that makes")
        self.play(FadeOut(neutral), FadeOut(no), FadeIn(bubble, shift=DOWN * 0.21), run_time=0.48)
        self.at("writing more frequent", lead=0.03)
        positive = heading("Positive reinforcement")
        lines = VGroup(*[segment(-4.52, y, -2.67, y, TEAL, 6) for y in (0.29, -0.14, -0.57, -1.00)])
        self.play(FadeIn(positive, run_time=0.40),
                  LaggedStart(*[Create(line) for line in lines], lag_ratio=0.58, run_time=1.46))
        self.at("when ending a headache", lead=0.50)
        pill, ache = aspirin(), headache()
        self.play(FadeOut(VGroup(paper, pen, stroke, lines, bubble), shift=LEFT * 1.15),
                  FadeOut(positive), FadeIn(pill, shift=LEFT * 0.86), run_time=0.52)
        self.play(FadeIn(ache), run_time=0.35)
        self.at("ending a headache", lead=0)
        self.play(FadeOut(ache, shift=LEFT * 2.35), run_time=1.02)
        self.at("aspirin use")
        row = tick_row(DENSE, color=TEAL)
        self.play(FadeIn(schematic()), run_time=0.28)
        draw_ticks(self, row, 1.37)
        self.at("negative reinforcement")
        self.play(FadeIn(heading("Negative reinforcement")), run_time=0.64)
        self.finish()


class S04Punishment(SpokenScene):
    def construct(self):
        lane, lap = track()
        record = tick_row(BASELINE)
        tag = schematic()
        self.add(room(), lane)
        self.at("the same add or remove")
        key = heading("Added or removed")
        self.play(FadeIn(key), run_time=0.58)
        self.at("actions become less frequent")
        self.play(FadeIn(tag), lane[3].animate.shift(RIGHT * 0.92), run_time=0.62)
        draw_ticks(self, record, 1.38)
        self.at("extra laps")
        positive = heading("Positive punishment")
        self.play(Create(lap), swap(key, positive, 0.48), run_time=0.48)
        self.play(MoveAlongPath(lane[3], lap), run_time=0.67)
        self.at("reduce false starts")
        self.play(Transform(record, tick_row(SPARSE)), run_time=0.68)
        self.at("losing phone privileges", lead=1.25)
        front, mobile = doorstep(), phone()
        self.play(FadeOut(VGroup(lane, lap)), FadeOut(record), FadeIn(front), run_time=0.59)
        self.play(FadeOut(positive), FadeIn(mobile), run_time=0.46)
        self.at("phone privileges", lead=0)
        self.play(FadeOut(mobile, shift=LEFT * 2.35), run_time=1.24)
        starts = tick_row(BASELINE)
        self.at("late returns less frequent")
        draw_ticks(self, starts, 0.50)
        self.play(Transform(starts, tick_row(SPARSE)), run_time=1.30)
        self.at("that is negative")
        self.play(FadeIn(heading("Negative punishment")), run_time=0.65)
        self.finish()


class S04aSameRemoval(NarratedScene):
    def construct(self):
        front, mobile = doorstep(), phone()
        first = heading("Negative punishment")
        second = heading("Negative reinforcement")
        row = tick_row(SPARSE)
        self.add(room(), front, first, row, schematic())
        self.play(FadeIn(mobile, shift=RIGHT * 2.35), Transform(row, tick_row(BASELINE)), run_time=1.36)
        self.wait(0.31)
        self.play(FadeOut(mobile, shift=LEFT * 2.35), Transform(row, tick_row(SPARSE)), run_time=1.52)
        self.wait(0.74)
        pill, ache = aspirin(), headache()
        self.play(FadeOut(front), FadeOut(first), FadeOut(row), run_time=0.38)
        row = tick_row(BASELINE)
        self.play(FadeIn(pill), FadeIn(ache), FadeIn(second), FadeIn(row), run_time=0.48)
        self.play(FadeOut(ache, shift=LEFT * 2.35), run_time=1.17)
        self.play(Transform(row, tick_row(DENSE)), run_time=1.29)
        self.finish()


class S05Shaping(SpokenScene):
    def construct(self):
        stage, animal, chime, dish = training()
        self.add(stage, animal, dish)
        self.at("what if the action")
        self.play(FadeIn(chime), run_time=1.12)
        self.at("with shaping")
        title = heading("Shaping")
        self.play(FadeIn(title), run_time=0.60)
        rule = caption("Reward closer steps", 32, GOLD, y=0.52).move_to(p(2.92, 0.52))
        self.at("reward steps")
        self.play(FadeIn(rule, shift=RIGHT * 0.25), run_time=0.63)
        self.at("looking at a bell")
        self.play(Transform(animal, dog("look")), run_time=0.59)
        step = heading("Look", TEAL, y=-0.55)
        self.play(FadeIn(step), run_time=0.25)
        food = drop(self, treat(), duration=0.48)
        self.at("switch to rewarding only")
        self.play(FadeOut(food), FadeOut(rule), run_time=0.34)
        self.at("a step closer")
        approach = heading("Approach", TEAL, y=-0.55)
        self.play(Transform(animal, dog("look", -3.99)), swap(step, approach, 0.40), run_time=0.52)
        food = drop(self, treat(), duration=0.31)
        self.at("a touch")
        touch = heading("Touch", TEAL, y=-0.55)
        self.play(Transform(animal, dog("touch", -3.99)), FadeOut(food),
                  swap(approach, touch, 0.38), run_time=0.42)
        food = drop(self, treat(), duration=0.32)
        self.at("press that rings it")
        press = heading("Press", TEAL, y=-0.55)
        self.play(FadeOut(food), swap(touch, press, 0.34), run_time=0.35)
        ring_bell(self, animal, chime, 0.34)
        drop(self, treat(), duration=0.37)
        self.finish()


class S05aRaiseCriterion(NarratedScene):
    def construct(self):
        stage, animal, chime, dish = training("press", -3.99)
        goal = heading("Shaping")
        press = heading("Press", TEAL, y=-0.55)
        touch = heading("Touch", TEAL, y=-0.55)
        final = heading("Reward only a press", GOLD, size=32, y=0.59)
        food = treat().move_to(p(-3.54, -2.53))
        self.add(stage, animal, chime, dish, goal, press, food)
        self.play(Transform(animal, dog("look", -3.99)), FadeOut(food, shift=UP * 0.90),
                  FadeIn(final), run_time=1.04)
        self.play(Transform(animal, dog("touch", -3.99)), swap(press, touch, 0.53), run_time=1.17)
        self.wait(1.25)
        self.play(Transform(animal, dog("look", -3.99)), FadeOut(touch), run_time=0.73)
        self.wait(0.43)
        self.play(FadeIn(press), run_time=0.31)
        ring_bell(self, animal, chime, 0.93)
        drop(self, treat(), end=(-3.92, -2.53), duration=0.75)
        self.finish()


class S06RewardRules(SpokenScene):
    def construct(self):
        stage, animal, chime, dish = training("press", -3.99)
        food = treat().move_to(p(-3.92, -2.53))
        self.add(stage, animal, chime, dish, food)
        self.at("food naturally meets")
        self.play(food.animate.scale(3.25).move_to(p(2.92, 0.15)), run_time=1.58)
        primary = heading("Primary reinforcer")
        self.at("primary reinforcer")
        self.play(FadeIn(primary), run_time=0.64)
        self.at("pairing a token")
        self.play(FadeOut(primary), food.animate.scale(1 / 3.25).move_to(p(-3.82, -2.53)),
                  Transform(animal, dog("look", -3.99)), run_time=0.45)
        disk = drop(self, token().scale(0.73), start=(-3.25, -1.26), end=(-3.25, -2.53), duration=0.43)
        self.play(FadeOut(disk), FadeOut(food), run_time=0.21)
        food = drop(self, treat(), end=(-3.82, -2.53), duration=0.32)
        disk = drop(self, token().scale(0.73), start=(-3.25, -1.26), end=(-3.25, -2.53), duration=0.32)
        self.play(FadeOut(food), disk.animate.scale(3.50).move_to(p(2.92, 0.15)), run_time=0.45)
        self.at("secondary reinforcer")
        secondary = heading("Secondary reinforcer")
        self.play(FadeIn(secondary), run_time=0.60)
        self.at("consequences change")
        self.play(FadeOut(secondary), FadeOut(disk), run_time=0.56)
        row = tick_row(BASELINE)
        draw_ticks(self, row, 1.26)
        self.at("rule for rewards")
        self.play(FadeOut(row), Transform(animal, dog("touch", -3.99)), run_time=0.57)
        ring_bell(self, animal, chime, 0.52)
        paid = drop(self, treat(), duration=0.57)
        self.at("reinforcement schedule")
        self.play(FadeIn(heading("Reinforcement schedule")), run_time=0.65)
        self.play(FadeOut(paid), run_time=0.42)
        self.finish()


def pull_replay(scene, arm, row, duration, payouts, reels):
    scene.play(Create(row[0]), run_time=0.20)
    payout_counter = iter(row[2])
    for i, mark in enumerate(row[1]):
        scene.play(Transform(arm, lever(1)), GrowFromCenter(mark), run_time=duration * 0.40)
        if i in payouts:
            reward = token().scale(0.74).move_to(p(-3.54, -1.43))
            scene.play(GrowFromCenter(next(payout_counter)),
                       reward.animate.move_to(p(-3.54, -2.53)),
                       Transform(arm, lever()), roll_reels(reels), run_time=duration * 0.60)
            scene.remove(reward)
        else:
            scene.play(Transform(arm, lever()), roll_reels(reels), run_time=duration * 0.60)
    scene.add(row)


class S07Counts(SpokenScene):
    def construct(self):
        stage, animal, chime, dish = training("press", -3.99)
        cabinet, arm = slot()
        self.add(stage, animal, chime, dish)
        self.at("continuous reinforcement")
        self.play(FadeOut(animal), FadeOut(chime), run_time=0.29)
        self.play(FadeIn(cabinet), GrowFromCenter(arm), run_time=0.45)
        tag = schematic()
        continuous = heading("Continuous reinforcement")
        four = (0.45, 2.01, 3.83, 5.35)
        all_payouts = (0, 1, 2, 3)
        all_pulls = tick_row(four, color=TEAL, payouts=all_payouts)
        self.play(FadeIn(continuous), FadeIn(tag), run_time=0.40)
        pull_replay(self, arm, all_pulls, 0.52, all_payouts, cabinet[2])
        self.at("partial reinforcement")
        partial = heading("Partial reinforcement")
        some_payouts = (0, 3)
        some_pulls = tick_row(four, color=TEAL, payouts=some_payouts)
        self.play(swap(continuous, partial, 0.53), FadeOut(all_pulls), run_time=0.53)
        pull_replay(self, arm, some_pulls, 0.52, some_payouts, cabinet[2])
        self.at("a ratio schedule")
        count = heading("Ratio counts responses")
        self.play(swap(partial, count, 0.50), run_time=0.50)
        self.play(FadeOut(some_pulls), run_time=0.38)
        plot = schedule_plot()
        self.play(FadeIn(plot), run_time=0.62)
        self.at("a fixed ratio")
        fixed = heading("Fixed ratio")
        self.play(swap(count, fixed, 0.47), run_time=0.47)
        fr_payouts = ratio_rewards(FR, (4, 4, 4, 4))
        fixed_record = watch_record(self, plot, FR, fr_payouts, 6.85, arm=arm, reels=cabinet[2])
        self.at("variable ratio")
        variable = heading("Variable ratio")
        self.play(swap(fixed, variable, 0.53), FadeOut(fixed_record), run_time=0.53)
        vr_payouts = ratio_rewards(VR, (3, 6, 2, 5))
        watch_record(self, plot, VR, vr_payouts, 7.35, arm=arm, reels=cabinet[2])
        self.finish()


class S07aCountTraces(NarratedScene):
    def construct(self):
        cabinet, arm = slot()
        plot = schedule_plot()
        fixed, variable = heading("Fixed ratio"), heading("Variable ratio")
        self.add(room(), cabinet, arm, tray(), plot, fixed, schematic())
        record = watch_record(self, plot, FR, ratio_rewards(FR, (4, 4, 4, 4)), 3.73, arm=arm, reels=cabinet[2])
        self.play(swap(fixed, variable, 0.45), FadeOut(record), run_time=0.45)
        watch_record(self, plot, VR, ratio_rewards(VR, (3, 6, 2, 5)), 3.90, arm=arm, reels=cabinet[2])
        self.finish()


def prediction_card():
    card = question_card(QUESTION, y=0.64, size=35, color=TEXT, max_w=5.74)
    card.move_to(p(2.92, 0.64))
    card.question.set_z_index(1)
    card.panel = rounded(2.92, 0.64, 6.13, 1.55, "#6D5927", GOLD)
    card.add_to_back(card.panel)
    return card


PREDICT_CLOCK = 0.68


def question_world():
    return VGroup(room(), *pump(PREDICT_CLOCK), tray(), heading("Interval schedule"), schematic())


class S08Predict(SpokenScene):
    def construct(self):
        cabinet, arm = slot()
        self.add(room(), cabinet, arm, tray())
        title = heading("Interval schedule")
        _, face, press, gate = pump()
        self.at("an interval schedule")
        self.play(FadeOut(cabinet[1:]), FadeIn(face), run_time=0.72)
        self.play(FadeIn(title), run_time=0.58)
        self.at("picture a pain pump")
        self.play(FadeOut(arm, shift=LEFT * 0.65), FadeIn(press), run_time=0.74)
        self.play(FadeIn(gate), FadeIn(schematic()), run_time=0.52)
        self.at("after each dose")
        time = ValueTracker(0)
        face.add_updater(lambda m: m.become(clock_face(time.get_value())))
        self.play(time.animate.set_value(0.35), run_time=2.57, rate_func=linear)
        self.at("can a burst")
        question = prediction_card()
        self.play(FadeIn(question.question), time.animate.set_value(0.46), run_time=0.66)
        self.play(Succession(Transform(press, button(1), run_time=0.21),
                             Transform(press, button(), run_time=0.26)),
                  time.animate.set_value(0.53), run_time=0.47)
        self.at("the next dose sooner", lead=0)
        self.play(Succession(Transform(press, button(1), run_time=0.27),
                             Transform(press, button(), run_time=0.38)),
                  time.animate.set_value(0.57), run_time=0.65)
        self.play(FadeIn(question.panel), time.animate.set_value(PREDICT_CLOCK),
                  run_time=self.narration_s + 0.37 - self.elapsed(), rate_func=linear)
        self.add(question)
        face.clear_updaters()
        self.finish()


class S09PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(question_world(), prediction_card())
        self.wait(float(os.environ["KX_DURATION"]))


class S10Time(SpokenScene):
    def construct(self):
        body, face, press, gate = pump(PREDICT_CLOCK)
        q, title, tag = prediction_card(), heading("Interval schedule"), schematic()
        dish = tray()
        self.add(room(), body, face, press, gate, dish, title, tag, q)
        self.at("now")
        answer = heading("No", GOLD, size=77, y=0.65)
        self.play(swap(q, answer, 0.32), FadeOut(title), run_time=0.32)
        turn = ValueTracker(PREDICT_CLOCK)
        face.add_updater(lambda m: m.become(clock_face(turn.get_value())))
        early_presses = Succession(
            Transform(press, button(1), run_time=0.30),
            Transform(press, button(), run_time=0.36),
            Wait(0.61),
            Transform(press, button(1), run_time=0.30),
            Transform(press, button(), run_time=0.36),
            Wait(1.07),
        )
        # The clock completes the wait at its own rate. Neither press opens the shutter.
        self.play(turn.animate.set_value(1), early_presses, run_time=3.0, rate_func=linear)
        face.clear_updaters()
        self.at("fixed weight")
        self.play(FadeOut(answer), FadeIn(title), Transform(gate, shutter(True)), run_time=0.34)
        self.play(Transform(press, button(1)), run_time=0.26)
        paid = drop(self, dose(), duration=0.45)
        self.play(Transform(press, button()), Transform(gate, shutter()), run_time=0.36)
        self.at("that's a fixed interval")
        fixed = heading("Fixed interval")
        self.play(swap(title, fixed, 0.50), FadeOut(paid), run_time=0.50)
        plot = schedule_plot()
        self.play(FadeIn(plot), run_time=0.67)
        self.at("pressing typically pauses")
        fixed_line = watch_record(self, plot, FI, interval_rewards(FI, (6, 12)), 4.47, face=face, press=press, gate=gate)
        self.at("in a variable interval")
        variable = heading("Variable interval")
        inbox_parts = inbox()
        self.play(FadeOut(fixed_line), FadeOut(press), FadeOut(gate), FadeOut(face),
                  swap(fixed, variable, 0.58), run_time=0.58)
        self.play(FadeIn(inbox_parts[1:]), run_time=0.50)
        self.at("the weight changes")
        center = p(-3.61, 0.97)
        ready_clock = clock_face(0, x=center[0], y=center[1], radius=0.79)
        self.play(FadeIn(ready_clock), run_time=0.32)
        self.play(Rotate(ready_clock[2], angle=-3.72, about_point=center), run_time=0.82)
        self.play(FadeOut(ready_clock), run_time=0.31)
        self.at("checking for unpredictable")
        check = button()
        self.play(FadeIn(check), run_time=0.43)
        watch_record(self, plot, VI, interval_rewards(VI, REPLY_READY), 4.34,
                     replies=REPLY_READY, press=check)
        self.finish()


class S10aTimeTraces(NarratedScene):
    def construct(self):
        body, face, press, gate = pump()
        plot = schedule_plot()
        fixed, variable = heading("Fixed interval"), heading("Variable interval")
        self.add(room(), body, face, press, gate, tray(), plot, fixed, schematic())
        record = watch_record(self, plot, FI, interval_rewards(FI, (6, 12)), 3.69, face=face, press=press, gate=gate)
        self.play(FadeOut(record), FadeOut(press), FadeOut(gate), FadeIn(inbox()[1:]),
                  swap(fixed, variable, 0.45), run_time=0.45)
        face.set_z_index(2)
        watch_record(self, plot, VI, interval_rewards(VI, REPLY_READY), 4.06,
                     face=face, replies=REPLY_READY)
        self.finish()


class S11Return(SpokenScene):
    def construct(self):
        cabinet, arm = slot()
        box = inbox()
        dish = tray()
        self.add(room(), box, dish)
        self.at("when rewards stop")
        self.play(FadeOut(box[1:]), FadeIn(cabinet[1:]), FadeIn(arm), run_time=0.82)
        history = heading("Rewards stop")
        self.play(FadeIn(history), FadeIn(schematic()), run_time=0.41)
        self.at("responding fades")
        xs = tuple(np.linspace(0.05, 5.73, 10))
        dry = tick_row(xs[:6], color=TEAL)
        draw_ticks(self, dry, 1.32)
        self.at("that's extinction")
        extinction = heading("Extinction")
        self.play(swap(history, extinction, 0.52), run_time=0.52)
        self.play(Transform(dry, tick_row(xs[::2], color=TEAL)), run_time=0.86)
        self.at("empty pulls already")
        before = heading("While rewards were available", size=35)
        uneven = tick_row(xs[::2] + (5.73,), color=TEAL, payouts=(0, 2, 5))
        self.play(FadeOut(dry), swap(extinction, before, 0.43), run_time=0.43)
        pull_replay(self, arm, uneven, 0.38, (0, 2, 5), cabinet[2])
        self.at("the dry spell")
        stopped = heading("After rewards stop")
        after = tick_row(xs, color=TEAL)
        self.play(swap(before, stopped, 0.48), FadeOut(uneven), run_time=0.48)
        self.play(FadeIn(after, shift=LEFT * 0.35), run_time=0.61)
        pull(self, arm, cabinet[2], duration=1.00)
        self.at("under the old rule")
        hint = caption("A pull could still pay", 34, GOLD, y=-0.93).move_to(p(2.92, -0.93))
        self.play(FadeIn(hint), run_time=0.57)
        self.at("the next pull")
        pull(self, arm, cabinet[2], duration=1.20)
        self.play(FadeOut(hint), FadeOut(after), run_time=0.55)
        self.at("actions rewarded only sometimes")
        plot = schedule_plot()
        persistence = heading("Responding persists longer", size=35)
        self.play(FadeIn(plot), swap(stopped, persistence, 0.49), run_time=0.49)
        watch_record(self, plot, DRY, (), 4.54, arm=arm, reels=cabinet[2])
        self.finish()


class S12End(EndCard):
    LINE = "What follows an action, and when, shapes how often it happens."
