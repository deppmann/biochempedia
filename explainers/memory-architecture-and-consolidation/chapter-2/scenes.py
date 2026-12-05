"""Memory Systems and Consolidation, on the overhead memory workbench.

Amber: fleeting sensory material. Cyan: attention and comparison brackets.
Mint: lasting traces, connections and their changes. Ivory: equipment and text.
All anatomy and electrical marks are schematic.
"""

from bp_parts import *
from bp_style import EndCard

AMBER = GOLD
CYAN = BLUE
MINT = "#8EDBC0"
IVORY = TEXT
BENCH = "#171D29"
PAPER = "#293746"
INK = "#0F1117"
QUESTION = "Sleep beats quiet rest?"


def point(x, y):
    return np.array([x, y, 0.0])


def slab(w, h, color=IVORY, fill=0.31, radius=0.21):
    return RoundedRectangle(
        width=w, height=h, corner_radius=radius, stroke_color=color, stroke_width=2.4,
        fill_color=color, fill_opacity=fill,
    )


def outline(points, color, fill=0, width=3, close=False):
    shape = VMobject(stroke_color=color, stroke_width=width)
    path = [point(*p) for p in points]
    if close:
        path.append(path[0])
    shape.set_points_smoothly(path)
    return shape.set_fill(color, opacity=fill)


def heading(text, color=IVORY, x=0, y=3.07, size=36):
    return fit_text(text, max_w=11.4, min_size=28, size=size, color=color).move_to(point(x, y))


def bench():
    return RoundedRectangle(
        width=13.48, height=7.48, corner_radius=0.3, stroke_color="#344557", stroke_width=2,
        fill_color=BENCH, fill_opacity=1,
    )


def attention(mob, pad=0.14):
    """Four open corners leave room around the selected object."""
    x, y, _ = mob.get_center()
    dx, dy = mob.width / 2 + pad, mob.height / 2 + pad
    corners = VGroup()
    for i, j in ((-1, 1), (1, 1), (1, -1), (-1, -1)):
        corner = point(x + i * dx, y + j * dy)
        corners.add(VMobject(stroke_color=CYAN, stroke_width=4).set_points_as_corners(
            [corner - j * UP * 0.43, corner, corner - i * RIGHT * 0.43]
        ))
    return corners


def trace_card(w=5.25, h=4.55, color=MINT):
    return slab(w, h, color, 0.26)


def hand(flip=False):
    """An overhead palm and spread fingertips, kept as one silhouette."""
    points = [(-.49, -.75), (-.63, -.26), (-.90, .11), (-.87, .33),
              (-.70, .35), (-.49, .10), (-.49, .69), (-.33, .81),
              (-.22, .66), (-.17, .25), (-.13, .98), (.04, 1.06),
              (.16, .91), (.16, .24), (.30, .82), (.46, .82),
              (.52, .67), (.42, .12), (.56, .58), (.71, .50),
              (.68, .29), (.55, -.24), (.39, -.71), (-.49, -.75)]
    shape = Polygon(*[point(-x if flip else x, y) for x, y in points],
                    color=IVORY, stroke_width=2, fill_color=IVORY, fill_opacity=0.91)
    return shape


def keyboard(center=(-3.13, -0.12), scale=1, tint=MINT, hands=True):
    plate = trace_card(color=tint)
    base = slab(4.66, 3.80, IVORY, .23).move_to(UP * .04)
    keys = VGroup()
    for row, count in enumerate((8, 8, 7)):
        for col in range(count):
            key = slab(.43, .40, IVORY, .37, .065)
            key.move_to(point((col - (count - 1) / 2) * .49 + .08 * row, 1.23 - .49 * row))
            keys.add(key)
    space = slab(1.92, .36, IVORY, .40, .07).move_to(point(0, -.24))
    keys.add(space)
    palms = VGroup(hand().move_to(point(-.96, -.62)), hand(True).move_to(point(.92, -.72)))
    palms[0].rotate(-.13)
    palms[1].rotate(.13)
    g = VGroup(plate, base, keys, *([palms] if hands else []))
    g.scale(scale).move_to(point(*center))
    g.plate, g.keys, g.palms = plate, keys, palms
    return g


def press_keys(scene, board, duration, strokes=(9, 13, 18, 11)):
    """Each stroke darkens and lowers a key under the moving hands."""
    rests = [p.get_center().copy() for p in board.palms]
    for n, index in enumerate(strokes):
        key = board.keys[index]
        palm = board.palms[n % 2]
        target = rests[n % 2] + RIGHT * (.34 if n % 3 else -.31) + UP * (.34 if n % 2 else .43)
        scene.play(
            key.animate.set_fill(CYAN, opacity=.90).shift(DOWN * .055),
            palm.animate.move_to(target), run_time=duration / len(strokes) * .46,
        )
        scene.play(
            key.animate.set_fill(IVORY, opacity=.37).shift(UP * .055),
            palm.animate.move_to(rests[n % 2]), run_time=duration / len(strokes) * .54,
        )


def portrait_person(x, y, facing=1, color=IVORY):
    torso = outline([(-.51,-.60), (-.37,.03), (-.12,.25), (.20,.22), (.45,-.10),
                     (.52,-.60), (-.51,-.60)], color, .70, close=True).shift(point(x, y))
    head = Circle(radius=.30, color=color, stroke_width=2, fill_color=color,
                  fill_opacity=.93).move_to(point(x + facing * .10, y + .56))
    return VGroup(torso, head)


def photo(kind="blank", center=(3.13, -0.12), scale=1, tint=MINT):
    plate = trace_card(color=tint)
    rim = slab(4.32, 3.55, IVORY, .32).shift(UP * .06)
    field = RoundedRectangle(width=3.88, height=3.10, corner_radius=.12, stroke_width=0,
                             fill_color=PAPER, fill_opacity=1).shift(UP * .06)
    picture = VGroup()
    if kind == "practice":
        window = slab(1.30, 1.16, AMBER, .32, .06).move_to(point(1.03, .83))
        sash = VGroup(Line(point(.42,.83), point(1.64,.83), color=AMBER),
                      Line(point(1.03,.28), point(1.03,1.38), color=AMBER))
        desk = slab(3.39, .60, AMBER, .37, .08).move_to(point(0, -.83))
        tiny_keys = VGroup(*[slab(.17, .15, IVORY, .70, .035).move_to(point(.42 + j * .22, -.75))
                             for j in range(5)])
        person = portrait_person(-.67, -.05)
        reach = Line(point(-.65,-.28), point(.66,-.66), color=IVORY, stroke_width=10)
        picture.add(window, sash, desk, tiny_keys, person, reach)
    if kind == "meeting":
        people = VGroup(portrait_person(-.87, -.11), portrait_person(.87, -.11, -1, MINT))
        arms = VGroup(Line(point(-.75,-.28), point(0,-.14), color=IVORY, stroke_width=11),
                      Line(point(.75,-.28), point(0,-.14), color=MINT, stroke_width=11))
        picture.add(people, arms)
    if kind == "question":
        picture.add(T("?", size=92, color=IVORY).move_to(field))
    g = VGroup(plate, rim, field, picture)
    g.scale(scale).move_to(point(*center))
    g.plate, g.field, g.picture = plate, field, picture
    return g


def practice_pair(kind="question"):
    return keyboard(), photo(kind)


def facts_label():
    return boxed_label("Facts and events", color=MINT, size=31, pad=.17,
                       fill_opacity=.20).move_to(point(2.76, -2.88))


def concept_tile(word, x, y=.15):
    card = trace_card(4.1, 4.72).move_to(point(x, y))
    if word == "Bread":
        loaf = outline([(-1.21,-.67),(-1.22,.07),(-.95,.62),(-.44,.91),
                        (.35,.94),(.99,.63),(1.21,.14),(1.20,-.67),(-1.21,-.67)],
                       AMBER, .67, close=True)
        cuts = VGroup(*[Line(point(i-.14,.16), point(i+.05,.51), stroke_width=5, color=IVORY)
                        for i in (-.56, 0, .56)])
        illustration = VGroup(loaf, cuts)
    else:
        illustration = VGroup(
            Polygon(point(-1.18,-.20), point(-.54,.57), point(1.15,.57), point(.56,-.20),
                    color=AMBER, fill_color=AMBER, fill_opacity=.76),
            Polygon(point(-1.18,-.20), point(.56,-.20), point(.56,-.60), point(-1.18,-.60),
                    color=AMBER, fill_color=AMBER, fill_opacity=.48),
            Polygon(point(.56,-.20), point(1.15,.57), point(1.15,.17), point(.56,-.60),
                    color=AMBER, fill_color=AMBER, fill_opacity=.57),
        )
    illustration.move_to(point(x, y + .34))
    label = heading(word, x=x, y=y - 1.44, size=40)
    return VGroup(card, illustration, label)


def semantic_world():
    bread = concept_tile("Bread", -3.45)
    butter = concept_tile("Butter", 1.57)
    link = Line(bread[0].get_right(), butter[0].get_left(), color=MINT, stroke_width=7)
    parked = keyboard((5.32, -.08), .41)
    bracket = attention(bread[0])
    return bread, butter, link, parked, bracket


def brain_shell():
    """Simplified dorsal map, with the inner and outer landmarks kept distinct."""
    left_edge = [(0,2.36),(-.42,2.55),(-1.29,2.51),(-2.14,2.25),(-2.75,1.71),
                 (-3.08,.88),(-3.06,.03),(-2.83,-.75),(-2.31,-1.42),(-1.55,-1.79),
                 (-.74,-1.82),(0,-1.57)]
    left = outline(left_edge + [(0,.25),(0,2.36)], IVORY, .27, 3, close=True)
    right = left.copy().flip(UP, about_point=ORIGIN)
    cerebellum = outline([(-1.53,-1.68),(-1.59,-2.10),(-1.10,-2.44),(-.31,-2.48),
                          (0,-2.32),(.31,-2.48),(1.10,-2.44),(1.59,-2.10),
                          (1.53,-1.68),(0,-1.54),(-1.53,-1.68)], IVORY, .35, 3, close=True)
    folds = VGroup()
    for i in (-1, 1):
        folds.add(outline([(i*x,y) for x,y in [(.47,1.98),(.92,1.62),(1.69,1.59),
                                             (2.32,1.17),(2.51,.47)]], IVORY, width=2))
        folds.add(outline([(i*x,y) for x,y in [(.42,1.02),(.61,.63),(1.10,.40),
                                             (1.83,.49),(2.35,.18)]], IVORY, width=2))
        folds.add(outline([(i*x,y) for x,y in [(.34,-.31),(.61,-.67),(1.07,-.77),
                                             (1.78,-.65),(2.39,-.81)]], IVORY, width=2))
    for fold in folds:
        fold.set_stroke(opacity=.39)
    return VGroup(cerebellum, left, right, folds)


def brain_at(center, scale):
    return brain_shell().scale(scale, about_point=ORIGIN).shift(point(*center))


def hm_brain():
    return brain_at((-2.44, .18), 1.09)


def hm_photo(kind):
    return photo(kind, (3.52, .24), .91, IVORY)


def medial_marks():
    marks = VGroup(*[
        Ellipse(width=1.53, height=.77, color=CYAN, stroke_width=4,
                fill_color=CYAN, fill_opacity=.22).rotate(i * -.28).move_to(point(i * 1.24, -1.03))
        for i in (-1, 1)
    ])
    return marks


def hippocampal_marks():
    return VGroup(*[
        outline([(i*.70,-.94),(i*1.03,-1.07),(i*1.34,-1.09),(i*1.66,-1.01)],
                MINT, width=7)
        for i in (-1, 1)
    ])


def circuit_world(frame="meeting"):
    brain = brain_at((0, .16), .91)
    keys = keyboard((-4.69, .08), .66)
    memory = photo(frame, (4.69, .08), .66)
    skill = outline([(-.78,.64),(-1.45,.78),(-2.28,.17),(-1.60,-1.07),(-.98,-1.67)], MINT, width=7)
    event = outline([(.94,-.83),(1.63,-.95),(2.17,-.55),(2.77,-.15),(2.93,-.12)], MINT, width=7)
    to_keys = outline([(-2.28,.17),(-2.68,.32),(-2.88,.20)], MINT, width=6)
    return brain, keys, memory, VGroup(skill, to_keys), event


def neuron(side):
    points = [(-5.78,.51),(-4.84,.84),(-4.28,1.79),(-3.77,2.20),(-3.32,1.58),
              (-3.48,.97),(-2.85,.64),(-1.66,.49),(-.94,.76),(-.42,.57),
              (-.36,-.46),(-.86,-.75),(-1.69,-.46),(-3.55,-.53),(-4.21,-.85),
              (-4.39,-1.82),(-5.00,-2.23),(-5.21,-1.69),(-4.95,-.88),(-5.78,-.64)]
    if side == 1:
        points = [(-x,-y) for x,y in points]
    cell = outline(points, IVORY, .29, 4)
    edge = Line(point(-.34 * -side,.35), point(-.34 * -side,-.34), color=MINT, stroke_width=8)
    body = Ellipse(width=1.65, height=.72, color=IVORY, stroke_width=2,
                   fill_color=IVORY, fill_opacity=.31).move_to(point(side * 4.2, 0))
    return VGroup(cell, body, edge)


def junction():
    return VGroup(neuron(-1), neuron(1)).shift(UP * .16)


def response_area():
    plot = Plot(box=(-.15, 5.81, -1.62, 1.91), xr=(0, 1), yr=(0, 1), color=GREY)
    # The lesson gives the ordering only: later response > earlier response.
    # One shared triangular pulse silhouette depicts that inequality on unticked axes.
    # The dimensions below are drawing coordinates, with no measured amplitude or time.
    def response(amplitude, color):
        return plot.curve(
            lambda x: .14 + amplitude * np.interp(x, [0, .31, .48, .65, 1], [0, 0, 1, 0, 0]),
            color=color, width=5,
        )
    return plot, response(.30, IVORY), response(.68, MINT)


def memory_token(center=(4.32, 1), label=""):
    box = trace_card(3.13, 1.63).move_to(point(*center))
    lines = VGroup(*[Line(point(-.58,.14-i*.24), point(.60-i*.17,.14-i*.24),
                          color=MINT, stroke_width=5) for i in range(3)]).move_to(box)
    if label:
        return VGroup(box, heading(label, x=center[0], y=center[1], size=32))
    return VGroup(box, lines)


def clock_face():
    hub = point(4.44, -.13)
    rim = Circle(radius=1.12, color=IVORY, stroke_width=3,
                 fill_color=IVORY, fill_opacity=.24).move_to(hub)
    ticks = VGroup(*[Line(hub + rotate_vector(UP * .86, a), hub + rotate_vector(UP * .99, a),
                          color=IVORY, stroke_width=3) for a in np.arange(12) * TAU / 12])
    short = Line(hub, hub + UP*.53, color=MINT, stroke_width=7)
    long = Line(hub, hub + UP*.77, color=CYAN, stroke_width=5)
    return VGroup(rim, ticks, short, long, Dot(hub, color=IVORY, radius=.07)), short, long, hub


def network():
    brain = brain_at((-1.72, .39), 1.02)
    inner = outline([(-3.50,-.51),(-3.15,-.92),(-2.59,-.91),(-2.22,-.54),
                     (-2.19,-.24),(-2.63,-.49),(-3.19,-.57),(-3.50,-.51)], MINT, .34, 4, True)
    outer = outline([(-4.39,.58),(-4.29,1.09),(-4.00,1.66),(-3.37,2.03),(-2.78,2.20),
                     (-2.10,2.12),(-1.99,1.59),(-2.67,1.48),(-3.19,1.25),(-3.55,.81),
                     (-3.70,.48),(-4.39,.58)], MINT, .34, 4, True)
    links = VGroup(
        outline([(-3.03,-.62),(-2.86,.05),(-3.12,.69),(-3.46,1.53)], MINT, width=5),
        outline([(-2.34,-.54),(-1.18,.21),(-.56,1.10),(.10,1.95)], MINT, width=5),
        outline([(-3.88,1.05),(-2.91,1.28),(-1.69,1.32),(-.75,1.87),(.10,1.95)], MINT, width=5),
        outline([(-2.34,-.54),(-1.49,-.81),(-.66,-.64),(.32,-.04),(.64,.71),(.10,1.95)],
                MINT, width=4),
    )
    for link in links:
        link.set_stroke(opacity=.72)
    return brain, inner, outer, links


def reorganized_route():
    return outline([(-3.88,1.05),(-3.03,1.60),(-2.14,1.72),(-.81,1.59),(.10,1.95)],
                   MINT, width=8)


def route_pattern(links, duration=1.55):
    """Replay the same paired marks on the same hippocampal–cortical path."""
    path = links[0]
    return LaggedStart(*[
        Succession(FadeIn(mark, run_time=.15),
                   MoveAlongPath(mark, path, rate_func=linear, run_time=duration - .3),
                   FadeOut(mark, run_time=.15))
        for mark in (Dot(path.get_start(), radius=.30, color=IVORY),
                     Dot(path.get_start(), radius=.18, color=MINT))
    ], lag_ratio=.26)


def condition_tile(kind, x, y=.18, label=True):
    card = trace_card(3.35, 4.5, IVORY)
    icon = VGroup()
    if kind == "sleep":
        moon = Difference(Circle(radius=.87).shift(LEFT*.1), Circle(radius=.73).shift(point(.31,.26)),
                          color=IVORY, stroke_width=2, fill_color=IVORY, fill_opacity=.86)
        icon.add(moon)
    if kind in ("active", "quiet"):
        head = Dot(point(.04,.86), radius=.23, color=IVORY)
        if kind == "active":
            limb_points = [((.01,.62),(-.15,-.16)), ((-.15,-.16),(-.68,-.75)),
                           ((-.15,-.16),(.51,-.56)), ((-.02,.44),(.57,.13)),
                           ((-.02,.44),(-.55,.13))]
        else:
            limb_points = [((.04,.62),(.07,-.13)), ((.07,-.08),(.67,-.26)),
                           ((.67,-.26),(.67,-.80)), ((.04,.43),(.56,.02)),
                           ((-.43,-.34),(.60,-.34)), ((-.43,-.32),(-.43,-.79))]
        icon.add(head, *[Line(point(*a),point(*b),color=IVORY,stroke_width=9) for a,b in limb_points])
    if kind == "recent":
        icon.add(*[slab(w, .25, MINT, .54, .08).move_to(point(0, y0))
                   for w,y0 in ((1.62,.59),(1.18,.02),(1.38,-.55))])
    icon.shift(UP * .47)
    g = VGroup(card, icon)
    if label:
        name = {"sleep": "Deep sleep", "active": "Active\nwakefulness",
                "quiet":"Quiet rest", "recent":"Recent\nexperience"}[kind]
        g.add(T(name, size=32, color=IVORY, line_spacing=.85).move_to(DOWN * 1.31))
    return g.shift(point(x,y))


def tray():
    return slab(12.55, 5.10, "#435770", .33, .26).move_to(point(0,.18))


def comparison():
    sleep = condition_tile("sleep", -4.18)
    active = condition_tile("active", 0)
    rest = condition_tile("quiet", 4.18)
    arrow = Arrow(point(-1.78,.55), point(-2.39,.55), buff=0, color=MINT, stroke_width=8,
                  max_tip_length_to_length_ratio=.45)
    return sleep, active, rest, arrow


def predict_question():
    question = question_card(QUESTION, size=38, color=IVORY, y=-3.09)
    backing = slab(question.width + .65, .74, CYAN, .40, .17).move_to(question)
    return VGroup(backing, question)


class S00Hook(SpokenScene):
    def construct(self):
        left, right = practice_pair()
        keys_only = keyboard(tint=AMBER, hands=False)
        focus = attention(keys_only.keys, .19)
        tile1 = trace_card(2.57, 3.74).move_to(point(-1.51,-.12))
        tile2 = trace_card(2.57, 3.74).move_to(point(1.51,-.12))
        link = Line(tile1.get_right(), tile2.get_left(), color=MINT, stroke_width=6)
        self.add(bench(), scope_tag(size=28, color=IVORY), keys_only)
        self.at("memory reshapes experience")
        self.play(Create(focus), run_time=.70)
        self.play(FadeOut(keys_only[1:], shift=RIGHT*.18),
                  ReplacementTransform(keys_only.plate, tile1), Transform(focus, attention(tile1)),
                  run_time=1.10)
        self.play(FadeOut(focus), GrowFromCenter(link), FadeIn(tile2, shift=RIGHT*.15), run_time=.85)
        self.at("why remember skills")
        self.play(ReplacementTransform(tile1, left.plate), ReplacementTransform(tile2, right.plate),
                  FadeOut(link), run_time=1.13)
        self.play(FadeIn(left[1:], scale=.86), FadeIn(right[1:], scale=.86), run_time=1.10)
        self.at("you can type")
        press_keys(self, left, 3.12)
        self.at("recalling a particular")
        bracket = attention(right.plate, .11)
        self.play(Create(bracket), right.plate.animate.set_fill(MINT, opacity=.46), run_time=1.42)
        self.at("is a different job")
        self.play(FadeOut(bracket), right.plate.animate.set_fill(MINT, opacity=.26), run_time=.92)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Memory Encoding, Architecture and Biological Consolidation"
    TITLE = "Memory Systems and Consolidation"

    def construct(self):
        keys, frame = practice_pair()
        self.add(bench(), keys, frame, scope_tag(size=28, color=IVORY))
        title = T(self.TITLE, size=53, font=TITLE_FONT).move_to(UP * 2.99)
        self.play(FadeIn(title), run_time=.45)
        press_keys(self, keys, 1.24, (9, 13, 18))
        self.wait(.31)


class S02MemoryBranches(SpokenScene):
    def construct(self):
        keys, frame = practice_pair()
        practiced = photo("practice")
        self.add(bench(), keys, frame, scope_tag(size=28, color=IVORY))
        self.at("memory can show up")
        self.play(FadeOut(frame.picture), run_time=.48)
        self.play(FadeIn(practiced.picture, shift=UP * .16), run_time=1.63)
        self.at("facts and events")
        facts = facts_label()
        self.play(FadeIn(facts, shift=DOWN * .10), run_time=.75)
        self.at("explicit memories")
        explicit = heading("Explicit memory", MINT, x=3.13)
        self.play(FadeIn(explicit), run_time=.80)
        self.at("a learned skill")
        press_keys(self, keys, 3.85, (9, 13, 17, 10, 19))
        self.at("implicit memory")
        self.play(FadeIn(heading("Implicit memory", MINT, x=-3.13)),
                  keys.plate.animate.set_fill(MINT, opacity=.41), run_time=1.22)
        self.finish()


class S03SemanticLinks(SpokenScene):
    def construct(self):
        keys, frame = practice_pair("practice")
        keys.plate.set_fill(MINT, opacity=.41)
        bread, butter, link, parked, bracket = semantic_world()
        facts = facts_label()
        explicit = heading("Explicit memory", MINT, x=3.13)
        implicit = heading("Implicit memory", MINT, x=-3.13)
        self.add(bench(), keys, frame, facts, explicit, implicit, scope_tag(size=28, color=IVORY))
        self.at("a model called")
        self.play(FadeOut(VGroup(facts, explicit, implicit)), run_time=.40)
        self.play(ReplacementTransform(keys, parked), ReplacementTransform(frame, bread[0]),
                  GrowFromCenter(butter[0]), run_time=1.34)
        self.at("links concepts")
        self.play(Create(link), FadeIn(bread[1]), FadeIn(butter[1]), run_time=1.08)
        self.play(FadeIn(bread[2]), FadeIn(butter[2]), run_time=.55)
        self.add(bread, butter)
        title = heading("Semantic network model", x=-.92)
        self.play(FadeIn(title), run_time=.60)
        self.at("thinking of bread")
        self.play(Create(bracket), run_time=1.02)
        self.at("briefly activate")
        impulse = Dot(link.get_start(), radius=.13, color=CYAN)
        self.play(MoveAlongPath(impulse, link, rate_func=linear), run_time=1.66)
        self.play(FadeOut(impulse), butter[0].animate.set_fill(MINT, opacity=.50), run_time=.56)
        self.at("related words")
        self.play(butter[0].animate.set_fill(MINT, opacity=.26),
                  Transform(bracket, attention(butter[0])), run_time=1.32)
        self.at("speed recognition")
        self.play(butter[1].animate.scale(1.23), run_time=1.13)
        self.at("semantic priming")
        self.play(FadeIn(caption("Semantic priming", size=35, color=MINT, y=-2.86)),
                  butter[1].animate.scale(1/1.23), bread[0].animate.set_fill(MINT, opacity=.10),
                  FadeOut(bracket), run_time=1.53)
        self.finish()


class S03ToBrain(NarratedScene):
    def construct(self):
        bread, butter, link, parked, _ = semantic_world()
        title = heading("Semantic network model", x=-.92)
        priming = caption("Semantic priming", size=35, color=MINT, y=-2.86)
        meeting = hm_photo("meeting")
        brain = hm_brain()
        bread[0].set_fill(MINT, opacity=.10)
        self.add(bench(), bread, butter, link, parked, title, priming, scope_tag(size=28, color=IVORY))
        self.play(FadeOut(VGroup(title, priming, parked, bread[2], butter[2])), run_time=.65)
        self.play(FadeOut(VGroup(bread[:2], butter[:2], link), shift=UP*.69, scale=.70),
                  FadeIn(brain, scale=.69, shift=UP*.42), run_time=2.25)
        self.play(FadeIn(meeting[0:3], shift=LEFT*.72), run_time=1.65)
        self.play(FadeIn(meeting.picture, shift=UP*.13), run_time=1.45)


class S04Hm(SpokenScene):
    def construct(self):
        brain, meeting = hm_brain(), hm_photo("meeting")
        patient = heading("Patient H.M.", x=2.96)
        region = medial_marks().scale(1.09, about_point=ORIGIN).shift(point(-2.44,.18))
        look = attention(meeting.plate)
        distractor = slab(2.54, .86, IVORY, .29).move_to(point(3.10,-2.56))
        self.add(bench(), brain, meeting, scope_tag(size=28, color=IVORY))
        self.at("for the brain's role")
        self.play(Create(look), run_time=1.30)
        self.at("consider patient")
        self.play(FadeIn(patient), meeting.plate.animate.set_fill(IVORY, opacity=.39), run_time=.90)
        self.at("after surgery")
        self.play(FadeOut(look), meeting.plate.animate.set_fill(IVORY, opacity=.26),
                  brain[1:3].animate.set_fill(IVORY, opacity=.41), run_time=1.31)
        self.at("both inner temporal")
        self.play(LaggedStart(*[Create(m) for m in region], lag_ratio=.32), run_time=1.38)
        self.at("severe difficulty forming")
        self.play(region.animate.set_fill(CYAN, opacity=.10),
                  brain[1:3].animate.set_fill(IVORY, opacity=.27), run_time=1.83)
        self.at("after a distraction")
        self.play(FadeIn(distractor), Create(look), meeting.field.animate.set_fill(BENCH), run_time=.42)
        self.play(Transform(look, attention(distractor)), run_time=.74)
        self.at("forget meeting")
        self.play(FadeOut(meeting.picture), Transform(look, attention(meeting.plate)),
                  meeting.field.animate.set_fill(PAPER), run_time=.96)
        self.play(FadeOut(VGroup(look, distractor, patient)), run_time=.75)
        self.finish()


class S05DistinctCircuits(SpokenScene):
    def construct(self):
        old_brain, old_photo = hm_brain(), hm_photo("blank")
        old_regions = medial_marks().scale(1.09, about_point=ORIGIN).shift(point(-2.44,.18))
        old_regions.set_fill(CYAN, opacity=.10)
        brain, keys, meeting, skill, event = circuit_world()
        regions = medial_marks().scale(.91, about_point=ORIGIN).shift(UP*.16)
        regions.set_fill(CYAN, opacity=.10)
        hip = hippocampal_marks().scale(.91, about_point=ORIGIN).shift(UP*.16)
        med_label = heading("Medial temporal lobes", CYAN)
        hip_label = heading("Hippocampus", MINT)
        striatum = Ellipse(width=1.16,height=.66,color=CYAN,stroke_width=3,
                           fill_color=CYAN,fill_opacity=.27).move_to(point(-1.02,.72))
        cerebellum = Ellipse(width=1.33,height=.53,color=CYAN,stroke_width=3,
                             fill_color=CYAN,fill_opacity=.27).move_to(point(-.48,-1.76))
        str_label = heading("Striatum", x=-4.25, y=2.32)
        cer_label = heading("Cerebellum", x=2.21, y=-2.72)
        str_lead = Line(point(-3.40,2.00), point(-1.54,.88), color=CYAN, stroke_width=2)
        cer_lead = Line(point(.86,-2.58), point(.03,-1.91), color=CYAN, stroke_width=2)
        self.add(bench(), old_brain, old_photo, old_regions, scope_tag(size=28,color=IVORY))
        self.at("those inner regions")
        self.play(ReplacementTransform(old_brain, brain), ReplacementTransform(old_regions, regions),
                  ReplacementTransform(old_photo, meeting[:3]), run_time=1.86)
        self.at("medial temporal lobes")
        self.play(FadeIn(med_label), run_time=.71)
        self.at("they include")
        self.play(Create(hip), regions.animate.set_fill(CYAN, opacity=.42), run_time=.82)
        self.at("the hippocampus")
        self.play(swap(med_label, hip_label, .78))
        self.at("help form new")
        self.play(Create(event), meeting.field.animate.set_fill("#46586B"), run_time=1.50)
        self.at("facts and events")
        self.play(FadeIn(meeting.picture), meeting.field.animate.set_fill(PAPER), run_time=.90)
        self.play(FadeOut(VGroup(regions, hip_label)), run_time=.55)
        self.at("the striatum")
        self.play(FadeIn(striatum), FadeIn(str_label), Create(str_lead), run_time=.62)
        self.at("and cerebellum")
        self.play(FadeIn(cerebellum), FadeIn(cer_label), Create(cer_lead), run_time=.64)
        self.at("support motor skills")
        self.play(Create(skill), FadeIn(keys, shift=RIGHT*.55), run_time=1.74)
        self.at("different circuits")
        self.play(FadeOut(VGroup(str_label,cer_label,str_lead,cer_lead,striatum,cerebellum,hip)), run_time=.75)
        self.play(skill.animate.set_stroke(width=11), event.animate.set_stroke(width=11),
                  keys.plate.animate.set_fill(MINT, opacity=.48),
                  meeting.plate.animate.set_fill(MINT, opacity=.48), run_time=1.69)
        self.at("circuits can change")
        self.play(skill.animate.set_stroke(width=7), event.animate.set_stroke(width=7),
                  keys.plate.animate.set_fill(MINT, opacity=.26),
                  meeting.plate.animate.set_fill(MINT, opacity=.26), run_time=2.25)
        self.finish()


class S05IntoJunction(NarratedScene):
    def construct(self):
        brain, keys, meeting, skill, event = circuit_world()
        section = skill[0].get_end()
        local = junction()
        self.add(bench(), brain, keys, meeting, skill, event, scope_tag(size=28,color=IVORY))
        self.play(FadeOut(keys, shift=LEFT*.48), FadeOut(meeting, shift=RIGHT*.48),
                  FadeOut(event), run_time=1.45)
        self.play(FadeOut(skill[1]), skill[0].animate.set_stroke(width=11), run_time=.90)
        self.play(FadeOut(brain, scale=1.24), FadeOut(skill[0], scale=1.21),
                  FadeIn(local, scale=.56, shift=-section*.34), run_time=3.65)


def small_junction():
    return junction().scale(.46).move_to(point(-3.62,-.06))


def ltp_title():
    return heading("Long-term potentiation", MINT, x=-2.23, size=35)


def response_labels():
    return heading("Earlier", IVORY, x=1.05, y=-2.1, size=31), heading("Later", MINT, x=4.25, y=-2.1, size=31)


class S06Synapses(SpokenScene):
    def construct(self):
        local = junction()
        plot, before, after = response_area()
        earlier, later = response_labels()
        consolidated = heading("Consolidation", MINT)
        space = heading("Synapse", IVORY, y=-2.62)
        rabbit = heading("Rabbit hippocampus", IVORY)
        self.add(bench(), local, scope_tag(size=28,color=IVORY))
        self.at("that gradual stabilization")
        self.play(
            FadeIn(consolidated),
            *[cell[-1].animate.set_stroke(width=13) for cell in local],
            *[cell[0].animate.set_fill(IVORY, opacity=.43) for cell in local],
            run_time=2.16,
        )
        self.at("zoom in on")
        self.play(FadeOut(consolidated), local.animate.scale(1.065), run_time=.64)
        self.at("a synapse")
        self.play(FadeIn(space), run_time=.66)
        self.at("connection between cells")
        self.play(*[cell[-1].animate.set_stroke(width=8) for cell in local],
                  *[cell[0].animate.set_fill(IVORY, opacity=.29) for cell in local], run_time=1.29)
        self.at("rabbit hippocampus")
        self.play(FadeOut(space), FadeIn(rabbit), Transform(local, small_junction()), run_time=1.25)
        self.at("brief bursts")
        pulse_marks = VGroup(*[
            Line(point(-6.40+i*.115,.08), point(-6.40+i*.115,.49), color=CYAN, stroke_width=5)
            for i in range(7)
        ])
        self.play(
            Succession(FadeIn(pulse_marks, run_time=.20), pulse_marks.animate.shift(RIGHT*.88),
                       FadeOut(pulse_marks, run_time=.2)),
            Succession(Create(plot, run_time=.65), Create(before, run_time=.85), FadeIn(earlier, run_time=.3)),
            run_time=2.15,
        )
        self.at("strengthened later responses")
        self.play(Create(after), run_time=1.50)
        self.play(FadeIn(later), run_time=.60)
        self.at("this lasting boost")
        self.play(after.animate.set_stroke(width=7), run_time=1.35)
        self.at("long -term potentiation")
        self.play(swap(rabbit, ltp_title(), 1.15))
        self.at("connecting it to")
        self.play(FadeIn(memory_token((3.95,2.44), "Memory"), shift=LEFT*.30), run_time=1.55)
        self.at("requires further testing")
        self.play(FadeIn(caption("Requires further testing", size=32, y=-2.89)), run_time=1.0)
        self.finish()


class S07LocalStabilization(SpokenScene):
    def construct(self):
        small, large = small_junction(), junction().scale(.73).move_to(point(-1.73,.28))
        plot, before, after = response_area()
        after.set_stroke(width=7)
        notes = VGroup(ltp_title(), *response_labels(), memory_token((3.95,2.44), "Memory"),
                       caption("Requires further testing", size=32, y=-2.89))
        clock, short, long, hub = clock_face()
        hours = heading("Hours", x=4.44, y=-1.79, size=32)
        synaptic = heading("Synaptic consolidation", MINT)
        brain, inner, outer, links = network()
        self.add(bench(), small, plot, before, after, notes, scope_tag(size=28,color=IVORY))
        self.at("strengthened connections")
        self.play(FadeOut(VGroup(plot, before, after, notes)), run_time=.40)
        self.play(Transform(small, large), run_time=1.85)
        self.at("within hours")
        self.play(FadeIn(clock), run_time=.52)
        self.play(Rotate(long, -TAU*.83, about_point=hub), Rotate(short, -TAU*.16, about_point=hub),
                  FadeIn(hours), run_time=1.66)
        self.at("synaptic consolidation")
        self.play(FadeIn(synaptic),
                  *[cell[0].animate.set_fill(IVORY, opacity=.42) for cell in small], run_time=1.36)
        self.at("memories for events")
        self.play(FadeOut(VGroup(synaptic, clock, hours)), run_time=.68)
        self.at("whole networks")
        self.play(FadeOut(small, target_position=inner.get_center(), scale=.17),
                  FadeIn(inner), FadeIn(brain, scale=.86), run_time=1.66)
        self.at("how do those networks")
        self.play(Create(links[0]), FadeIn(outer), run_time=1.28)
        self.finish()


class S07LocalToNetwork(NarratedScene):
    def construct(self):
        brain, inner, outer, links = network()
        self.add(bench(), brain, inner, outer, links[0], scope_tag(size=28,color=IVORY))
        for link in links[1:]:
            link.set_stroke(opacity=1, width=10)
        self.play(Create(links[1]), inner.animate.set_fill(MINT, opacity=.67), run_time=1.67)
        self.play(LaggedStart(Create(links[2]), Create(links[3]), lag_ratio=.47),
                  outer.animate.set_fill(MINT, opacity=.78), run_time=3.28)
        self.play(inner.animate.set_fill(MINT, opacity=.34),
                  outer.animate.set_fill(MINT, opacity=.34),
                  *[links[i].animate.set_stroke(opacity=.72, width=5 if i < 3 else 4)
                    for i in (1, 2, 3)], run_time=1.05)


class S08NetworkReorganization(SpokenScene):
    def construct(self):
        brain, inner, outer, links = network()
        days = heading("Days to years", x=3.89, y=1.91, size=34)
        systems = heading("Systems\nconsolidation", MINT, x=4.13, y=2.24, size=35)
        hip = heading("Hippocampus", x=-3.00, y=-2.62, size=31)
        cortex = heading("Cortex", x=-5.47, y=2.45, size=31)
        hip_lead = Line(point(-3.00,-2.32), point(-2.93,-.98), color=IVORY, stroke_width=2)
        cortex_lead = Line(point(-4.83,2.10), point(-3.93,1.73), color=IVORY, stroke_width=2)
        settled_route = links[2].copy()
        fact = memory_token((4.14,.10), "Older facts")
        event = photo("practice", (4.18,.12), .57)
        less = heading("Older facts\nmay rely less", MINT, x=4.18, y=-1.97, size=33)
        still = heading("Events may\nstill depend", MINT, x=4.18, y=-1.97, size=33)
        self.add(bench(), brain, inner, outer, links, scope_tag(size=28,color=IVORY))
        self.at("days to years")
        self.play(FadeIn(days), brain[1].animate.set_fill(IVORY, opacity=.39), run_time=1.16)
        self.at("linking hippocampus")
        self.play(FadeIn(hip), Create(hip_lead), inner.animate.set_fill(MINT, opacity=.62), run_time=.81)
        self.at("and cortex")
        self.play(FadeIn(cortex), Create(cortex_lead), outer.animate.set_fill(MINT, opacity=.73), run_time=1.73)
        self.at("can reorganize")
        self.play(links[0].animate.set_stroke(opacity=.39, width=4),
                  Transform(links[2], reorganized_route()),
                  brain[1].animate.set_fill(IVORY, opacity=.27), run_time=1.62)
        self.at("system's consolidation")
        self.play(swap(days, systems, .93))
        self.play(FadeOut(VGroup(hip,hip_lead,cortex,cortex_lead)), run_time=.58)
        self.at("some accounts propose")
        self.play(FadeIn(fact, shift=UP*.23), run_time=1.15)
        self.at("older factual knowledge")
        self.play(outer.animate.set_fill(MINT, opacity=.73),
                  links[2].animate.set_stroke(width=11), run_time=1.45)
        self.at("depends less")
        self.play(FadeIn(less), inner.animate.set_fill(MINT, opacity=.24),
                  fact[0].animate.set_fill(MINT, opacity=.49),
                  *[links[i].animate.set_stroke(opacity=.24, width=3.5) for i in (0, 1, 3)],
                  run_time=1.46)
        self.at("other accounts propose")
        self.play(FadeOut(VGroup(fact,less)), run_time=.54)
        self.play(FadeIn(event, shift=UP*.19), run_time=.96)
        self.at("memories of events")
        self.play(inner.animate.set_fill(MINT, opacity=.61),
                  links[0].animate.set_stroke(opacity=1, width=9), run_time=1.06)
        self.at("still depend on it")
        self.play(FadeIn(still), links[0].animate(rate_func=there_and_back).set_stroke(width=15),
                  run_time=.71)
        self.play(FadeOut(VGroup(still,event,systems)), inner.animate.set_fill(MINT, opacity=.34),
                  outer.animate.set_fill(MINT, opacity=.34),
                  Transform(links[2], settled_route),
                  *[links[i].animate.set_stroke(opacity=.72,width=5 if i<3 else 4)
                    for i in (0, 1, 3)], run_time=1.41)
        self.finish()


class S09Reactivation(SpokenScene):
    def construct(self):
        brain, inner, outer, links = network()
        recent = condition_tile("recent", 4.18)
        sleep = condition_tile("sleep", 4.18)
        reactivation = heading("Reactivation", MINT, x=-1.68, y=-2.60)
        possible = heading("May support\nreorganization", MINT, x=-1.59, y=-2.86)
        self.add(bench(), brain, inner, outer, links, recent, scope_tag(size=28,color=IVORY))
        self.at("during deep sleep")
        self.play(route_pattern(links, 1.20), run_time=1.27)
        self.play(swap(recent, sleep, .60))
        self.at("can recur across")
        self.play(route_pattern(links, 1.95),
                  inner.animate.set_fill(MINT, opacity=.69),
                  outer.animate.set_fill(MINT, opacity=.72), run_time=2.48)
        self.at("that replay")
        self.play(FadeIn(reactivation), inner.animate.set_fill(MINT, opacity=.17),
                  outer.animate.set_fill(MINT, opacity=.19), run_time=1.34)
        self.at("may help the network")
        self.play(swap(reactivation, possible, .75))
        self.play(Transform(links[2], reorganized_route()),
                  inner.animate.set_fill(MINT, opacity=.34),
                  outer.animate.set_fill(MINT, opacity=.49), run_time=1.58)
        self.at("the comparison matters")
        self.play(FadeOut(possible), run_time=1.15)
        self.play(FadeOut(VGroup(brain,inner,outer,links)), run_time=1.43)
        self.finish()


class S09SetComparison(NarratedScene):
    def construct(self):
        sleep = condition_tile("sleep",4.18)
        active = condition_tile("active",0,label=False)
        table = tray()
        focus = attention(condition_tile("sleep",-4.18)[0], .12)
        self.add(bench(), sleep, scope_tag(size=28,color=IVORY))
        self.play(FadeIn(table), run_time=1.20)
        self.bring_to_front(sleep)
        self.play(sleep.animate.shift(LEFT*8.36), run_time=2.47)
        self.play(Create(focus), run_time=.82)
        self.play(GrowFromPoint(active[0], point(0,-1.86)), run_time=1.51)


class S10Predict(SpokenScene):
    def construct(self):
        sleep, active, rest, arrow = comparison()
        focus = attention(sleep[0], .12)
        self.add(bench(), tray(), sleep, active[0], focus, scope_tag(size=28,color=IVORY))
        self.at("suppose people who slept")
        self.play(FadeIn(active[1], shift=UP*.2), run_time=1.45)
        self.at("remember more")
        self.play(GrowArrow(arrow), sleep[0].animate.set_fill(MINT, opacity=.51), run_time=1.53)
        self.at("compares sleep with")
        self.play(FadeOut(focus), run_time=.66)
        self.at("active wakefulness")
        self.play(FadeIn(active[2]), active[0].animate.set_fill(IVORY, opacity=.42), run_time=1.30)
        self.at("can the same result")
        rest[0].save_state()
        rest[0].stretch(.78, 0).shift(RIGHT*.40)
        self.play(rest[0].animate.restore(), run_time=1.63)
        self.at("equally long stretch")
        self.play(FadeIn(rest[1]), run_time=1.13)
        self.at("quiet rest")
        self.play(FadeIn(rest[2]), run_time=.47)
        self.play(FadeIn(predict_question()),
                  rest[0].animate.set_fill(CYAN, opacity=.30), run_time=1.14, rate_func=linear)
        self.finish()


def predict_end():
    sleep, active, rest, arrow = comparison()
    sleep[0].set_fill(MINT, opacity=.51)
    active[0].set_fill(IVORY, opacity=.42)
    rest[0].set_fill(CYAN, opacity=.30)
    return sleep, active, rest, arrow


class S11PredictPause(Scene):
    def construct(self):
        config.background_color = BG
        self.camera.background_color = BG
        self.add(bench(), tray(), *predict_end(), predict_question(), scope_tag(size=28,color=IVORY))
        self.wait(4.5)


def comparison_end():
    sleep = condition_tile("sleep",-4.18)
    rest = condition_tile("quiet",0)
    bracket = attention(VGroup(sleep[0],rest[0]), .12)
    mixed = heading("Mixed evidence", CYAN, y=-3.03, x=-1.10, size=35)
    return sleep, rest, bracket, mixed


class S12SleepComparison(SpokenScene):
    def construct(self):
        sleep, active, rest, arrow = predict_end()
        question = predict_question()
        pair = attention(VGroup(sleep[0], active[0]), .12)
        _, _, end_bracket, mixed = comparison_end()
        helps = heading("Sleep often helps", MINT, x=-1.10, y=-3.03, size=35)
        brain = brain_at((3.97,.12),.73).fade(.74)
        self.add(bench(), tray(), sleep, active, rest, arrow, question, scope_tag(size=28,color=IVORY))
        self.at("you do need")
        self.play(FadeOut(question), rest[0].animate.set_fill(CYAN, opacity=.47),
                  active[0].animate.set_fill(IVORY, opacity=.26), run_time=.62, rate_func=linear)
        self.at("after quiet rest")
        rest_focus = attention(rest[0], .11)
        self.play(Create(rest_focus), sleep[0].animate.set_fill(IVORY, opacity=.26), run_time=1.21)
        self.at("sleep often helps")
        self.play(FadeOut(rest_focus), Create(pair),
                  rest[0].animate.set_fill(IVORY, opacity=.26),
                  sleep[0].animate.set_fill(MINT, opacity=.51), run_time=.84)
        self.play(FadeIn(helps), run_time=.60)
        self.at("facts and events")
        self.play(Indicate(arrow, color=MINT, scale_factor=1.35), run_time=1.25)
        self.at("staying active")
        self.play(FadeOut(helps), active[0].animate.set_fill(IVORY, opacity=.40), run_time=.60)
        self.at("the evidence is mixed")
        self.play(FadeOut(VGroup(arrow,active,pair)), run_time=.53)
        self.at("mixed when")
        self.play(FadeIn(mixed), rest.animate.shift(LEFT*4.18),
                  sleep[0].animate.set_fill(IVORY, opacity=.26), run_time=1.24)
        self.play(Create(end_bracket), FadeIn(brain), run_time=.72)
        self.finish()


class S12BackToBench(NarratedScene):
    def construct(self):
        sleep, rest, bracket, mixed = comparison_end()
        table = tray()
        keys, frame = practice_pair("practice")
        brain = brain_at((3.97,.12),.73).fade(.74)
        self.add(bench(), table, sleep, rest, brain, bracket, mixed, scope_tag(size=28,color=IVORY))
        self.play(FadeOut(VGroup(bracket,mixed)), run_time=.70)
        self.play(FadeOut(VGroup(table,sleep,rest), shift=UP*.68, scale=.62), run_time=2.15)
        self.play(FadeOut(brain, shift=LEFT*1.25), FadeIn(keys, shift=RIGHT*.58),
                  FadeIn(frame, shift=LEFT*.58), run_time=3.15)


class S13Return(SpokenScene):
    def construct(self):
        keys, frame = practice_pair("practice")
        brain, small_keys, small_photo, skill, event = circuit_world("practice")
        self.add(bench(), keys, frame, scope_tag(size=28,color=IVORY))
        self.at("learning to type")
        press_keys(self, keys, 1.52, (9,13))
        self.at("remembering an afternoon")
        frame_focus = attention(frame.plate)
        self.play(Create(frame_focus), run_time=.76)
        self.at("different circuits")
        self.play(FadeOut(frame_focus), ReplacementTransform(keys,small_keys),
                  ReplacementTransform(frame,small_photo), GrowFromCenter(brain), run_time=1.68)
        self.at("a lasting memory")
        self.play(Create(skill), small_keys.plate.animate.set_fill(MINT, opacity=.49), run_time=1.44)
        self.at("which circuits support it")
        self.play(Create(event), small_photo.plate.animate.set_fill(MINT, opacity=.49), run_time=1.12)
        self.at("how they change")
        self.play(skill.animate.set_stroke(width=10), event.animate.set_stroke(width=10),
                  small_keys.plate.animate.set_fill(MINT, opacity=.34),
                  small_photo.plate.animate.set_fill(MINT, opacity=.34), run_time=1.41)
        self.finish()


class S14End(EndCard):
    LINE = "Memory uses distinct circuits and stabilizes at multiple scales."
