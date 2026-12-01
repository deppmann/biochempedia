"""When the Body Pushes Back, chapter one of Homeostasis in Action.

Gold: usual range. Red: heat or another disturbance. Blue: sensor signals.
Yellow: control-center commands. Teal: effectors and responses. White: current value.
"""
from bp_parts import *  # noqa: F403
from bp_style import EndCard
from layout_check import Checker


SKIN = "#CD957A"
CLOTH = "#485D73"
PANTS = "#35465D"
GRAPH = "#303847"
PAPER = "#FFFFFF"
GAUGE_X = 3.72
TRACK_X = 2.46
HOT = 1.52
BAND_BOTTOM, BAND_TOP = -0.85, 0.20
BAND_MID = (BAND_BOTTOM + BAND_TOP) / 2
PREDICT = "No evaporation: fast return or higher?"
WARM_SKIN = "#6D4751"
COOLED_SKIN = "#5D6874"
PREDICT_SKIN = "#A78189"
PREDICT_CARD = dict(y=3.33, color=GOLD, size=38, max_w=11.4)


def point(x, y):
    return np.array([x, y, 0.0])


def panel(width, height, center, fill=GRAPH, edge="#6C788B", radius=0.22):
    return RoundedRectangle(width=width, height=height, corner_radius=radius,
                            stroke_color=edge, stroke_width=2.4,
                            fill_color=fill, fill_opacity=1).move_to(center)


def arrow(start, end, color, width=5, tip=0.23):
    return Arrow(start, end, buff=0, color=color, stroke_width=width,
                 tip_length=tip, max_tip_length_to_length_ratio=0.45,
                 max_stroke_width_to_length_ratio=18)


def silhouette(points, color, edge=None):
    return Polygon(*[point(x, y) for x, y in points], color=edge or color,
                   stroke_width=2.0, fill_color=color, fill_opacity=1)


def capsule(start, end, width, color):
    start, end = np.array(start), np.array(end)
    vector = end - start
    return RoundedRectangle(width=np.linalg.norm(vector) + width, height=width,
                            corner_radius=width / 2, stroke_width=0,
                            fill_color=color, fill_opacity=1
                            ).rotate(np.arctan2(vector[1], vector[0])).move_to((start + end) / 2)


def heart_shape(height=0.99):
    heart = ParametricFunction(
        lambda t: point(16 * np.sin(t)**3,
                        13 * np.cos(t) - 5 * np.cos(2*t) - 2 * np.cos(3*t) - np.cos(4*t)),
        t_range=(0, TAU, TAU / 80), stroke_color=RED, stroke_width=2.8,
    )
    heart.set_fill(RED, opacity=0.92).set_height(height).move_to(ORIGIN)
    return heart


def person():
    """The same body, posture and landmarks wherever the complete body is carried."""
    x = -4.45
    neck = capsule(point(x, 1.57), point(x, 1.9), 0.48, SKIN)
    head = RoundedRectangle(width=1.22, height=1.32, corner_radius=0.54,
                            stroke_color=SKIN, stroke_width=3,
                            fill_color=SKIN, fill_opacity=1).move_to(point(x, 2.13))
    hair = ArcBetweenPoints(point(x - .54, 2.29), point(x + .48, 2.50), angle=-1.9)
    hair.set_stroke("#594347", 11)
    face = VGroup(Dot(point(x + .23, 2.17), radius=.045, color=BG),
                  ArcBetweenPoints(point(x + .18, 1.92), point(x + .44, 1.94), angle=.45)
                  .set_stroke("#714C45", 2.4))
    shirt = silhouette([(x-.68, 1.47), (x-.32, 1.62), (x+.37, 1.62),
                        (x+.7, 1.34), (x+.53, -.37), (x-.55, -.37)], CLOTH, "#71839A")
    arms = VGroup(
        capsule(point(x-.65, 1.20), point(x-1.03, .30), .34, CLOTH),
        capsule(point(x-1.03, .32), point(x-.90, -.38), .29, SKIN),
        capsule(point(x+.60, 1.20), point(x+.98, .35), .34, CLOTH),
        capsule(point(x+.98, .35), point(x+1.06, -.40), .29, SKIN),
    )
    legs = VGroup(
        capsule(point(x-.28, -.42), point(x-.47, -1.89), .48, PANTS),
        capsule(point(x+.28, -.42), point(x+.53, -1.89), .48, "#495B71"),
        capsule(point(x-.47, -2.04), point(x-.15, -2.04), .29, "#8290A1"),
        capsule(point(x+.53, -2.04), point(x+.86, -2.04), .29, "#8290A1"),
    )
    heart = heart_shape().move_to(point(x+.18, .80))
    body = VGroup(legs, neck, arms, shirt, head, hair, face, heart)
    body.arms, body.heart = arms, heart
    return body


def heartbeat(heart, hz=1.55):
    """Contract the heart in place. The recovery plot controls its beat frequency."""
    resting = heart.copy()
    phase = 0.0

    def beat(mob, dt):
        nonlocal phase
        frequency = hz() if callable(hz) else hz
        phase = (phase + dt * frequency) % 1
        contraction = np.sin(PI * min(phase * 1.7, 1)) ** 2
        mob.become(resting.copy().scale(1 + .23 * contraction))
        mob.set_fill(interpolate_color(ManimColor(RED), ManimColor("#FFE2D9"), contraction),
                     opacity=.92)

    heart.add_updater(beat)


def stairs(raised=False):
    top = -1.72 if raised else -2.21
    blocks = VGroup()
    for x, width, height in ((-6.40,.70,.33),(-5.69,.72,.67),(-4.29,2.08,1.05)):
        blocks.add(Rectangle(width=width, height=height, stroke_color="#8192A6",
                             stroke_width=2.8, fill_color=PANTS, fill_opacity=1)
                   .move_to(point(x, top - 1.05 + height/2)))
    return blocks


def band_shape(width, bottom, top, x):
    return Rectangle(width=width, height=top-bottom, stroke_color=GOLD,
                     stroke_width=2, fill_color="#74602F", fill_opacity=1
                     ).move_to(point(x, (bottom + top)/2))


def marker_at(x, y, color=PAPER, opacity=1, width=1.82):
    return capsule(point(x-width/2+.14, y), point(x+width/2-.14, y), .28, color
                   ).set_opacity(opacity)


def gauge_column(rail, marker):
    x = rail.get_x()
    bottom, top = rail.get_bottom()[1], marker.get_y()
    return Rectangle(width=1.53, height=max(.04, top-bottom), stroke_width=0,
                     fill_color="#8397AF", fill_opacity=.78).move_to(point(x,(top+bottom)/2))


def track_column(meter):
    meter.column.add_updater(lambda m: m.become(gauge_column(meter.rail, meter.marker)))


def gauge(value=HOT, wide=False, width=None, variable=None):
    """Vertical value chamber. The wide view preserves the same vertical scale and range."""
    x = .46 if wide else GAUGE_X
    w = width if width is not None else (6.85 if wide else 5.10)
    track_x = x if wide else TRACK_X
    base = panel(w, 5.80, point(x, -.12))
    band = band_shape(w-.45, BAND_BOTTOM, BAND_TOP, x)
    rail = capsule(point(track_x, -2.52), point(track_x, 1.96), .065, "#A1AABD")
    marker = marker_at(track_x, value)
    column = gauge_column(rail, marker)
    picture = VGroup(base, band, column, rail, marker)
    picture.base, picture.band, picture.column, picture.rail, picture.marker = base, band, column, rail, marker
    if variable:
        picture.add(T(variable, 32, TEXT, weight=BOLD).move_to(point(x, 2.30)))
    return picture


def range_label(wide=False):
    if wide:
        return T("stable range", 25, GOLD, weight=BOLD).move_to(point(2.54, BAND_MID))
    return T("stable range", 30, GOLD, weight=BOLD).move_to(point(4.69, -1.26))


def world(value=HOT, variable=None, steps=False):
    body = person()
    meter = gauge(value, variable=variable)
    picture = VGroup(body, meter)
    picture.body, picture.meter = body, meter
    if steps:
        picture.stairs = stairs()
        picture.add_to_back(picture.stairs)
    return picture


def return_path():
    """Directional arrow in the value chamber, from the high value toward its range."""
    return CubicBezier(point(4.10, 1.55), point(5.82, 1.57),
                       point(5.87, .30), point(5.26, -.35)
                       ).set_stroke(TEAL, width=8)


def warmer_path():
    return CubicBezier(point(5.26,-.35), point(3.53,-.76),
                       point(3.35,1.53), point(4.10,1.55)).set_stroke(RED, width=10)


def warmer_tip():
    return arrow(point(3.77,1.47), point(4.10,1.55), RED, width=8, tip=.23)


def unfinished_return():
    path = return_path()
    partial = path.copy().pointwise_become_partial(path, 0, .62)
    return partial


def return_tip():
    return arrow(point(5.50, -.07), point(5.26, -.35), TEAL, width=7, tip=.23)


def sun(height=.99):
    disc = Circle(radius=.34, stroke_width=0, fill_color=RED, fill_opacity=1)
    rays = VGroup(*[Line(point(.44*np.cos(a), .44*np.sin(a)), point(.60*np.cos(a), .60*np.sin(a)),
                         color=RED, stroke_width=5) for a in np.linspace(0, TAU, 8, endpoint=False)])
    return VGroup(disc, rays).set_height(height)


def snow(height=.99):
    axes = VGroup()
    for angle in (0, PI/3, 2*PI/3):
        spoke = VGroup(Line(LEFT*.53, RIGHT*.53),
                       Line(point(.32, 0), point(.49, .16)), Line(point(.32, 0), point(.49, -.16)),
                       Line(point(-.32, 0), point(-.49, .16)), Line(point(-.32, 0), point(-.49, -.16)))
        axes.add(spoke.rotate(angle))
    return axes.set_stroke(TEXT, width=4).set_height(height)


def droplet(height=.35, color=TEAL):
    drop = VMobject(stroke_color=color, stroke_width=2, fill_color=color, fill_opacity=1)
    drop.set_points([
        point(0,.72), point(-.22,.33), point(-.53,.01), point(-.53,-.26),
        point(-.53,-.26), point(-.53,-.91), point(.53,-.91), point(.53,-.26),
        point(.53,-.26), point(.53,.01), point(.22,.33), point(0,.72),
    ])
    return drop.set_height(height).move_to(ORIGIN)


def gland_icon():
    coil = ParametricFunction(
        lambda t: point((.09 + .036*t)*np.cos(t), (.09 + .036*t)*np.sin(t)),
        t_range=(0, 2*TAU, .14),
    ).set_stroke(TEAL, width=5)
    neck = VMobject(stroke_color=TEAL, stroke_width=5).set_points_smoothly(
        [coil.get_end(), point(.46, .28), point(.23, .38), point(.23, .84)])
    return VGroup(coil, neck)


def skin_inset(active=True):
    """An enlarged skin section with the same pore and gland in every temperature beat."""
    tissue = panel(2.97, 1.55, point(-.66, -1.34), fill=WARM_SKIN, edge=SKIN)
    surface = Line(point(-1.98, -.65), point(.66, -.65), color=SKIN, stroke_width=8)
    gland = gland_icon().set_height(1.13).move_to(point(-.66, -1.23))
    if not active:
        gland.set_stroke("#C1A9AF")
    pore = gland[1].get_end()
    drop_positions = [pore + point(dx, dy) for dx, dy in ((-.52, .24), (.03, .35), (.53, .23))]
    drops = VGroup(*[droplet(h).move_to(p) for h, p in zip((.38, .53, .35), drop_positions)])
    skin = VGroup(tissue, surface, gland)
    skin.gland, skin.drops, skin.pore = gland, drops, pore
    return skin


def heat_field():
    return VGroup(*[arrow(point(x, y), point(x+.78, y-.21), RED,
                          width=6, tip=.25) for x, y in ((-6.46, 1.46), (-6.65, .62), (-6.38, -.20))])


def heat_at_skin():
    return VGroup(*[arrow(point(x, .07), point(x, 1.16), RED, width=13, tip=.35)
                    for x in (-1.61, -.70, .25)])


def sensor_points():
    return VGroup(*[Dot(p, radius=.235, color=BLUE, stroke_color=PAPER, stroke_width=2.2)
                    for p in (point(-3.40, -.18), point(-4.65, 2.24))])


def center_block():
    return panel(.48, .43, point(-4.10, 2.33), fill="#877437", edge=YELLOW, radius=.08)


def compare_icons():
    box = panel(2.75, 1.38, point(-.65, 1.33), fill="#353137", edge=YELLOW)
    reference = band_shape(.96, 1.06, 1.31, -.06)
    sensed = marker_at(-1.22, 1.63, width=.74)
    scale = Line(point(-1.22, .89), point(-1.22, 1.76), color="#797A84", stroke_width=3)
    return VGroup(box, scale, reference, sensed)


def prediction_paths(opacity=.43):
    plot = Plot(box=(TRACK_X, 5.15, BAND_TOP, HOT), xr=(0, 1), yr=(0, 1))

    def approach(t, remaining):
        return remaining + (1 - remaining) * (np.exp(-2.8*t) - np.exp(-2.8)) / (1 - np.exp(-2.8))

    fast = plot.curve(lambda t: approach(t, 0), color=PAPER, width=9, opacity=opacity)
    slow = plot.curve(lambda t: approach(t, .78), color=PAPER, width=9, opacity=opacity)
    return VGroup(fast, slow)


def warm_air():
    return RoundedRectangle(width=2.84, height=1.45, corner_radius=.25,
                            stroke_width=0, fill_color=RED, fill_opacity=.32
                            ).move_to(point(-.68,.52))


def prediction_backdrop():
    picture = world(variable="temperature")
    skin = skin_inset()
    heat = heat_at_skin()
    paths = prediction_paths()
    label = range_label()
    skin[0].set_fill(PREDICT_SKIN)
    schematic = scope_tag(size=28, color=TEXT)
    air = warm_air()
    group = VGroup(picture, air, skin, skin.drops, heat, paths, label, schematic)
    group.world, group.air, group.skin, group.heat, group.paths = picture, air, skin, heat, paths
    return group


def vapor(p):
    return VMobject(stroke_color=TEAL, stroke_width=6).set_points_smoothly(
        [p+point(0,-.16), p+point(-.08,-.05), p+point(.08,.08), p+point(.02,.19)])


class S00Hook(SpokenScene):
    def construct(self):
        picture = world(variable="heart rate")
        steps = stairs(raised=True)
        self.add(steps, picture, scope_tag(size=28, color=TEXT))
        self.at("why does your heart")
        heartbeat(picture.body.heart)
        self.play(steps.animate.shift(DOWN*.26), run_time=1.8, rate_func=linear)
        self.at("stop climbing")
        self.play(steps.animate.shift(DOWN*.23), run_time=1.45)
        self.at("your muscles relax")
        self.play(picture.body.arms[3].animate.rotate(-.19, about_point=point(-3.47,.35)),
                  run_time=1.0, rate_func=there_and_back)
        self.at("heartbeat stays fast")
        self.wait(1.2)
        self.at("marker sits above")
        self.play(picture.meter.column.animate.set_fill("#BDD0E4"),
                  rate_func=there_and_back, run_time=2.15)
        self.at("something must move")
        self.play(Create(unfinished_return()),
                  picture.meter.band.animate(rate_func=there_and_back).set_fill("#B9974F"),
                  run_time=3.2)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Homeostasis in Action"
    TITLE = "When the Body Pushes Back"

    def construct(self):
        picture = world(variable="heart rate", steps=True)
        self.add(picture, unfinished_return(), scope_tag(size=28, color=TEXT))
        heartbeat(picture.body.heart)
        title = T(self.TITLE, 46, TEXT, font=TITLE_FONT).move_to(point(-.45, 3.39))
        self.play(FadeIn(title), run_time=.30)
        self.wait(1.33)
        self.play(FadeOut(title), run_time=.33)


class S02Range(SpokenScene):
    def construct(self):
        picture = world(variable="heart rate", steps=True)
        ghost = unfinished_return()
        wide = gauge(HOT, wide=True, width=6.20)
        self.add(picture, ghost, scope_tag(size=28, color=TEXT))
        self.at("that shaded band")
        self.play(FadeOut(picture.meter[-1]), FadeOut(ghost), run_time=.30)
        parts = ("base", "band", "column", "rail", "marker")
        self.play(*(ReplacementTransform(getattr(picture.meter, part), getattr(wide, part)) for part in parts),
                  FadeOut(picture.body), FadeOut(picture.stairs), run_time=.83)
        track_column(wide)
        label = range_label(wide=True)
        self.play(Transform(wide.band, band_shape(6.40, -.99, .34, .46)),
                  Transform(wide.base, gauge(wide=True).base),
                  Succession(Wait(.45), FadeIn(label, run_time=.30)), run_time=.75)
        target = VGroup(Circle(radius=.215), Circle(radius=.105), Dot(radius=.043))
        target.set_stroke(GOLD, width=3).move_to(point(.46, BAND_MID))
        strike = VGroup(Line(UL*.19, DR*.19), Line(DL*.19, UR*.19))
        strike.set_stroke(PAPER, width=5).move_to(target)
        self.at("single target")
        self.play(Create(target), run_time=.53)
        self.play(Create(strike), run_time=.44)
        self.play(FadeOut(target), FadeOut(strike), run_time=.76)
        self.at("inside it")
        self.play(wide.marker.animate.set_y(-.64), run_time=1.22)
        self.play(wide.marker.animate.set_y(.08), run_time=1.45)
        self.at("homeostasis means keeping")
        self.play(wide.marker.animate.set_y(-.40), run_time=1.85)
        self.play(wide.marker.animate.set_y(-.15), run_time=1.65)
        self.at("while the outside changes")
        warm, cool = sun(1.2).move_to(point(-4.66, -.98)), snow(1.2).move_to(point(5.26, -1.01))
        self.play(FadeIn(warm, shift=DOWN*.75), run_time=.65)
        self.play(FadeIn(cool, shift=DOWN*.75), wide.marker.animate.set_y(.12), run_time=.80)
        self.play(FadeOut(warm, shift=UP*.64), FadeOut(cool, shift=UP*.64), run_time=.85)
        self.at("the motion matters")
        self.play(wide.marker.animate.set_y(BAND_MID), run_time=2.0)
        self.finish()


class S03Disturbance(SpokenScene):
    def construct(self):
        wide = gauge(BAND_MID, wide=True)
        wide.band.become(band_shape(6.40, -.99, .34, .46))
        wide_label = range_label(wide=True)
        self.add(wide, wide_label, scope_tag(size=28, color=TEXT))
        picture = world(BAND_MID, variable="temperature")
        self.at("now warm the body")
        self.play(FadeOut(wide_label), run_time=.24)
        parts = ("base", "band", "column", "rail", "marker")
        move = [ReplacementTransform(getattr(wide, part), getattr(picture.meter, part)) for part in parts]
        self.play(*move, FadeIn(picture.body), FadeIn(picture.meter[-1]), run_time=.76)
        track_column(picture.meter)
        heat = heat_field()
        self.play(LaggedStart(*[GrowArrow(a) for a in heat], lag_ratio=.27), run_time=1.4)
        self.at("red disturbance pushes")
        self.play(picture.meter.marker.animate.set_y(HOT), run_time=2.9)
        self.play(FadeOut(heat), FadeIn(range_label()), run_time=1.0)
        sensors = sensor_points()
        self.at("sensors in the skin")
        halos = VGroup(*[Circle(radius=.58, stroke_width=4, color=BLUE,
                                fill_color=BLUE, fill_opacity=.64).move_to(sensor)
                         for sensor in sensors])
        self.play(GrowFromCenter(sensors[0]), GrowFromCenter(halos[0]), run_time=.73)
        self.play(GrowFromCenter(sensors[1]), GrowFromCenter(halos[1]), run_time=.73)
        self.play(FadeOut(halos), run_time=1.02)
        center = center_block()
        skin_signal = CubicBezier(sensors[0].get_center(), point(-2.93, .58),
                                 point(-3.12, 1.72), center.get_center())
        brain_signal = Line(sensors[1].get_center(), center.get_center())
        links = VGroup(skin_signal, brain_signal).set_stroke(BLUE, width=14)
        runners = VGroup(*[Dot(a.get_start(), radius=.19, color=BLUE, stroke_color=PAPER, stroke_width=2) for a in links])
        self.at("send blue signals")
        self.play(Create(links), run_time=.48)
        self.add(runners)
        self.play(*(MoveAlongPath(m, a, rate_func=linear) for m,a in zip(runners,links)),
                  FadeIn(center), run_time=.70)
        self.remove(runners)
        comparison = compare_icons()
        self.play(FadeIn(comparison[0]), FadeOut(links), run_time=.62)
        self.play(FadeIn(comparison[1]), GrowFromCenter(comparison[3]), run_time=.65)
        self.play(FadeIn(comparison[2]), run_time=.70)
        self.at("control center sends")
        self.play(FadeOut(comparison), run_time=.5)
        skin = skin_inset(active=False)
        command = CubicBezier(center.get_center(), point(-1.98, 2.12), point(-1.86, .13),
                              skin.gland[0].get_center()).set_stroke(YELLOW, width=5)
        signal = Dot(command.get_start(), radius=.115, color=YELLOW)
        self.at("yellow command")
        self.play(Create(command), FadeIn(skin), run_time=.9)
        self.add(signal)
        self.play(MoveAlongPath(signal, command, rate_func=linear), run_time=1.32)
        self.remove(signal)
        self.play(FadeOut(command), FadeOut(center), FadeOut(sensors), run_time=.50)
        self.finish()


class S04Cooling(SpokenScene):
    def construct(self):
        picture = world(variable="temperature")
        skin = skin_inset(active=False)
        self.add(picture, skin, range_label(), scope_tag(size=28, color=TEXT))
        track_column(picture.meter)
        self.at("sweat appears")
        self.play(LaggedStart(*[FadeIn(d, target_position=skin.pore) for d in skin.drops],
                              lag_ratio=.26), skin.gland.animate.set_stroke(TEAL), run_time=1.8)
        heat = heat_at_skin()
        wisps = VGroup(*[vapor(d.get_center() + UP*.27) for d in skin.drops])
        self.at("as it evaporates")
        self.play(ReplacementTransform(skin.drops, wisps),
                  skin[0].animate.set_fill(COOLED_SKIN), run_time=.95)
        self.at("heat leaves the skin")
        self.play(LaggedStart(*[GrowArrow(a) for a in heat], lag_ratio=.16),
                  wisps.animate.shift(UP*.65), run_time=1.34)
        self.at("marker moves toward")
        response = caption("response", size=34, color=TEAL)
        self.play(picture.meter.marker.animate.set_y(.04), FadeOut(heat, shift=UP*1.04),
                  FadeOut(wisps, shift=UP*.94), FadeIn(response), run_time=2.12)
        return_label = caption("opposes warming", size=34, color=TEAL)
        half = unfinished_return()
        self.at("response acts against")
        self.play(Create(half), run_time=1.08)
        self.play(swap(response, return_label), Create(warmer_path()), GrowArrow(warmer_tip()),
                  Transform(half, return_path()), GrowArrow(return_tip()),
                  picture.meter.band.animate(rate_func=there_and_back).set_fill("#B9984C"),
                  run_time=1.73)
        self.at("that direction makes")
        self.play(picture.meter.marker.animate.set_y(BAND_MID),
                  swap(return_label, caption("negative feedback", size=36, color=TEAL, y=-3.42), 1.55),
                  run_time=1.65)
        self.finish()


class S05GuidingRule(SpokenScene):
    def construct(self):
        picture = world(BAND_MID, variable="temperature")
        skin = skin_inset()
        skin[0].set_fill(COOLED_SKIN)
        old = caption("negative feedback", size=36, color=TEAL, y=-3.42)
        half, tip = return_path(), return_tip()
        label = range_label()
        warming = VGroup(warmer_path(), warmer_tip())
        wide = gauge(BAND_MID, wide=True)
        dimmed_body = picture.body.copy()
        background = ManimColor(BG)
        # Keep the original opacities so the parts still occlude one another.
        for part in dimmed_body.family_members_with_points():
            part.set_fill(interpolate_color(background, part.get_fill_color(), .28), family=False)
            part.set_stroke(interpolate_color(background, part.get_stroke_color(), .28), family=False)
        self.add(picture, skin, old, half, tip, warming, label, scope_tag(size=28, color=TEXT))
        self.at("when internal conditions drift")
        self.play(FadeOut(label), FadeOut(old), FadeOut(picture.meter[-1]), run_time=.26)
        parts = ("base", "band", "column", "rail", "marker")
        moves = [ReplacementTransform(getattr(picture.meter, part), getattr(wide, part)) for part in parts]
        self.play(*moves, FadeOut(skin), FadeOut(warming),
                  FadeOut(half), FadeOut(tip), Transform(picture.body, dimmed_body), run_time=.57)
        track_column(wide)
        high = arrow(point(-.82,-.22), point(-.82,1.46), RED, width=7)
        back = arrow(point(1.73,1.46), point(1.73,.14), TEAL, width=7)
        self.play(GrowArrow(high), wide.marker.animate.set_y(1.46), run_time=1.43)
        self.at("opposing responses move")
        self.play(GrowArrow(back), wide.marker.animate.set_y(BAND_MID), run_time=1.7)
        self.play(FadeOut(high), FadeOut(back), run_time=.55)
        inside = arrow(point(-.82,-.62), point(-.82,.04), RED, width=6)
        self.at("can still vary inside")
        self.play(GrowArrow(inside), wide.marker.animate.set_y(.03), run_time=1.02)
        self.play(wide.marker.animate.set_y(-.65), FadeOut(inside), run_time=1.3)
        self.play(wide.marker.animate.set_y(-.19), run_time=1.12)
        low = arrow(point(-.82,-.28), point(-.82,-1.88), RED, width=7)
        up = arrow(point(1.73,-1.88), point(1.73,-.75), TEAL, width=7)
        self.at("negative does not mean")
        self.play(GrowArrow(low), wide.marker.animate.set_y(-1.88), run_time=2.35)
        self.at("the response pushes against")
        self.play(GrowArrow(up), wide.marker.animate.set_y(-.61), run_time=1.6)
        self.play(FadeIn(caption("response opposes change", size=36, color=TEAL, y=-3.42)), run_time=.78)
        self.finish()


class S06Predict(SpokenScene):
    def construct(self):
        picture = prediction_backdrop()
        tissue = picture.skin[0]
        tissue.set_fill(WARM_SKIN)
        self.add(picture.world, picture.skin, picture[-2], picture[-1])
        self.at("if sweat reaches")
        self.play(LaggedStart(*[FadeIn(d, target_position=picture.skin.pore) for d in picture.skin.drops],
                              lag_ratio=.35), run_time=1.45)
        self.at("cannot evaporate")
        self.play(FadeIn(picture.air),
                  LaggedStart(*[GrowArrow(a) for a in picture.heat], lag_ratio=.27), run_time=1.72)
        question = question_card(PREDICT, **PREDICT_CARD)
        self.at("does the marker return")
        self.play(FadeIn(question), Create(picture.paths[0]), run_time=1.2)
        self.at("does it stay higher")
        self.play(Create(picture.paths[1]), run_time=1.22)
        self.at("keep the body")
        shirt = picture.world.body[3]
        self.play(shirt.animate.set_fill("#738CA7"), rate_func=there_and_back, run_time=.85)
        self.play(picture.world.meter.band.animate.set_fill("#9D854A"),
                  rate_func=there_and_back, run_time=.96)
        self.play(tissue.animate.set_fill(PREDICT_SKIN),
                  rate_func=lambda t: t**3, run_time=2.21)
        self.finish()


class S07Pause(Scene):
    """Hold exactly the prediction frame for the supplied silent clip."""
    def construct(self):
        self.camera.background_color = BG
        self.add(prediction_backdrop(), question_card(PREDICT, **PREDICT_CARD))
        checker = Checker(self)
        checker.sample()
        self.wait(4.5)
        checker.sample()
        checker.flush()


class S08Reveal(SpokenScene):
    def construct(self):
        picture = prediction_backdrop()
        self.add(picture)
        self.at("without evaporation")
        self.play(FadeOut(picture.paths[0]),
                  picture.paths[1].animate.set_stroke(opacity=1),
                  picture.skin[0].animate.set_fill(WARM_SKIN), run_time=1.3)
        self.at("sweating removes less heat")
        self.play(picture.heat.animate.scale(.65, about_point=point(-.7,.10)),
                  run_time=2.05)
        meter = picture.world.meter
        marker = meter.marker
        self.at("cooling response is weaker")
        self.play(FadeOut(meter.column), FadeOut(meter.rail),
                  MoveAlongPath(marker, picture.paths[1], rate_func=linear), run_time=3.12)
        ghost_path = prediction_paths(.46)[0]
        ghost = marker_at(TRACK_X, HOT, opacity=.62, width=1.28)
        ghost_drops = VGroup(*[d.copy().set_opacity(.58).shift(UP*.58) for d in picture.skin.drops])
        ghost_heat = VGroup(*[a.copy().set_opacity(.56).shift(UP*1.10) for a in heat_at_skin()])
        self.at("the response exists")
        gap = Polygon(*[picture.paths[1].point_from_proportion(t) for t in np.linspace(0,1,45)],
                      *[ghost_path.point_from_proportion(t) for t in np.linspace(1,0,45)],
                      fill_color=TEAL, fill_opacity=.52, stroke_width=0)
        gap.set_z_index(1)
        ghost_path.set_z_index(2)
        ghost.set_z_index(3)
        marker.set_z_index(3)
        self.play(FadeIn(ghost_drops), Create(ghost_path), run_time=.57)
        wisps = VGroup(*[vapor(d.get_center()+UP*.45).set_opacity(.58) for d in ghost_drops])
        self.play(ReplacementTransform(ghost_drops, wisps), FadeIn(ghost_heat), FadeIn(gap),
                  MoveAlongPath(ghost, ghost_path, rate_func=linear), run_time=2.05)
        self.at("after the effector acts")
        label = place_label(T("effector", 31, TEAL, weight=BOLD), picture.skin,
                            dirs=(DOWN,), buff=.18)
        into_gland = arrow(point(-2.42,-1.40), point(-1.26,-1.40), TEAL, width=7)
        after_gland = arrow(point(.13,-1.40), point(.68,-1.40), TEAL, width=3, tip=.14)
        self.play(FadeOut(wisps, shift=UP*.45), FadeOut(ghost_heat, shift=UP*.45),
                  FadeIn(label), GrowArrow(into_gland), GrowArrow(after_gland), run_time=1.58)
        self.finish()


LOOP_NAMES = ("change", "sensor", "control center", "effector", "opposing response")
LOOP_COLORS = (RED, BLUE, YELLOW, TEAL, TEAL)
LOOP_LOCATIONS = ((-4.57,1.62), (0,2.11), (4.55,1.62), (3.0,-1.67), (-3.0,-1.67))
COMPACT_LOOP_LOCATIONS = ((-4.57,1.62), (.85,1.97), (3.63,1.97), (3.0,-1.67), (-3.0,-1.67))


def loop_icons():
    sensed = VGroup(Line(LEFT*.44, RIGHT*.43, color=BLUE, stroke_width=4),
                    *[Dot(point(x, 0), radius=.145, color=BLUE) for x in (-.44,0,.44)])
    compare = VGroup(band_shape(.45, -.28, -.05, .26),
                     capsule(point(-.45,.22), point(-.14,.22), .12, PAPER),
                     Line(point(-.31,-.27), point(-.31,.34), color=YELLOW, stroke_width=3))
    cooling = VGroup(droplet(.59).move_to(point(-.30,-.11)),
                     vapor(point(.14,.13)), arrow(point(.43,-.25), point(.43,.40), RED, 4, .17))
    return VGroup(sun(.96), sensed, compare, gland_icon().set_height(.96), cooling)


def loop_tiles(positions=LOOP_LOCATIONS):
    tiles = VGroup()
    icons = loop_icons()
    for (x,y), name, color, icon in zip(positions, LOOP_NAMES, LOOP_COLORS, icons):
        tile = panel(2.57, 2.15, point(x,y), fill=GRAPH, edge=color)
        label = T(name.replace(" ", "\n"), 29, color, weight=BOLD,
                  line_spacing=.70).move_to(point(x,y-.43))
        icon.move_to(point(x,y+(.57 if name == "opposing response" else .45))).set_z_index(2)
        label.set_z_index(3)
        tiles.add(VGroup(tile, icon, label))
    return tiles


def tile_arrow(start, end, color):
    def boundary(rect, toward):
        delta = toward - rect.get_center()
        dx, dy = np.maximum(np.abs(delta[:2]), .001)
        return rect.get_center() + delta * min((rect.width/2+.13)/dx, (rect.height/2+.13)/dy)

    a = boundary(start[0], end.get_center())
    b = boundary(end[0], start.get_center())
    return arrow(a, b, color, width=4.5, tip=.21)


def loop_links(tiles, *, compact=False):
    # The compact sensor and control center share a highlight and have no room for an arrow.
    return VGroup(*(tile_arrow(tiles[i], tiles[(i + 1) % 5], LOOP_COLORS[i])
                    for i in range(5) if not compact or i != 1))


class S09Map(SpokenScene):
    def construct(self):
        picture = world(variable="temperature")
        skin = skin_inset()
        hot, sensors, control = heat_field(), sensor_points(), center_block()
        self.add(picture, skin, skin.drops, hot, sensors, control, scope_tag(size=28, color=TEXT))
        tiles = loop_tiles()
        links = loop_links(tiles)
        self.at("we can map this loop")
        self.play(FadeOut(picture), run_time=.87)
        self.at("loop as change")
        self.play(ReplacementTransform(hot, tiles[0][1]), FadeIn(tiles[0][0]), run_time=.50)
        self.add(tiles[0][2])
        self.at("change sensor")
        self.play(ReplacementTransform(sensors, tiles[1][1]), FadeIn(tiles[1][0]),
                  GrowArrow(links[0]), run_time=.53)
        self.add(tiles[1][2])
        self.at("sensor control center")
        self.play(ReplacementTransform(control, tiles[2][1]), FadeIn(tiles[2][0]),
                  GrowArrow(links[1]), run_time=.68)
        self.add(tiles[2][2])
        self.at("center effector")
        self.play(ReplacementTransform(skin.gland, tiles[3][1]), FadeOut(skin[0]), FadeOut(skin[1]),
                  FadeIn(tiles[3][0]), GrowArrow(links[2]), run_time=.64)
        self.add(tiles[3][2])
        self.at("opposing response")
        self.play(ReplacementTransform(skin.drops, tiles[4][1]), FadeIn(tiles[4][0]),
                  GrowArrow(links[3]), run_time=.76)
        self.add(tiles[4][2])
        self.play(GrowArrow(links[4]), run_time=1.1)
        self.at("sweat glands are")
        self.play(Indicate(tiles[3][1], color=TEAL, scale_factor=1.08), run_time=1.64)
        self.at("other body loops")
        compact = loop_tiles(COMPACT_LOOP_LOCATIONS)
        self.play(FadeOut(links), run_time=.57)
        self.play(tiles[1].animate.shift(RIGHT*.85+DOWN*.14),
                  tiles[2].animate.shift(LEFT*.92+UP*.35), run_time=2.15)
        self.play(FadeIn(loop_links(compact, compact=True)), run_time=.83)
        self.at("the map is useful")
        overlay = SurroundingRectangle(VGroup(tiles[1],tiles[2]), buff=.12,
                                       color="#A8B4C6", stroke_width=3, corner_radius=.25)
        overlay.set_fill("#61718A", opacity=.46).set_z_index(-1)
        self.play(FadeIn(overlay), run_time=1.42)
        self.play(FadeOut(overlay), run_time=1.44)
        self.finish()


def thermostat():
    x = 3.25
    case = panel(5.72, 5.25, point(x, .04), fill=GRAPH, edge="#8592A5")
    house = VMobject(stroke_color=GOLD, stroke_width=7).set_points_as_corners(
        [point(x-.95,.98), point(x,1.76), point(x+.95,.98)])
    dial_face = Circle(radius=.83, color=TEXT, stroke_width=3.5,
                       fill_color=BG, fill_opacity=1).move_to(point(x,.22))
    needle = Line(point(x,.22), point(x-.45,.60), color=YELLOW, stroke_width=7)
    pivot = Dot(point(x,.22), radius=.11, color=YELLOW)
    dial_mark = VGroup(dial_face, needle, pivot)
    words = VGroup(*[T(label, 30, color, weight=BOLD).move_to(point(px,-1.03))
                     for label, color, px in zip(("sense","compare","act"), (BLUE,YELLOW,TEAL),
                                                  (1.40,3.25,5.10))])
    toggle = panel(2.18, .61, point(x,-1.87), fill=BG, edge="#97A2B3", radius=.30)
    switch = Dot(point(x-.76,-1.87), radius=.23, color=GREY)
    off = T("off", 28, TEXT, weight=BOLD).move_to(point(x+.19,-1.87))
    on = T("on", 28, TEAL, weight=BOLD).move_to(point(x-.19,-1.87))
    return case, house, dial_mark, words, toggle, switch, off, on


def graded_arrows():
    arrows = VGroup()
    x = 1.18
    for end, y, thickness in ((3.25,1.37,.24), (4.28,.29,.41), (5.62,-.88,.57)):
        tip = end - thickness * 1.04
        arrows.add(silhouette([
            (x,y-thickness/2), (tip,y-thickness/2), (tip,y-thickness*.91),
            (end,y), (tip,y+thickness*.91), (tip,y+thickness/2), (x,y+thickness/2),
        ], TEAL))
    return arrows


class S10Thermostat(SpokenScene):
    def construct(self):
        compact = loop_tiles(COMPACT_LOOP_LOCATIONS)
        links = loop_links(compact, compact=True)
        self.add(compact, links, scope_tag(size=28, color=TEXT))
        body = person()
        case, house, dial_mark, words, toggle, switch, off, on = thermostat()
        self.at("a house thermostat")
        self.play(FadeOut(links), *[FadeOut(tile[2]) for tile in compact], run_time=.40)
        parts = VGroup(*(VGroup(tile[0], tile[1]) for tile in compact))
        self.play(ReplacementTransform(parts, VGroup(case, house)),
                  FadeIn(body), run_time=1.26)
        self.play(FadeIn(dial_mark), run_time=.78)
        self.at("sense compare act")
        self.play(LaggedStart(*[FadeIn(w) for w in words], lag_ratio=.63), run_time=.79)
        self.play(FadeIn(toggle), FadeIn(switch), FadeIn(off), run_time=.36)
        self.play(switch.animate.shift(RIGHT*1.52).set_color(TEAL),
                  Rotate(dial_mark[1], angle=-1.62, about_point=point(3.25,.22)),
                  swap(off,on,.47), run_time=.47)
        self.at("a body is richer")
        self.play(FadeOut(house), FadeOut(words), FadeOut(toggle), FadeOut(switch), FadeOut(on),
                  Transform(case, panel(5.72,5.25,point(3.25,.04))),
                  dial_mark.animate.scale(.53).move_to(point(-.38,1.75)), run_time=1.30)
        sensors = VGroup(sensor_points(), Dot(point(-5.49,.16),radius=.155,color=BLUE),
                         Dot(point(-4.80,-1.09),radius=.155,color=BLUE))
        self.at("many sensors and effectors")
        self.play(LaggedStart(*[GrowFromCenter(dot) for dot in sensors[0]], lag_ratio=.55),
                  run_time=.78)
        self.play(GrowFromCenter(sensors[1]), GrowFromCenter(sensors[2]), run_time=.70)
        grades = graded_arrows()
        self.at("most responses are graded")
        self.play(LaggedStart(*[GrowFromPoint(a, a.get_left()) for a in grades],
                              lag_ratio=.48), run_time=2.65)
        self.at("no one sets a dial")
        self.play(FadeOut(dial_mark), run_time=1.25)
        self.finish()


# Treadmill study means from the lesson table, from peak through minute five.
RECOVERY = np.array([179, 145, 119, 110, 106, 102], dtype=float)


def recovery_rate(t):
    return float(np.interp(t, np.arange(len(RECOVERY)), RECOVERY))


def recovery_plot():
    chart = Plot(box=(-1.60, 5.92, -2.51, 2.36), xr=(0,5), yr=(55,190),
                 xlabel="time after climbing", ylabel="", color="#9CA9BB",
                 label_size=29, stroke=3)
    chart.xlabel.set_y(-3.36)
    backing = panel(8.26, 5.80, point(2.19,-.12))
    bottom, top = chart.pt(0,60)[1], chart.pt(0,100)[1]
    band = band_shape(chart.x1-chart.x0, bottom, top, (chart.x0+chart.x1)/2)
    range_text = T("resting range", 30, GOLD, weight=BOLD).move_to(point(3.63,(bottom+top)/2))
    return chart, backing, band, range_text


class S11GradualReturn(SpokenScene):
    def construct(self):
        picture = world(variable="heart rate", steps=True)
        start_arrow = unfinished_return()
        self.add(picture, start_arrow, scope_tag(size=28, color=TEXT))
        chart, backing, band, range_text = recovery_plot()
        label = T("heart rate", 32, TEXT, weight=BOLD).move_to(point(2.19,2.45))
        time = ValueTracker(0)
        heartbeat(picture.body.heart, lambda: recovery_rate(time.get_value()) / 75)
        live = chart.live_curve(recovery_rate, time, color=PAPER, width=7)
        marker = chart.dot(time.get_value, lambda: recovery_rate(time.get_value()),
                           color=PAPER, ring=PAPER, radius=.20)
        self.at("correction also takes time")
        self.play(ReplacementTransform(picture.meter.base, backing),
                  FadeOut(picture.meter.rail), FadeOut(picture.meter.column), FadeOut(picture.meter[-1]),
                  FadeOut(start_arrow), run_time=1.1)
        self.play(ReplacementTransform(picture.meter.band, band), Create(chart.axes), run_time=1.05)
        self.play(ReplacementTransform(picture.meter.marker, marker),
                  FadeIn(label), FadeIn(chart.xlabel), FadeIn(range_text), run_time=.76)
        self.at("heart rate does not snap")
        def recovery_gap():
            stop = max(.0001, time.get_value())
            points = [chart.pt(t,recovery_rate(t)) for t in np.linspace(0,stop,55)]
            return Polygon(*points, chart.pt(stop,100), chart.pt(0,100),
                           stroke_width=0, fill_color="#69849C", fill_opacity=.76).set_z_index(1)

        live.set_z_index(2)
        marker.set_z_index(3)
        # The shaded part is the gap above the resting range at each elapsed time.
        self.add(always_redraw(recovery_gap), live)
        self.play(time.animate.set_value(.42), run_time=3.36, rate_func=linear)
        self.at("signals change")
        self.play(time.animate.set_value(1.0), run_time=1.11, rate_func=linear)
        self.at("the rate falls fastest")
        self.play(time.animate.set_value(2.18), run_time=2.83, rate_func=linear)
        self.at("then it approaches")
        self.play(time.animate.set_value(5), run_time=2.68, rate_func=linear)
        self.finish()


def stepping_stones():
    positions = [point(x,.86) for x in (-5.13,-2.57,0,2.57,5.13)]
    stones = VGroup()
    icons = loop_icons()
    names = (*LOOP_NAMES[:-1],"response")
    for p, icon, name, color in zip(positions, icons, names, LOOP_COLORS):
        stone = panel(2.25, 2.07, p, fill=GRAPH, edge=color)
        icon.move_to(p+UP*.36)
        word = T(name.replace(" ", "\n"), 28, color, weight=BOLD,
                 line_spacing=.70).move_to(p+DOWN*.49)
        stones.add(VGroup(stone,icon,word))
    return stones


def next_cases():
    leaf = VGroup(Ellipse(width=.78,height=.37,stroke_width=0,fill_color=GREEN,fill_opacity=1)
                  .rotate(.54),
                  Line(point(-.30,-.17),point(.26,.14),color="#374F3C",stroke_width=2.5))
    root = VGroup(CubicBezier(point(0,.37),point(-.08,.13),point(.08,-.12),point(.30,-.32)),
                  Line(point(.07,-.09),point(-.18,-.19)),
                  Line(point(.18,-.22),point(.23,-.03))).set_stroke(GOLD, width=4.2)
    cell = VGroup(Ellipse(width=.82,height=.57,color=BLUE,stroke_width=3.5,fill_color=BLUE,
                          fill_opacity=.22).rotate(.27),
                  Dot(point(.08,-.02),radius=.12,color=BLUE))
    tiles = VGroup()
    for x, icon in zip((-3.37,-1.56,.25,2.06),(heart_shape(.55),leaf,root,cell)):
        tile = panel(1.49, 1.13, point(x,-1.88))
        tiles.add(VGroup(tile,icon.move_to(tile)))
    return tiles


class S12Handoff(SpokenScene):
    def construct(self):
        tiles, stones = loop_tiles(), stepping_stones()
        links = loop_links(tiles)
        self.add(tiles, links, scope_tag(size=28, color=TEXT))
        self.at("use the simulation")
        self.play(FadeOut(links), *[FadeOut(tile[2]) for tile in tiles], run_time=.36)
        self.play(*[ReplacementTransform(VGroup(tile[0],tile[1]), VGroup(stone[0],stone[1]))
                    for tile,stone in zip(tiles,stones)], run_time=.98)
        self.play(LaggedStart(*[FadeIn(s[2]) for s in stones], lag_ratio=.08), run_time=.56)
        marker = Dot(stones[0][0].get_top()+UP*.40, radius=.132, color=PAPER)
        self.add(marker)
        self.at("one step at a time")
        self.play(Succession(*[marker.animate(run_time=.57).move_to(s[0].get_top()+UP*.40)
                               for s in stones[1:]]))
        self.at("then a second film")
        cases = next_cases()
        mini_gauge = gauge(BAND_MID).scale(.29).move_to(point(5.19,-1.79)).set_z_index(2)
        self.play(FadeIn(mini_gauge), run_time=.50)
        self.play(LaggedStart(*[FadeIn(t, shift=RIGHT*(.75+.65*i)) for i,t in enumerate(cases)],
                              lag_ratio=.40), run_time=1.78)
        tag = place_label(T("compare next", 29, TEXT), cases, dirs=(DOWN,), buff=.19)
        self.play(FadeIn(tag), run_time=.66)
        self.finish()


class S13End(EndCard):
    LINE = "When internal conditions drift, opposing responses move them toward their range."
