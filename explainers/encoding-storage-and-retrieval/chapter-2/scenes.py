"""Making Memories Stick, chapter 2 of Memory Systems.

Colour map from the chapter 1 storyboard: amber sensory traces, teal
working memory, blue explicit memory, green implicit memory, red fading
or rereading, gold meaning links and active recall.
"""
from bp_parts import *

AMBER = "#F5BA60"
SENSORY_X, WORK_X, LONG_X = -4.53, -0.63, 3.78
UPPER_Y, LOWER_Y = 1.28, -1.28
LESSON_TITLE = "Memory Systems: Encoding, Storage and Retrieval"
FILM_TITLE = "Making Memories Stick"
STUDY = "Roediger & Karpicke (2006)"
QUESTION = "Who recalled more?"
QUESTION_CARD = dict(y=3.48, size=38, color=TEXT)
ROW_X = (-1.45, 0.47, 2.39, 4.31)
BAR_SCORES = (61, 40)
FOCUS_WORK, FOCUS_STORE = -2.72, 2.72
ANCHOR = (2.18, -0.02, 0)
CONCEPTS = ((4.10, 1.01, 0), (4.28, -0.18, 0), (3.83, -1.39, 0))
OWN_LIFE = (2.59, 1.12, 0)
WORK_IDEA = (-2.36, -0.02, 0)
MAP_WORK_IDEA = (WORK_X, 0.93, 0)
MAP_STORED_IDEA = (3.27, 0.84, 0)


def label(words, x, y, size=30, color=TEXT):
    return T(words, size, color).move_to([x, y, 0])


def plate(width, height, x, y, color, ink=0.48, stroke=2.5):
    return RoundedRectangle(
        width=width, height=height, corner_radius=0.2,
        stroke_color=color, stroke_width=stroke, fill_color=color, fill_opacity=ink,
    ).move_to([x, y, 0])


def trace(point, color, radius=0.18, ink=0.85):
    return Circle(
        radius=radius, color=color, stroke_width=3, fill_color=color, fill_opacity=ink
    ).move_to(point)


def route(*points, color=GOLD, width=5):
    return VMobject(stroke_color=color, stroke_width=width).set_points_smoothly(points)


def travel(scene, token, path, seconds):
    scene.play(MoveAlongPath(token, path), run_time=seconds, rate_func=smooth)


def map_panel(x, y, w, h, color, opacity):
    """Chapter 1's unchanged map geometry and panel treatment."""
    return RoundedRectangle(
        corner_radius=0.23, width=w, height=h, stroke_color=color,
        stroke_opacity=0.7, stroke_width=2, fill_color=color, fill_opacity=opacity,
    ).move_to([x, y, 0])


def memory_token(x, y, color, shape, height):
    return shape.scale_to_fit_height(height).set_stroke(color, width=2.2).set_fill(
        color, opacity=0.7
    ).move_to([x, y, 0])


def memory_map():
    """The same sensory zone, workbench and split chambers as chapter 1."""
    sensory = VGroup(
        map_panel(SENSORY_X, 0, 3.27, 4.98, AMBER, 0.24),
        label("Sensory memory", SENSORY_X, 1.91, 26, AMBER),
        VGroup(
            memory_token(-5.37, 0.97, AMBER, Triangle(), 0.48),
            memory_token(-4.48, 0.31, AMBER, Circle(), 0.37),
            memory_token(-5.31, -0.39, AMBER, Circle(), 0.53),
            memory_token(-4.78, -1.29, AMBER, Triangle(), 0.45),
            memory_token(-3.69, -0.88, AMBER, Triangle(), 0.40),
        ),
    )
    bench = VGroup(
        map_panel(WORK_X, 0, 3.32, 4.98, TEAL, 0.27),
        label("Working memory", WORK_X, 1.91, 28, TEAL),
        VGroup(*[memory_token(x, y, TEAL, Square().rotate(PI / 4), 0.41)
                 for x in (-1.25, -0.01) for y in (0.52, -0.6)]),
    )
    explicit = VGroup(
        map_panel(LONG_X, UPPER_Y, 4.48, 2.38, BLUE, 0.24),
        label("Explicit memory", LONG_X, UPPER_Y + 0.72, 30, BLUE),
    )
    implicit = VGroup(
        map_panel(LONG_X, LOWER_Y, 4.48, 2.38, GREEN, 0.15),
        label("Implicit memory", LONG_X, LOWER_Y + 0.72, 30, GREEN),
    )
    return VGroup(sensory, bench, explicit, implicit)


def focused_map():
    """Chapter 1's bridge close-up, with the working and explicit labels restored."""
    return VGroup(
        VGroup(map_panel(FOCUS_WORK, 0, 4.74, 4.82, TEAL, 0.27),
               label("Working memory", FOCUS_WORK, 1.90, 32, TEAL)),
        VGroup(map_panel(FOCUS_STORE, 0, 4.74, 4.82, BLUE, 0.24),
               label("Explicit memory", FOCUS_STORE, 1.90, 32, BLUE)),
    )


def concept_nodes(points=CONCEPTS, radius=0.34):
    return VGroup(*[trace(p, BLUE, radius, 0.95) for p in points])


def meaning_links(anchor=ANCHOR, points=CONCEPTS, width=12):
    return VGroup(*[
        Line(anchor, p, color=GOLD, stroke_width=width, buff=0.27) for p in points
    ])


def return_paths():
    return VGroup(
        route(ANCHOR, (0.0, -0.02, 0), WORK_IDEA, width=16),
        route(ANCHOR, (-0.08, 0.72, 0), WORK_IDEA, width=11),
        route(ANCHOR, (-0.08, -0.89, 0), WORK_IDEA, width=11),
    )


def idea_tile(point, color=GOLD, width=0.96, height=0.70):
    """An idea is a card, like the explicit-memory cards in chapter 1."""
    card = plate(width, height, point[0], point[1], color, 0.96)
    rules = VGroup(*[
        Line((point[0] - 0.24, point[1] + dy, 0), (point[0] + end, point[1] + dy, 0),
             color=BG, stroke_width=4)
        for dy, end in ((0.11, 0.24), (-0.11, 0.14))
    ])
    return VGroup(card, rules).set_z_index(4)


def recall_tile():
    return idea_tile(ANCHOR, width=1.48, height=1.04)


def note_card():
    card = plate(3.76, 2.38, FOCUS_WORK, -0.33, TEXT, 0.32)
    rules = VGroup(*[
        Line((FOCUS_WORK - 1.48, y, 0), (FOCUS_WORK + end, y, 0), color=TEXT, stroke_width=8)
        for y, end in ((0.38, 1.48), (-0.31, 1.22), (-1.0, 0.92))
    ])
    return VGroup(card, rules)


def reading_highlight():
    return Rectangle(width=3.10, height=0.62, stroke_width=0, fill_color=RED,
                     fill_opacity=0.96).move_to([FOCUS_WORK, 0.38, 0])


def faded_trace():
    return reading_highlight().stretch_to_fit_width(1.02).set_fill(GREY, opacity=0.46).move_to(ANCHOR)


def passage_key(color, matching):
    x, y = -3.52, -1.02
    ring = Annulus(inner_radius=0.25, outer_radius=0.48, color=color, fill_opacity=0.98,
                   stroke_width=0).move_to([x, y, 0])
    tip = x + 2.15
    points = [(x + 0.40, y + 0.16, 0), (tip, y + 0.16, 0), (tip, y - 0.41, 0),
              (tip - 0.26, y - 0.41, 0), (tip - 0.26, y - 0.15, 0)]
    if matching:
        points.extend([(tip - 0.52, y - 0.15, 0), (tip - 0.52, y - 0.40, 0),
                       (tip - 0.78, y - 0.40, 0), (tip - 0.78, y - 0.15, 0)])
    points.append((x + 0.40, y - 0.15, 0))
    stem = Polygon(*points, stroke_width=0, fill_color=color, fill_opacity=0.98)
    return VGroup(ring, stem)


class S00LinkAndHook(SpokenScene):
    def construct(self):
        world, focus = memory_map(), focused_map()
        note, highlight = note_card(), reading_highlight()
        compact_note = note.copy().scale(0.48).move_to([WORK_X, -1.64, 0])
        compact_mark = highlight.copy().scale(0.48).move_to([WORK_X, -1.30, 0])
        question = question_card("Why can easy study fade?", **QUESTION_CARD)
        self.add(world, question, compact_note, compact_mark, scope_tag())

        self.at("followed memories into")
        storage = route(MAP_WORK_IDEA, MAP_STORED_IDEA, color=TEAL, width=9)
        idea = idea_tile(MAP_WORK_IDEA, TEAL).scale(0.72)
        self.play(Create(storage), FadeIn(idea), run_time=0.75)
        travel(self, idea, storage, 1.40)

        self.at("Why can easy")
        self.play(FadeOut(VGroup(world[0], world[3], world[1][2], storage)), run_time=0.42)
        self.play(ReplacementTransform(world[1][:2], focus[0]),
                  ReplacementTransform(world[2], focus[1]),
                  ReplacementTransform(compact_note, note),
                  ReplacementTransform(compact_mark, highlight),
                  idea.animate.move_to(ANCHOR), run_time=0.95)

        self.at("Rereading highlighted notes")
        self.play(highlight.animate.move_to([FOCUS_WORK - 0.12, -0.31, 0])
                  .stretch_to_fit_width(2.84), run_time=1.85)
        self.at("smooth and effortless")
        self.play(highlight.animate.move_to([FOCUS_WORK - 0.28, -1.0, 0])
                  .stretch_to_fit_width(2.52), run_time=2.30)
        self.at("A week later")
        gone = highlight.copy().stretch_to_fit_width(2.30).set_fill(GREY, opacity=0.88).move_to(ANCHOR)
        self.play(FadeOut(idea), ReplacementTransform(highlight, gone), run_time=0.70)
        self.play(ReplacementTransform(gone, faded_trace()), run_time=2.45)
        self.finish()


class S01Title(TitleCard):
    LESSON = LESSON_TITLE
    TITLE = FILM_TITLE

    def construct(self):
        title = T(self.TITLE, 53, TEXT, font=TITLE_FONT).move_to(UP * 3.28)
        path = route(WORK_IDEA, (0.1, 0.57, 0), ANCHOR, color=TEAL)
        token = idea_tile(WORK_IDEA, TEAL).scale(0.62)
        self.add(focused_map(), note_card(), faded_trace(), scope_tag(), title, token)
        travel(self, token, path, self.narration_s)


class S02ShallowVsDeep(SpokenScene):
    def construct(self):
        world = focused_map()
        note, faint = note_card(), faded_trace()
        loop = Circle(radius=1.03, color=RED, stroke_width=13, fill_color=RED, fill_opacity=0.13)
        loop.move_to([FOCUS_WORK, -0.21, 0])
        step = idea_tile(loop.point_from_proportion(0), RED)
        shallow_link = reading_highlight().stretch_to_fit_width(1.95).stretch_to_fit_height(0.35)
        shallow_link.move_to([FOCUS_STORE, 0.98, 0])
        rules, concepts = meaning_links(), concept_nodes()
        self.add(world, note, faint, scope_tag())

        self.at("Start with encoding")
        self.play(FadeOut(faint), ReplacementTransform(note, step), run_time=1.55)
        self.play(LaggedStart(*[FadeIn(n, scale=0.5) for n in concepts], lag_ratio=0.50),
                  run_time=2.05)
        self.at("How deeply you process")
        self.play(FadeIn(loop), run_time=1.40)
        travel(self, step, loop, 1.55)

        self.at("Repeating words exactly")
        travel(self, step, loop, 1.45)
        shallow = label("Maintenance rehearsal (shallow)", 0, 3.30, 36, RED)
        self.at("maintenance rehearsal")
        self.play(FadeIn(shallow), run_time=0.56)
        self.at("shallow loop that")
        self.play(MoveAlongPath(step, loop), GrowFromEdge(shallow_link, LEFT), run_time=1.75)
        self.play(shallow_link.animate.set_fill(opacity=0.17).stretch_to_fit_width(1.21),
                  step.animate.set_opacity(0.34), run_time=1.60)

        self.at("Linking ideas to meaning")
        stored = idea_tile(ANCHOR)
        deep_origin = (FOCUS_WORK, -1.24, 0)
        new_idea = idea_tile(deep_origin)
        path = route(deep_origin, (0.09, -0.76, 0), ANCHOR)
        self.play(FadeOut(loop), FadeOut(step), FadeOut(shallow), FadeIn(new_idea),
                  run_time=0.68)
        travel(self, new_idea, path, 1.50)
        self.remove(new_idea)
        self.add(stored)
        deep = label("Elaborative rehearsal (deep)", 0, 3.30, 36, GOLD)
        self.at("elaborative rehearsal")
        self.play(FadeIn(deep), LaggedStart(*[Create(r) for r in rules], lag_ratio=0.65),
                  FadeOut(shallow_link), run_time=2.05)
        self.at("deeper level of processing")
        self.play(LaggedStart(*[n.animate.scale(1.33).set_stroke(GOLD, width=6)
                                for n in concepts], lag_ratio=0.50),
                  world[1][0].animate.set_fill(BLUE, opacity=0.32), run_time=1.65)
        self.finish()


class S03SelfRefAndCues(SpokenScene):
    def construct(self):
        world = focused_map()
        links, paths = meaning_links(), return_paths()
        stored = idea_tile(ANCHOR)
        own = trace(OWN_LIFE, BLUE, 0.43, 1)
        own_lab = label("Own life", 1.20, 1.45, 28)
        own_routes = VGroup(
            Line(OWN_LIFE, ANCHOR, buff=0.41, color=GOLD, stroke_width=10),
            Line(OWN_LIFE, CONCEPTS[0], buff=0.41, color=GOLD, stroke_width=10),
        )
        concepts = VGroup(*[n.scale(1.33).set_stroke(GOLD, width=6) for n in concept_nodes()])
        world[1][0].set_fill(BLUE, opacity=0.32)
        self.add(world, links, concepts, stored, scope_tag())

        self.at("richer retrieval pathways", lead=0.60)
        self.play(LaggedStart(*[Create(p) for p in paths], lag_ratio=0.50), run_time=2.65)
        transit = recall_tile()
        self.add(transit)
        travel(self, transit, paths[0], 1.77)
        self.at("Connecting material")
        self.play(GrowFromCenter(own), FadeIn(own_lab), FadeOut(transit), run_time=1.52)
        self.at("adds meaning")
        self.play(LaggedStart(*[Create(r) for r in own_routes], lag_ratio=0.65),
                  own.animate.scale(1.30), run_time=1.28)
        self.at("making it easier")
        own_recall = recall_tile()
        self.add(own_recall)
        travel(self, own_recall, paths[1], 2.15)
        self.play(FadeOut(own_recall), run_time=0.37)
        self.at("That is the self")
        heading = label("Self-reference effect", 0, 3.30, 36, GOLD)
        self.play(FadeIn(heading), run_time=1.25)
        self.at("What you remember")
        weak = passage_key(GREY, False)
        match = passage_key(GOLD, True)
        cue = label("Test cue", FOCUS_WORK, -1.99, 29)
        self.play(FadeOut(heading), FadeIn(weak), FadeIn(cue),
                  paths[1].animate.set_stroke(opacity=0.14),
                  paths[2].animate.set_stroke(opacity=0.14), run_time=1.28)
        self.at("test matches the way")
        self.play(ReplacementTransform(weak, match),
                  paths[1].animate.set_stroke(opacity=1),
                  paths[2].animate.set_stroke(opacity=1), run_time=1.15)
        recovered = recall_tile()
        self.add(recovered)
        travel(self, recovered, paths[0], 1.56)
        self.finish()


class S04GuidingIdeaAndMyth(SpokenScene):
    def construct(self):
        world = focused_map()
        links, paths, stored = meaning_links(), return_paths(), idea_tile(ANCHOR)
        recall = recall_tile()
        self.add(world, links, concept_nodes(), stored, scope_tag())

        self.at("Deep encoding")
        self.play(LaggedStart(*[n.animate.set_stroke(width=18) for n in links], lag_ratio=0.45),
                  run_time=1.10)
        self.at("active retrieval")
        first_path = Arrow((1.70, -0.02, 0), (-2.30, -0.02, 0), buff=0, color=GOLD,
                           stroke_width=18, max_stroke_width_to_length_ratio=5,
                           max_tip_length_to_length_ratio=0.12)
        retrieval = label("Active retrieval", 0, 3.30, 36, GOLD)
        self.play(GrowArrow(first_path), FadeIn(retrieval), FadeIn(recall), run_time=1.65)
        self.at("can consciously recall", lead=0.60)
        travel(self, recall, paths[0], 2.75)
        self.at("That second half")
        self.play(FadeOut(recall), FadeOut(first_path), FadeOut(retrieval), run_time=0.75)

        pointer = ValueTracker(0.18)
        gauge = dial(pointer, center=[FOCUS_WORK, -0.55, 0], radius=1.40, color=RED, fmt="")
        gauge_face = plate(3.85, 2.80, FOCUS_WORK, -0.30, RED, 0.26)
        myth = label("Only a gauge?", FOCUS_WORK, -1.19, 30)
        cross = Line((-3.92, 0.83, 0), (-1.55, -0.63, 0), color=RED, stroke_width=17)
        self.at("surprises many students")
        self.play(FadeIn(gauge_face), run_time=0.72)
        self.at("quizzes as gauges", lead=0.7)
        self.play(FadeIn(gauge), run_time=0.70)
        self.play(FadeIn(myth), pointer.animate.set_value(0.69), run_time=1.78)
        self.at("measure stored memory", lead=0.05)
        self.play(Create(cross), run_time=0.55)
        self.at("Pulling an idea")
        arrow = Arrow((1.70, -0.02, 0), (-2.30, -0.02, 0), buff=0, color=GOLD, stroke_width=23,
                      max_stroke_width_to_length_ratio=6, max_tip_length_to_length_ratio=0.12)
        self.play(FadeOut(myth), FadeOut(gauge), FadeOut(gauge_face), run_time=0.35)
        self.play(ReplacementTransform(cross, arrow), run_time=0.45)
        recovered = recall_tile()
        self.add(recovered)
        self.play(recovered.animate.move_to(WORK_IDEA), run_time=1.87)
        self.at("easier to recall later", lead=0.05)
        self.play(arrow.animate.set_stroke(width=30), recovered.animate.scale(1.13), run_time=1.60)
        self.finish()


def study_board():
    return plate(12.66, 5.42, 0, -0.42, GREY, 0.34)


def study_credits(y=2.66):
    return VGroup(label(STUDY, -2.95, y, 28),
                  label("Exp. 2 · 180 students", 3.32, y, 28))


def pencil(point, color=GOLD):
    body = Polygon(
        [-0.30, -0.25, 0], [-0.21, 0.01, 0], [0.17, 0.33, 0],
        [0.34, 0.14, 0], [-0.04, -0.19, 0],
        stroke_color=TEXT, stroke_width=2, fill_color=color, fill_opacity=0.95,
    )
    tip = Polygon(
        [-0.30, -0.25, 0], [-0.21, 0.01, 0], [-0.04, -0.19, 0],
        stroke_width=0, fill_color=TEXT, fill_opacity=1,
    )
    return VGroup(body, tip).move_to(point)


def study_rows():
    rows = VGroup()
    for title, y, tested in (("Reread", 1.37, False), ("Practice recall", 0.16, True)):
        periods = VGroup()
        for i, x in enumerate(ROW_X):
            recall = tested and i > 0
            block = plate(1.64, 0.90, x, y, GOLD if recall else RED, 0.50)
            if recall:
                content = pencil([x, y, 0])
            elif i == 0:
                content = label("Read", x, y, 28)
            else:
                content = VGroup(*[
                    Line((x - 0.38, y + dy, 0), (x + 0.34, y + dy, 0),
                         color=TEXT, stroke_width=3)
                    for dy in (-0.14, 0, 0.14)
                ])
            periods.add(VGroup(block, content))
        rows.add(VGroup(label(title, -4.40, y, 30), periods))
    return rows


def predicted_more(y=-2.53):
    return label("Readers predicted more", 0, y, 32, RED)


def blank_results():
    outlines = VGroup(*[
        plate(2.44, 1.12, x, -1.62, GREY, 0.53)
        for x in (-1.45, 1.45)
    ])
    return VGroup(outlines, label("1-week recall", 0, -0.75, 28))


def predict_backdrop():
    return VGroup(study_board(), study_credits(), study_rows(), blank_results(), predicted_more())


class S05PredictExp2(SpokenScene):
    def construct(self):
        world = focused_map()
        board = study_board()
        authors, sample = study_credits()
        readers, testers = study_rows()
        previous = VGroup(world, meaning_links(), concept_nodes(), idea_tile(ANCHOR), scope_tag())
        self.add(previous)

        passage = note_card().move_to([0, -0.22, 0])
        self.at("second experiment in")
        self.play(FadeOut(previous), FadeIn(board), run_time=0.55)
        self.play(FadeIn(authors), FadeIn(passage, shift=UP * 0.30), run_time=1.32)
        self.at("180 undergraduates")
        self.play(FadeIn(sample), run_time=1.08)
        self.at("studied a science passage")
        self.play(ReplacementTransform(passage, readers[1][0]), run_time=1.20)
        self.at("read it four times")
        self.play(FadeIn(readers[0]), LaggedStart(*[FadeIn(cell, shift=RIGHT * 0.18)
                                                  for cell in readers[1][1:]], lag_ratio=0.65),
                  run_time=1.55)
        self.at("another read once")
        self.play(FadeIn(testers[0]), FadeIn(testers[1][0], shift=RIGHT * 0.18), run_time=1.1)
        self.at("three practice recall tests")
        self.play(LaggedStart(*[FadeIn(cell, shift=RIGHT * 0.18)
                                for cell in testers[1][1:]], lag_ratio=0.63), run_time=2.48)

        dots = VGroup(*[Dot((x, -1.90, 0), radius=0.083, color=TEXT)
                        for x in np.linspace(-2.1, 2.1, 7)])
        scale_label = label("7-point prediction scale", 0, -1.13, 28)
        prediction = predicted_more()
        self.at("Repeated readers predicted")
        self.play(FadeIn(scale_label), LaggedStart(*[GrowFromCenter(d) for d in dots], lag_ratio=0.2),
                  run_time=1.25)
        self.at("higher recall a week")
        self.play(FadeIn(prediction), run_time=0.65)
        self.at("Who actually recalled", lead=0.5)
        self.play(FadeOut(VGroup(scale_label, dots)), run_time=0.4)
        self.play(FadeIn(question_card(QUESTION, **QUESTION_CARD)), run_time=0.65)
        self.at("recalled more", lead=0.0)
        self.play(FadeIn(blank_results()), run_time=1.65, rate_func=rush_into)
        self.finish()


class S06PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(predict_backdrop(), question_card(QUESTION, **QUESTION_CARD))
        self.wait(4.5)


def score_plot():
    plot = Plot(box=(-4.89, 1.65, -1.69, 1.87), xr=(0, 3), yr=(0, 100),
                yticks=[(0, "0"), (25, "25"), (50, "50"), (75, "75"), (100, "100")],
                ylabel="% of ideas recalled", color=TEXT, size=28, label_size=28)
    plot.ylabel.shift(DOWN * 0.19 + RIGHT * 0.40)
    return plot


def score_bar(plot, index, value, color):
    x = index + 1
    base, top = plot.pt(x, 0), plot.pt(x, value)
    return Rectangle(width=1.35, height=top[1] - base[1], stroke_width=0,
                     fill_color=color, fill_opacity=0.89).move_to((base + top) / 2)


def bar_label(plot, index, color, words):
    return label(words, plot.pt(index + 1, 0)[0], -2.24, 28, color)


def score_number(plot, index, value, color):
    pos = plot.pt(index + 1, value) + UP * 0.31
    return label(f"{value}%", pos[0], pos[1], 32, color)


def score_heading():
    return label("Recall after one week", 0, 3.33, 40)


class S07RevealAndMath(SpokenScene):
    def construct(self):
        plot = score_plot()
        test, read = [score_bar(plot, i, v, col)
                      for i, (v, col) in enumerate(zip(BAR_SCORES, (GOLD, RED)))]
        testers = bar_label(plot, 0, GOLD, "Repeated\ntesting")
        readers = bar_label(plot, 1, RED, "Repeated\nreading")
        test_number = score_number(plot, 0, BAR_SCORES[0], GOLD)
        read_number = score_number(plot, 1, BAR_SCORES[1], RED)
        board, credits, rows, empty, prediction = predict_backdrop()
        self.at("The three test group")
        winner = label("The three-test group", 0, 3.48, 38, GOLD)
        winner_blocks = rows[1][1]
        for block in winner_blocks[1:]:
            block[0].set_fill(opacity=0.96)
        self.add(board, credits, rows, empty, prediction, winner)
        self.at("After one week", lead=0.4)
        self.play(FadeOut(VGroup(credits, rows, empty, prediction)), swap(winner, score_heading(), 0.65),
                  run_time=0.65)
        self.play(FadeIn(plot), FadeIn(testers), FadeIn(readers), run_time=0.52)
        self.at("testers recalled", lead=0.58)
        self.play(GrowFromEdge(test, DOWN), run_time=1.15)
        self.play(FadeIn(test_number), run_time=0.48)

        self.at("readers recalled", lead=0.65)
        self.play(GrowFromEdge(read, DOWN), run_time=1.08)
        self.play(FadeIn(read_number), run_time=0.52)
        self.at("Subtract the readers")
        math_area = plate(4.37, 3.62, 3.79, 0.30, GOLD, 0.15, stroke=0)
        explanation = label("Difference =\nTesters − Readers", 3.79, 1.41, 32)
        y_lo, y_hi = [plot.pt(0, score)[1] for score in reversed(BAR_SCORES)]
        bracket_x = 1.22
        bracket = VGroup(
            Line((bracket_x, y_lo, 0), (bracket_x, y_hi, 0), color=GOLD, stroke_width=7),
            *[Line((bracket_x - 0.13, y, 0), (bracket_x + 0.13, y, 0), color=GOLD, stroke_width=7)
              for y in (y_lo, y_hi)],
        )
        self.play(FadeIn(math_area), FadeIn(explanation, shift=UP * 0.15), Create(bracket),
                  run_time=1.3)
        self.at("61 minus 40")
        calculation = VGroup(T("61%", 38, GOLD), T("−", 38), T("40%", 38))
        calculation.arrange(RIGHT, buff=0.20).move_to([3.79, 0.18, 0])
        self.play(FadeIn(calculation[0]), run_time=0.43)
        self.play(FadeIn(calculation[1]), FadeIn(calculation[2]), run_time=0.74)
        self.at("equals 21")
        difference = label("= 21 percentage\npoints", 3.79, -0.86, 35, GOLD)
        self.play(FadeIn(difference, shift=UP * 0.18),
                  math_area.animate.set_fill(GOLD, opacity=0.28), run_time=1.38)
        self.at("Readers predicted more")
        reminder = label("Readers predicted\nmore but recalled less", 3.79, 0.57, 30)
        self.play(swap(VGroup(explanation, *calculation, difference), reminder, 1.35),
                  FadeOut(bracket), math_area.animate.set_fill(RED, opacity=0.25),
                  Indicate(read, color=RED, scale_factor=1.025), run_time=1.95)
        self.at("did not measure why")
        caveat = label("Why predictions differed\nwas not measured", 3.94, 0.57, 29)
        self.play(swap(reminder, caveat, 1.45), FadeOut(math_area))
        self.finish()


class S08TestingEffectAndFairness(SpokenScene):
    def construct(self):
        plot, board, heading = score_plot(), study_board(), score_heading()
        colors = (GOLD, RED)
        words = ("Repeated\ntesting", "Repeated\nreading")
        bars = VGroup(*[score_bar(plot, i, v, c) for i, (v, c) in enumerate(zip(BAR_SCORES, colors))])
        legends = VGroup(*[bar_label(plot, i, c, w) for i, (c, w) in enumerate(zip(colors, words))])
        values = VGroup(*[score_number(plot, i, v, c)
                          for i, (v, c) in enumerate(zip(BAR_SCORES, colors))])
        caveat = label("Why predictions differed\nwas not measured", 3.94, 0.57, 29)
        self.add(board, heading, plot, bars, legends, values, caveat)

        self.at("Notice what changed")
        read_row, test_row = study_rows()
        read_tail, test_tail = read_row[1][1:], test_row[1][1:]
        self.play(FadeOut(VGroup(heading, plot, legends, values, caveat)), run_time=0.40)
        self.play(ReplacementTransform(bars[0], test_tail), ReplacementTransform(bars[1], read_tail),
                  run_time=1.08)
        self.play(FadeIn(read_row[0]), FadeIn(test_row[0]), run_time=0.72)
        self.at("last three periods")
        self.play(Indicate(test_tail, color=GOLD, scale_factor=1.05),
                  Indicate(read_tail, color=RED, scale_factor=1.05), run_time=0.90)
        self.at("pulling ideas from memory")
        world = focused_map()
        paths = return_paths()
        arrows = VGroup(*[
            Arrow((2.69, y, 0), (-2.20, y, 0), color=GOLD, buff=0.05, stroke_width=7,
                  max_tip_length_to_length_ratio=0.19)
            for y in (0.96, -0.02, -0.94)
        ])
        self.play(FadeOut(VGroup(read_row[0], test_row[0], read_tail)), run_time=0.42)
        self.play(FadeOut(board), FadeIn(world), FadeIn(concept_nodes()), FadeIn(idea_tile(ANCHOR)),
                  ReplacementTransform(test_tail, arrows), FadeIn(scope_tag()), run_time=0.93)
        note = note_card().set_z_index(2)
        self.play(FadeOut(arrows), Create(paths[0]), FadeIn(note[0]), run_time=1.02)

        self.at("Writing down remembered ideas")
        recovered = recall_tile()
        self.add(recovered)
        travel(self, recovered, paths[0], 1.73)
        handwriting = route((FOCUS_WORK - 0.81, 0.27, 0), (FOCUS_WORK + 0.72, 0.16, 0),
                            (FOCUS_WORK - 0.55, -0.35, 0), (FOCUS_WORK + 0.66, -0.69, 0))
        pen = pencil(handwriting.get_start()).scale(1.55).set_z_index(3)
        self.play(ReplacementTransform(recovered, pen), run_time=0.39)
        self.play(
            LaggedStart(*[Create(r) for r in note[1]], lag_ratio=0.60),
            MoveAlongPath(pen, handwriting), run_time=1.34,
        )
        self.play(FadeOut(pen), run_time=0.30)
        practice = label("Retrieval practice", 0, 3.33, 38, GOLD)
        self.at("retrieval practice")
        self.play(FadeIn(practice), run_time=1.20)

        self.at("practice improves later recall")
        self.play(FadeOut(note), paths[0].animate.set_stroke(width=16), run_time=0.75)
        later = idea_tile(ANCHOR)
        self.add(later)
        travel(self, later, paths[0], 1.65)
        self.at("testing effect")
        effect = label("Testing effect", 0, 3.33, 38, GOLD)
        self.play(swap(practice, effect, 1.20), later.animate.scale(1.22), run_time=1.2)
        self.finish()


def study_pairs():
    """Each pair depicts one comparison entering the review."""
    return VGroup(*[
        VGroup(plate(1.55, 0.88, x, y, TEXT, 0.32),
               trace((x - 0.35, y, 0), RED, 0.23, 0.96),
               trace((x + 0.35, y, 0), GOLD, 0.23, 0.96))
        for x, y in ((-4.68, -0.15), (-3.45, 1.43), (-2.53, -1.45), (2.90, 1.44),
                     (4.75, -0.46), (3.29, -1.54), (0.25, -1.45))
    ])


class S09WeirdAndMeta(SpokenScene):
    def construct(self):
        board = study_board()
        pairs = study_pairs()
        pooled = plate(4.05, 2.75, 0.06, -0.06, GREY, 0.25)
        heading = label("Rowland (2014)", 0, 1.89, 32)
        meta = label("Meta-analysis\n61 studies", 0.06, -0.06, 36)
        self.add(board, pairs[0])

        self.at("One college sample")
        self.play(pairs[0].animate.move_to([-3.90, -0.17, 0]), run_time=1.55)
        self.at("checked across labs")
        self.play(LaggedStart(*[FadeIn(p, shift=UP * 0.19) for p in pairs[1:]], lag_ratio=0.55),
                  run_time=2.85)
        self.at("analysis combines results")
        self.play(FadeIn(pooled), run_time=0.56)
        # Pool the cards along paths that keep the individual comparisons visible.
        center_pair = pairs[4]
        deposits = [(0.02, 0.89, 0), (-1.12, 0.89, 0), (-1.12, -0.99, 0), (1.17, 0.89, 0),
                    (1.21, -0.06, 0), (1.17, -0.99, 0), (0.02, -0.99, 0)]
        self.play(LaggedStart(*[p.animate.scale(0.62).move_to(pos) for p, pos in zip(pairs, deposits)],
                              lag_ratio=0.24), run_time=3.16)
        self.at("review of 61 studies")
        self.play(FadeOut(center_pair), run_time=0.44)
        self.play(FadeIn(meta), FadeIn(heading), run_time=0.85)

        self.at("a reliable medium")
        finding = label("Medium testing advantage", 0, -2.18, 33, GOLD)
        self.play(FadeIn(finding), pooled.animate.set_stroke(GOLD, width=5)
                  .set_fill(GOLD, opacity=0.21), run_time=1.65)
        self.at("Benefits were larger")
        stronger = label("Larger on recall tests", 0, -2.18, 33, GOLD)
        recall = plate(3.12, 2.16, 0.06, -0.03, GOLD, 0.48)
        answer = VGroup(
            Line((-1.03, -0.34, 0), (0.19, -0.34, 0), color=TEXT, stroke_width=7),
            Line((-1.03, -0.66, 0), (-0.15, -0.66, 0), color=TEXT, stroke_width=7),
        )
        pen = pencil([0.60, 0.30, 0]).scale(1.6)
        self.play(FadeOut(VGroup(meta, pooled, *(p for p in pairs if p is not center_pair))), run_time=0.40)
        self.play(FadeIn(recall), FadeIn(pen), swap(finding, stronger, 0.80), run_time=0.80)
        self.play(Create(answer), pen.animate.shift(DOWN * 0.51 + LEFT * 0.24), run_time=1.65)

        self.at("widest after longer delays")
        longest = label("Widest after longer delays", 0, -2.18, 33, GOLD)
        clock = trace((0.06, -0.04, 0), GOLD, 1.08, 0.42)
        hand = Line((0.06, -0.04, 0), (0.06, 0.83, 0), color=TEXT, stroke_width=9)
        self.play(FadeOut(VGroup(recall, pen, answer)), swap(stronger, longest, 1.05),
                  FadeIn(clock), FadeIn(hand), run_time=1.05)
        self.play(Rotate(hand, angle=-1.5 * PI, about_point=clock.get_center()), run_time=1.37)

        # A pair of unit-width normal curves illustrates overlap at the lesson's g = 0.50.
        # The schematic has no inferred raw scores or reported distributions.
        plot = Plot(box=(-5.27, 5.27, -2.00, 1.05), xr=(-3.3, 3.8), yr=(0, 1.04),
                    xlabel="Later recall score · low to high", label_size=28)
        restudy = plot.curve(lambda z: np.exp(-z * z / 2), color=RED, width=10)
        testing = plot.curve(lambda z: np.exp(-(z - 0.50) ** 2 / 2), color=GOLD, width=10)
        keys = VGroup(label("Rereading", -2.45, 1.74, 32, RED),
                      label("Retrieval practice", 2.45, 1.74, 32, GOLD))
        self.at("Individual scores still", lead=0.70)
        self.play(FadeOut(VGroup(heading, clock, hand, longest)), run_time=0.40)
        self.play(FadeIn(plot), FadeIn(keys), FadeIn(scope_tag("Schematic")),
                  Create(restudy), Create(testing), run_time=1.75)
        self.finish()


class S10Handoff(SpokenScene):
    def construct(self):
        world = memory_map()
        right_nodes = ((4.54, 1.44, 0), (5.34, 0.91, 0), (4.88, 0.43, 0))
        links = meaning_links(MAP_STORED_IDEA, right_nodes)
        path = route(MAP_STORED_IDEA, MAP_WORK_IDEA, width=18)
        stored, nodes = idea_tile(MAP_STORED_IDEA).scale(0.82), concept_nodes(right_nodes, 0.26)
        scope = scope_tag()
        self.add(world, stored, nodes, scope)
        self.at("Studying can stick longer")
        self.play(LaggedStart(*[Create(link) for link in links], lag_ratio=0.42), run_time=2.85)
        self.at("practice pulling them")
        recall = idea_tile(MAP_STORED_IDEA)
        self.add(recall)
        self.play(Create(path), MoveAlongPath(recall, path.copy()), run_time=2.65)

        word_label = label("Letters, rhyme,\nor meaning?", LONG_X, 1.94, 29)
        preview_color = "#687585"
        card = plate(3.52, 1.02, LONG_X, 0.86, TEXT, 0.27)
        mark = label("?", LONG_X, 0.87, 60)
        self.at("Next test how judging")
        self.play(FadeOut(VGroup(*links, path, stored, nodes, world[2][1], recall)),
                  world[2][0].animate.set_fill(preview_color, opacity=0.51)
                  .set_stroke(preview_color, opacity=0.75), FadeIn(card), run_time=1.3)
        self.at("letters rhyme or meaning")
        self.play(FadeIn(word_label), Write(mark), run_time=1.75)
        self.at("surprise recognition")
        self.play(card.animate.set_fill(GOLD, opacity=0.42).set_stroke(GOLD),
                  mark.animate.scale(1.25), run_time=1.48)

        time_x = (2.45, 3.78, 5.08)
        timeline = Line((1.92, -1.23, 0), (5.64, -1.23, 0), color=TEXT, stroke_width=4)
        times = VGroup(*[VGroup(
            Line((x, -1.15, 0), (x, -1.33, 0), color=TEXT, stroke_width=3),
            label(word, x, -1.69, 28),
        ) for x, word in zip(time_x, ("5 min", "2 days", "1 week"))])
        self.at("Then compare rereading")
        self.play(FadeOut(world[3][1]),
                  world[3][0].animate.set_fill(preview_color, opacity=0.57)
                  .set_stroke(preview_color, opacity=0.85), run_time=0.75)
        blank_timeline = plate(4.19, 1.16, LONG_X, -1.42, TEXT, 0.24)
        prompt = label("?", LONG_X, -0.52, 45, GOLD)
        self.play(FadeIn(blank_timeline), Create(timeline), FadeIn(prompt), run_time=0.80)
        self.at("across five minutes")
        self.play(LaggedStart(*[FadeIn(t) for t in times], lag_ratio=0.70), run_time=2.72)
        self.finish()


class S11End(EndCard):
    LINE = "Meaning and recall practice can make facts and events last longer."
