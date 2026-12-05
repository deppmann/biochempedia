"""Genes, Circuits and Control, told through records on a dark light table."""

from bp_parts import *
from bp_style import EndCard


VIOLET = "#A888E0"
AMBER = "#F5BD61"
PAPER = "#414E60"
TABLE = "#25303F"
PAPER_EDGE = "#A4B0BF"
RAIL = "#788699"
COVER = "#202936"
CLASP_FILL = "#8065AF"
EVENT_FILL = "#17343D"
EVENT_MATCH = "#2B6670"
EPISODE_FILL = "#3588B2"
QUESTION = "Can we compare exposure?"

ROW_Y = (1.22, -1.22)
EPISODE_X = -0.60
EVENT_X = 0.98


def panel(width, height, x=0, y=0, fill=PAPER, edge=PAPER_EDGE, radius=0.15):
    return RoundedRectangle(
        width=width, height=height, corner_radius=radius, color=edge,
        stroke_width=2, fill_color=fill, fill_opacity=1,
    ).move_to([x, y, 0])


def heading(words, color=TEXT, size=36):
    return fit_text(words, max_w=11.2, size=size, color=color, min_size=28).move_to([0, 3.18, 0])


def tab(words, color, x, y, *, size=30, pad=0.19):
    return boxed_label(words, color, size=size, pad=pad, fill_opacity=0.12).move_to([x, y, 0])


def light_table():
    """The common surface and the scale cue for the diagrams on it."""
    return VGroup(panel(12.86, 5.30, fill=TABLE, edge="#53657B"), scope_tag(size=28, color=TEXT))


def reading_window(x=0, width=5.48):
    """The four corners leave the inside of both records free for their marks."""
    corners = VGroup()
    for side in (-1, 1):
        for end in (-1, 1):
            corner_x = x + side * width / 2
            corners.add(Polygon(
                *[[corner_x - side * dx, end * y, 0]
                  for dx, y in ((0.92, 2.55), (0, 2.55), (0, 2.20), (0.13, 2.20),
                                (0.13, 2.405), (0.92, 2.405))],
                stroke_width=0, fill_color=TEXT, fill_opacity=0.9,
            ))
    return corners.set_z_index(3)


def rail(x0, x1, y, color=RAIL, width=2.5):
    return Line([x0, y, 0], [x1, y, 0], color=color, stroke_width=width)


def paper_strip(y, height=2.24, *, timeline=True):
    face = panel(11.67, height, y=y)
    binding = VGroup(*[
        Line([x, y - height / 2 + 0.19, 0], [x, y + height / 2 - 0.19, 0],
             color=RAIL, stroke_width=1.4)
        for x in (-5.45, 5.45)
    ])
    return VGroup(face, binding, rail(-4.40, 5.15, y)) if timeline else VGroup(face, binding)


def clasp(opened=False):
    """One violet clip spans both record strips at their left binding."""
    shoulder = 1.81 if opened else 1.68
    profile = [
        (-0.40, 2.28), (0.40, 2.28), (0.40, shoulder), (0.29, shoulder),
        (0.29, -shoulder), (0.40, -shoulder), (0.40, -2.28), (-0.40, -2.28),
        (-0.40, -shoulder), (-0.29, -shoulder), (-0.29, shoulder), (-0.40, shoulder),
    ]
    return Polygon(
        *[[-4.91 + x, y, 0] for x, y in profile], color=VIOLET, stroke_width=2.2,
        fill_color="#423655" if opened else CLASP_FILL, fill_opacity=1,
    ).set_z_index(2)


def folded_outcome(y):
    return Polygon(
        [3.49, y - 0.98, 0], [5.33, y - 0.98, 0], [5.33, y + 0.98, 0],
        [3.72, y + 0.98, 0], [3.49, y + 0.73, 0],
        color=RAIL, stroke_width=1.8, fill_color=COVER, fill_opacity=1,
    )


def event_stamp(y, words="Stressful event", matched=False):
    stamp = boxed_label(words, TEAL, size=30, box=(4.10, 0.80), pad=0.18, min_size=30)
    stamp.box.set_fill(EVENT_MATCH if matched else EVENT_FILL, opacity=1)
    stamp.label.set_color(TEXT).set_z_index(4)
    return stamp.move_to([EVENT_X, y + 0.52, 0])


def episode_band(x, y):
    """A categorical episode interval below the neutral record line."""
    return panel(4.30, 0.82, x, y - 0.43, fill=EPISODE_FILL, edge=BLUE, radius=0.13)


def episode_label(x):
    return T("Depressive episode", 30).move_to([x, ROW_Y[0] - 0.43, 0])


def neutral_stretch(x, width=4.3):
    y = ROW_Y[1]
    return VGroup(panel(width, 0.65, x, y, fill="#68798D", edge=PAPER_EDGE),
                  rail(x - width / 2, x + width / 2, y, TEXT, 2))


def twin_records(*, covered=False, episode_at=None, events=0, matched=False):
    """Build both records from the same coordinates for each comparison."""
    strips = VGroup(*[paper_strip(y) for y in ROW_Y])
    if covered:
        strips.add(*[folded_outcome(y) for y in ROW_Y])
    episode = None if episode_at is None else episode_band(episode_at, ROW_Y[0])
    stamps = VGroup(*[event_stamp(y, matched=matched) for y in ROW_Y[:events]])
    return strips, clasp(), reading_window(), episode, stamps


def research_record():
    """The same unassigned research strip carries all four magnified examples."""
    return paper_strip(0, height=4.67, timeline=False)


def prediction_question():
    question = question_card(QUESTION, y=-3.22, color=TEXT, size=38)
    question.plate = panel(8.15, 0.77, x=-0.5, y=-3.22, fill="#46576E", edge=PAPER_EDGE)
    question.question.set_z_index(4)
    question.add_to_back(question.plate)
    return question


def exposure_path(complete=False):
    """Conditional links on the research strip, with room between each tab."""
    cards = []
    for words, color, fill, x in (
        ("Inherited traits", VIOLET, "#322641", -3.66),
        ("Conflict at work", TEXT, COVER, 0),
        ("Severe stress", TEAL, EVENT_FILL, 3.66),
    ):
        card = boxed_label(words, color, size=30, box=(3.39, 1.23), pad=0.17, min_size=30)
        card.box.set_fill(fill, opacity=1)
        cards.append(card.move_to([x, 0.10, 0]))
    traits, conflict, stress = cards
    links = VGroup()
    for left, right in ((traits, conflict), (conflict, stress)):
        start = left.get_bottom() + RIGHT * 0.82 + DOWN * 0.12
        end = right.get_bottom() + LEFT * 0.82 + DOWN * 0.12
        arc = CubicBezier(start, start + DOWN * 0.84, end + DOWN * 0.84, end,
                          color=TEXT, stroke_width=3.2)
        links.add(DashedVMobject(arc, num_dashes=10, dashed_ratio=0.48))
    if complete:
        traits.box.set_fill("#674777")
        stress.box.set_fill("#286371")
        return VGroup(traits, conflict, stress, links)
    return traits, conflict, stress, links


def sun_and_moon():
    sun = VGroup(
        Circle(radius=0.14, color=TEXT, stroke_width=2),
        *[Line(RIGHT * 0.21, RIGHT * 0.28, color=TEXT, stroke_width=2).rotate(
            angle * TAU / 8, about_point=ORIGIN
        ) for angle in range(8)],
    ).move_to(LEFT * 0.29)
    moon = Arc(radius=0.19, start_angle=0.62, angle=4.35, color=TEXT, stroke_width=2.6)
    moon.move_to(RIGHT * 0.29)
    icons = VGroup(panel(1.94, 0.98, fill="#19232E", edge=TEXT), sun.scale(1.16), moon.scale(1.16))
    return icons.move_to([-1.25, 0.18, 0])


def population_bundle():
    edges = VGroup(*[rail(-5.55, 5.55, y, PAPER_EDGE, 2) for y in (-2.55, -2.46, 2.46, 2.55)])
    return VGroup(research_record(), edges)


def estimate_tab():
    frame = panel(9.3, 3.15, y=-0.20, fill="#443353", edge=VIOLET)
    label = T("Population estimate", 38, VIOLET).move_to([0, 1.77, 0])
    return frame, label


def population_pairs():
    """Miniatures of the twin records gathered under one population tab."""
    pairs, clips = VGroup(), VGroup()
    for x, y, episode_at in ((-2.94, 0.02, EPISODE_X), (0, -0.31, None), (2.94, -0.09, None)):
        strips, clip, _, episode, _ = twin_records(episode_at=episode_at)
        pair = VGroup(strips, clip)
        if episode is not None:
            pair.add(episode)
        pair.scale(0.22).move_to([x, y, 0])
        pairs.add(pair)
        clips.add(clip)
    return pairs, clips


def estimate_comparison():
    """The measured reference and an upward cue with no second numerical value."""
    card = panel(6.37, 2.34, -1.06, -0.20, fill=COVER, edge=VIOLET)
    depression = VGroup(
        T("Major depressive disorder", 35).move_to([-1.06, 0.43, 0]),
        M("37%", 74, VIOLET).move_to([-1.06, -0.59, 0]),
    )
    bipolar = VGroup(
        T("Bipolar disorder", 35).move_to([-1.06, 0.43, 0]),
        T("Higher estimates", 49, VIOLET).move_to([-1.06, -0.59, 0]),
    )
    reference = VGroup(rail(2.65, 3.74, -0.77, VIOLET, 3), Dot([3.20, -0.77, 0], radius=0.10, color=VIOLET))
    higher = Arrow([3.20, -0.49, 0], [3.20, 0.92, 0], buff=0, color=VIOLET, stroke_width=5)
    return card, depression, bipolar, reference, higher


def rhythm_record():
    first = panel(1.38, 0.96, -3.53, 0.82, fill="#624F30", edge=AMBER)
    later = first.copy().set_x(3.53)
    episode = T("Episode", 30, AMBER).move_to([-3.53, 1.72, 0])
    later_text = T("Later episode", 30, AMBER).move_to([3.53, 1.72, 0])
    label = T("Disrupted sleep and rhythms", 34).move_to([0, -1.30, 0])
    return rail(-4.72, 4.72, 0), VGroup(first, episode), VGroup(later, later_text), sun_and_moon(), label


def synapse_tab():
    inset = panel(10.05, 3.96, fill=COVER, edge=PAPER_EDGE)
    cells = VGroup(*[
        panel(3.57, 2.44, x, 0.05, fill="#354354", edge=TEXT, radius=0.70)
        for x in (-2.87, 2.87)
    ])
    molecules = VGroup(*[
        Dot([x, y, 0], radius=0.148, color=TEXT)
        for x, y in [(-1.58, 0.62), (-2.02, 0.40), (-1.52, 0.24), (-1.98, 0),
                     (-1.52, -0.17), (-1.98, -0.41), (-1.53, -0.59)]
    ])
    serotonin = T("Serotonin", 32).move_to([0, 1.50, 0])
    junction = T("Synapse", 32).move_to([0, -1.55, 0])
    slow = heading("Some antidepressants slow clearance", size=34)
    return inset, cells, molecules, serotonin, junction, slow


def after_clearance(molecules):
    """Most of the dots remain in the gap during the slower clearance beat."""
    dots = molecules.copy()
    dots[0].move_to([-1.36, 0.67, 0]).set_opacity(0.16)
    dots[1].move_to([-1.26, 0.47, 0]).set_opacity(0.25)
    for i, distance in enumerate((0.65, 0.80, 0.49, 0.74, 0.60), start=2):
        dots[i].shift(LEFT * distance)
    return dots


def rodent_inset():
    return panel(10.10, 3.96, fill=COVER, edge=TEXT), heading("Rodent studies")


def control_brain():
    cortex = Ellipse(width=5.38, height=2.10, color=TEXT, stroke_width=2.8,
                     fill_color=PAPER, fill_opacity=1).move_to([-0.82, 0.31, 0])
    stem = RoundedRectangle(width=1.31, height=0.58, corner_radius=0.21, color=TEXT,
                            fill_color=PAPER, fill_opacity=1).rotate(-0.61).move_to([1.72, -0.53, 0])
    front = Dot([-2.36, 0.40, 0], radius=0.16, color=TEXT)
    response = Dot([1.66, -0.49, 0], radius=0.48, color=TEXT)
    front_label = T("Front of brain", 30).move_to([-2.35, 1.64, 0])
    stem_label = T("Brainstem response", 30).move_to([1.83, -1.47, 0])
    connection = Line([-2.08, 0.36, 0], [1.36, -0.45, 0], color=TEXT, stroke_width=3.2)
    passivity = boxed_label("Passivity", TEXT, size=30, box=(2.43, 0.86), min_size=30)
    passivity.box.set_fill(PAPER, opacity=1)
    passivity.move_to([3.52, 0.91, 0])
    branch = DashedLine([1.94, -0.46, 0], [3.28, 0.30, 0], color=TEXT, stroke_width=2.8, dash_length=0.10)
    return VGroup(stem, cortex, front), response, front_label, stem_label, connection, passivity, branch


def meeting_record():
    meeting = boxed_label("Awkward meeting", TEAL, size=30, box=(4.15, 1.15), min_size=30)
    meeting.box.set_fill(EVENT_FILL, opacity=1)
    meeting.move_to([-1.92, 0.64, 0])
    association = panel(6.32, 1.18, 1.38, -1.16, fill=COVER, edge=TEXT)
    label = T("Associated with symptoms", 34).move_to(association)
    return rail(-4.91, 4.91, -0.19), meeting, heading("Rumination"), association, label


def earlier_symptoms(emphasized=False):
    fill = "#88D7F0" if emphasized else "#65C7ED"
    mark = panel(2.60, 0.55, -2.05, 0.96, fill=fill, edge=BLUE, radius=0.11)
    label = T("Possible earlier symptoms", 30, BLUE).move_to([-1.75, 0.40, 0])
    return mark, label


class S00TwinRecords(SpokenScene):
    def construct(self):
        strips, clip, window, episode, _ = twin_records(episode_at=-2.25)
        self.add(light_table(), strips, episode)
        self.at("episode history")
        self.play(FadeIn(window), run_time=1.7)
        self.at("why can identical twins differ")
        clip.become(clasp(opened=True))
        self.play(FadeIn(clip, shift=RIGHT * 0.38), run_time=1.6)
        self.at("identical twins share")
        dna = heading("Shared DNA", VIOLET)
        self.play(Transform(clip, clasp()), FadeIn(dna), run_time=1.5)
        self.at("yet one can develop")
        self.play(episode.animate.move_to([EPISODE_X, ROW_Y[0] - 0.43, 0]), run_time=1.30)
        self.at("major depression", lead=0)
        label = episode_label(EPISODE_X)
        self.play(FadeIn(label), run_time=0.6)
        self.at("while the other")
        self.play(GrowFromCenter(neutral_stretch(EPISODE_X)), run_time=1.30)
        self.at("look at what")
        self.play(Transform(window, reading_window(width=7.30)), run_time=2.35)
        self.finish()


class S01Title(TitleCard):
    TITLE = "Genes, Circuits and Control"
    LESSON = "Depressive and Bipolar Disorders"

    def construct(self):
        strips, clip, _, episode, _ = twin_records(episode_at=EPISODE_X)
        label = episode_label(EPISODE_X)
        matching = neutral_stretch(EPISODE_X)
        self.add(light_table(), strips, clip, reading_window(width=7.30), episode, label, matching)
        title = T(self.TITLE, 49, font=TITLE_FONT).move_to([0, 3.42, 0])
        lesson = T(self.LESSON, 28, TEXT).move_to([0, 2.91, 0])
        self.play(FadeIn(title), FadeIn(lesson), run_time=0.47)
        self.play(VGroup(episode, label, matching).animate.shift(RIGHT * 0.44), run_time=1.03)
        self.wait(0.50)


class S02Heritability(SpokenScene):
    def construct(self):
        strips, clip, _, episode, _ = twin_records(episode_at=EPISODE_X + 0.44)
        window = reading_window(width=7.30)
        label = episode_label(EPISODE_X + 0.44)
        matching = neutral_stretch(EPISODE_X + 0.44)
        self.add(light_table(), strips, clip, window, episode, label, matching)
        self.at("heritability")
        self.play(FadeOut(VGroup(label, episode, matching, window)), run_time=0.7)
        sheet, bundle_edges = population_bundle()
        figure, population = estimate_tab()
        figure.set_fill(COVER).set_stroke(PAPER_EDGE)
        pairs, clips = population_pairs()
        self.at("variation in a population")
        self.play(FadeOut(strips), FadeOut(clip), FadeIn(sheet), Create(bundle_edges), run_time=0.56)
        self.play(GrowFromEdge(figure, UP), FadeIn(population), run_time=0.62)
        self.play(LaggedStart(*(FadeIn(pair, shift=UP * 0.14) for pair in pairs),
                              lag_ratio=0.32), run_time=1.00)
        self.at("genetic differences")
        self.play(*(clip.animate.set_fill(VIOLET) for clip in clips), run_time=1.05)
        self.at("one population and environment")
        self.play(figure.animate.set_fill("#443353").set_stroke(VIOLET), run_time=1.95)
        self.at("for major depressive disorder")
        self.play(*(pair.animate.move_to([x, -0.20, 0])
                    for pair, x in zip(pairs, (-2.73, 0, 2.73))), run_time=2.75)
        card, depression, bipolar, reference, higher = estimate_comparison()
        self.at("37 percent")
        self.play(swap(pairs, VGroup(card, depression, reference), run_time=0.77))
        self.at("bipolar disorder")
        self.play(swap(depression, bipolar, run_time=0.82))
        self.at("were higher")
        self.play(GrowArrow(higher), run_time=0.62)
        self.finish()


class S03BodyClues(SpokenScene):
    def construct(self):
        sheet = research_record()
        card, _, bipolar, reference, higher = estimate_comparison()
        bundle = VGroup(population_bundle(), *estimate_tab(), card, bipolar, reference, higher)
        self.add(light_table(), bundle)
        self.at("the body offers clues")
        self.play(FadeOut(bundle, shift=LEFT * 0.52), run_time=0.87)
        self.play(FadeIn(sheet, shift=RIGHT * 0.53), run_time=0.79)
        window = reading_window(width=9.50)
        self.play(Create(window), run_time=0.87)
        self.at("cortisol")
        title = heading("Cortisol: group averages")
        self.play(FadeIn(title), run_time=0.64)
        left, right = -2.46, 2.46
        baseline = rail(-4.25, 4.25, -1.14, RAIL, 2)
        low = Dot([left, -0.10, 0], color=TEXT, radius=0.43)
        high = Dot([right, 1.10, 0], color=BLUE, radius=0.43)
        ref = T("Comparison group", 30).move_to([left, -1.68, 0])
        dep = T("Depression group", 30, BLUE).move_to([right, -1.68, 0])
        self.at("averaged higher")
        self.play(Create(baseline), FadeIn(low, shift=UP * 0.27),
                  FadeIn(high, shift=UP * 0.44), run_time=0.95)
        self.play(FadeIn(ref), FadeIn(dep), run_time=0.62)
        self.at("gap shrank")
        self.play(high.animate.shift(DOWN * 0.77), low.animate.shift(UP * 0.22), run_time=2.25)
        self.at("in bipolar disorder")
        self.play(FadeOut(VGroup(title, baseline, low, high, ref, dep)), run_time=0.65)
        line, first, later, rhythm, rhythm_label = rhythm_record()
        self.play(Create(line), FadeIn(first), run_time=0.9)
        self.at("disrupted sleep")
        self.play(FadeIn(rhythm), run_time=0.50)
        self.play(FadeIn(rhythm_label), rhythm.animate.set_x(1.36), run_time=1.48)
        self.at("between episodes")
        self.play(rhythm.animate.set_x(-0.89), run_time=1.40)
        self.at("precede another episode")
        self.play(rhythm.animate.set_x(0.92), FadeIn(later), run_time=1.18)
        self.finish()


class S04Serotonin(SpokenScene):
    def construct(self):
        self.add(light_table(), research_record(), reading_window(width=9.50))
        line, first, later, rhythm, rhythm_label = rhythm_record()
        rhythm.set_x(0.92)
        previous = VGroup(line, first, later, rhythm, rhythm_label)
        self.add(previous)
        inset, cells, molecules, serotonin, junction, slow = synapse_tab()
        self.at("other studies")
        self.play(FadeOut(previous, shift=LEFT * 0.42), run_time=0.54)
        self.play(GrowFromEdge(inset, DOWN), run_time=0.94)
        self.at("nerve cells")
        self.play(FadeIn(cells), run_time=1.6)
        self.play(FadeIn(molecules), run_time=0.42)
        self.at("serotonin carries")
        self.play(molecules.animate.shift(RIGHT * 1.67), run_time=1.81)
        self.play(FadeIn(serotonin), molecules.animate.shift(RIGHT * 0.56), run_time=0.84)
        self.at("the gap it crosses")
        self.play(molecules.animate.shift(RIGHT * 0.19), run_time=1.28)
        self.at("called a synapse")
        self.play(FadeIn(junction), run_time=0.68)
        self.at("some antidepressants")
        self.play(FadeIn(slow), run_time=0.65)
        self.play(Transform(molecules, after_clearance(molecules)), run_time=3.5, rate_func=linear)
        self.finish()


class S05Exposure(SpokenScene):
    def construct(self):
        self.add(light_table(), research_record(), reading_window(width=9.50))
        inset, cells, molecules, serotonin, junction, slow = synapse_tab()
        dots = after_clearance(molecules.shift(RIGHT * 2.42))
        self.add(inset, cells, dots, serotonin, junction, slow)
        traits, conflict, stress, links = exposure_path()
        self.at("inherited traits")
        self.play(FadeOut(VGroup(cells, dots, serotonin, junction, slow)), run_time=0.4)
        self.play(FadeOut(inset, shift=DOWN * 0.48, scale=0.65), run_time=0.61)
        self.play(FadeIn(traits, shift=UP * 0.42), run_time=1.25)
        self.at("stressful events")
        self.play(FadeIn(stress, shift=UP * 0.28), run_time=1.08)
        self.at("for example")
        self.play(FadeOut(stress), run_time=0.54)
        irritability = T("Tendency toward irritability", 30, VIOLET).move_to([-2.47, 1.18, 0])
        self.at("inherited tendencies")
        self.play(FadeIn(irritability), run_time=1.0)
        self.at("can increase conflicts")
        self.play(FadeIn(conflict, shift=LEFT * 0.58), run_time=1.05)
        self.play(Create(links[0]), run_time=1.12)
        conditional = T("can increase", 28).move_to([-1.83, -1.61, 0])
        self.play(FadeIn(conditional), run_time=0.55)
        self.at("more conflict")
        self.play(Create(links[1]), run_time=1.40)
        self.at("severe stress")
        self.play(FadeIn(stress, shift=DOWN * 0.36), run_time=0.76)
        self.at("this link between")
        self.play(FadeOut(irritability), FadeOut(conditional), run_time=0.57)
        self.play(traits.box.animate.set_fill("#674777"), run_time=1.1)
        self.play(stress.box.animate.set_fill("#286371"), run_time=1.1)
        self.at("gene -environment correlation")
        name = heading("Gene–environment correlation")
        self.play(FadeIn(name), run_time=1.17)
        self.finish()


class S06Control(SpokenScene):
    def construct(self):
        path = exposure_path(complete=True)
        window = reading_window(width=9.50)
        correlation = heading("Gene–environment correlation")
        self.add(light_table(), research_record(), window, path, correlation)
        self.at("mood disorder risk")
        self.play(Transform(window, reading_window(width=11.05)), FadeOut(correlation), run_time=1.18)
        self.play(FadeOut(path), run_time=0.65)
        inherited = tab("Inherited vulnerability", VIOLET, -2.62, 0.85)
        brain = tab("Brain systems", TEXT, 2.62, 0.85)
        thinking = tab("Thinking habits", TEXT, -2.62, -0.88)
        life = tab("Life stress", TEAL, 2.62, -0.88)
        self.at("weigh inherited vulnerability")
        self.play(FadeIn(inherited, shift=UP * 0.22), run_time=1.15)
        self.at("brain systems")
        self.play(FadeIn(brain), run_time=1.02)
        self.at("thinking habits")
        self.play(FadeIn(thinking), run_time=0.72)
        self.at("life stress")
        self.play(FadeIn(life), run_time=0.66)
        self.play(FadeOut(VGroup(inherited, brain, thinking, life)), run_time=0.48)
        self.at("when rodents")
        inset, study = rodent_inset()
        self.play(GrowFromEdge(inset, DOWN), FadeIn(study), run_time=0.72)
        switch = panel(1.35, 0.57, 0.95, 0.1, fill="#394658", edge=TEXT, radius=0.25)
        knob = Dot([1.27, 0.10, 0], radius=0.19, color=TEXT)
        track = rail(-3.97, 0.03, 0.10, TEAL, 3.5)
        stressor = Dot([-3.69, 0.10, 0], radius=0.20, color=TEAL)
        stress_label = T("Stressor", 30, TEAL).move_to([-2.61, 0.85, 0])
        self.play(FadeIn(VGroup(switch, knob, track, stressor, stress_label)), run_time=0.48)
        self.at("stop a stressor")
        self.play(stressor.animate.set_x(-0.37), knob.animate.set_x(0.62), run_time=0.74)
        self.play(FadeOut(VGroup(switch, knob, track, stressor, stress_label)), run_time=0.40)
        self.at("a circuit near the front")
        brain_diagram, response, front_label, stem_label, connection, passivity, branch = control_brain()
        self.play(FadeIn(VGroup(brain_diagram, response)), run_time=0.83)
        self.play(FadeIn(front_label), run_time=0.54)
        self.at("quieted")
        self.play(Create(connection), FadeIn(stem_label),
                  response.animate.scale(0.47).set_opacity(0.62), run_time=1.70)
        self.at("that response can drive")
        self.play(Create(branch), run_time=0.73)
        self.at("passivity in escape tasks")
        self.play(FadeIn(passivity), run_time=0.82)
        self.finish()


class S07Rumination(SpokenScene):
    def construct(self):
        sheet = research_record()
        window = reading_window(width=11.05)
        brain, response, *labels = control_brain()
        response.scale(0.47).set_opacity(0.62)
        inset = VGroup(*rodent_inset(), brain, response, *labels)
        self.add(light_table(), sheet, window, inset)
        line, meeting, rumination, association, association_label = meeting_record()
        self.at("consider what people do")
        self.play(FadeOut(inset, shift=DOWN * 0.42), run_time=0.66)
        self.play(Transform(window, reading_window(width=4.42)), Create(line), run_time=0.78)
        self.at("after a setback")
        self.play(FadeIn(meeting, shift=DOWN * 0.23), run_time=0.82)
        self.play(window.animate.set_x(2.37), run_time=0.75)
        replay = meeting.copy().set_y(-1.05)
        self.at("replay an awkward meeting")
        self.play(FadeIn(replay), run_time=0.36)
        self.play(replay.animate(rate_func=there_and_back).set_x(2.37),
                  window.animate.set_x(-1.92), run_time=1.70)
        self.at("without planning")
        self.play(replay.animate(rate_func=there_and_back).set_x(2.37), run_time=1.80)
        self.at("dwelling repeatedly", lead=0)
        self.play(FadeIn(rumination, run_time=0.52),
                  replay.animate(rate_func=there_and_back, run_time=1.94).set_x(2.37))
        self.at("their causes or consequences")
        self.play(FadeOut(replay), Indicate(meeting.box, color=TEXT, scale_factor=1), run_time=1.30)
        self.at("it's associated with", lead=0.4)
        self.play(GrowFromEdge(association, UP), run_time=0.4)
        self.play(FadeIn(association_label), run_time=0.55)
        self.finish()


class S08PredictExposure(SpokenScene):
    def construct(self):
        strips, clip, window, _, stamps = twin_records(covered=True, events=2)
        previous = VGroup(research_record(), reading_window(-1.92, width=4.42), *meeting_record())
        self.add(light_table(), previous)
        self.at("test whether shared genes")
        self.play(FadeOut(previous, shift=LEFT * 0.52), run_time=1.2)
        self.play(FadeIn(strips, shift=RIGHT * 0.64), run_time=1.71)
        self.at("researchers compare identical twins")
        self.play(FadeIn(clip), Create(window), run_time=2.05)
        self.at("suppose both twins experience")
        self.play(FadeIn(stamps[0], shift=DOWN * 0.30), run_time=1.03)
        self.at("same stressful event")
        self.play(FadeIn(stamps[1], shift=DOWN * 0.30), run_time=1.00)
        self.at("can we compare depression")
        question = prediction_question()
        self.play(FadeIn(question.question), run_time=0.72)
        self.at("after a stressful event")
        self.play(stamps[0].box.animate.set_fill(EVENT_MATCH), run_time=1.52)
        self.at("when no event occurred", lead=0.10)
        self.play(stamps[1].box.animate.set_fill(EVENT_MATCH), run_time=1.59)
        self.play(FadeIn(question.plate), run_time=0.71, rate_func=linear)
        self.finish()


class S09PredictPause(NarratedScene):
    def construct(self):
        strips, clip, window, _, stamps = twin_records(covered=True, events=2, matched=True)
        self.add(light_table(), strips, clip, window, stamps, prediction_question())
        self.wait(self.narration_s)


class S10TwinControl(SpokenScene):
    def construct(self):
        strips, clip, window, _, stamps = twin_records(covered=True, events=2, matched=True)
        self.add(light_table(), strips, clip, window, stamps)
        self.at("both records include the event")
        self.play(*(stamp.box.animate.set_fill(EVENT_FILL) for stamp in stamps), run_time=1.35)
        self.at("researchers need pairs")
        self.play(Transform(clip, clasp(opened=True).shift(LEFT * 0.32)), run_time=0.87)
        self.at("one twin experienced the event", lead=0.32)
        self.play(FadeOut(stamps[1], shift=DOWN * 0.18), run_time=0.62)
        self.at("the other did not")
        self.play(GrowFromCenter(neutral_stretch(EVENT_X, width=4.10)), run_time=1.0)
        self.at("comparing identical twins")
        self.play(Transform(clip, clasp(opened=True)), run_time=1.80)
        self.at("shared genes and family")
        shared = heading("Shared genes and family", VIOLET)
        self.play(Transform(clip, clasp()), FadeIn(shared), run_time=1.43)
        self.finish()


class S11Limits(SpokenScene):
    def construct(self):
        strips, clip, window, _, stamps = twin_records(covered=True, events=1)
        shared = heading("Shared genes and family", VIOLET)
        self.add(light_table(), strips, clip, window, stamps, shared, neutral_stretch(EVENT_X, width=4.10))
        self.at("even with that comparison")
        self.play(window.animate.set_x(-1.50), run_time=2.9)
        self.at("before the event")
        history, symptom = earlier_symptoms()
        narrow_mark = history.copy().stretch_to_fit_width(0.96).align_to(history, LEFT)
        self.play(FadeIn(narrow_mark, shift=UP * 0.16), run_time=0.66)
        self.at("one might already have")
        self.play(ReplacementTransform(narrow_mark, history), FadeIn(symptom), run_time=1.35)
        self.at("researchers can also")
        self.play(window.animate.set_x(0), run_time=1.08)
        self.at("measure events imperfectly")
        uncertain = event_stamp(ROW_Y[0], "Exposure uncertain", matched=True)
        self.play(swap(stamps[0], uncertain, run_time=0.67))
        self.at("both can affect")
        self.play(Transform(window, reading_window(width=7.65)), history.animate.set_fill("#88D7F0"),
                  uncertain.box.animate.set_fill("#377680"), run_time=1.82)
        self.at("shared genes and family")
        self.play(Indicate(clip, color=VIOLET, scale_factor=1), run_time=1.55)
        self.finish()


class S12Return(SpokenScene):
    def construct(self):
        old_strips, clip, _, _, _ = twin_records(covered=True)
        window = reading_window(width=7.65)
        shared = heading("Shared genes and family", VIOLET)
        uncertain = event_stamp(ROW_Y[0], "Exposure uncertain", matched=True)
        uncertain.box.set_fill("#377680")
        earlier, symptom = earlier_symptoms(emphasized=True)
        blank = neutral_stretch(EVENT_X, width=4.10)
        self.add(light_table(), old_strips, clip, window, shared, uncertain, earlier, symptom, blank)
        self.at("shared dna")
        self.play(FadeOut(old_strips, shift=LEFT * 0.57),
                  FadeOut(VGroup(uncertain, earlier, symptom, blank)), run_time=0.87)
        strips, _, _, episode, _ = twin_records(episode_at=EPISODE_X)
        self.play(FadeIn(strips, shift=RIGHT * 0.61), run_time=1.14)
        self.play(swap(shared, heading("Shared DNA", VIOLET), run_time=1.07))
        self.at("their experiences can differ")
        self.play(Transform(window, reading_window(width=6.37)), run_time=1.52)
        self.at("each can respond differently")
        self.play(GrowFromEdge(episode, LEFT), run_time=1.82)
        self.at("different outcomes")
        self.play(FadeIn(episode_label(EPISODE_X)), run_time=0.65)
        self.play(GrowFromCenter(neutral_stretch(EPISODE_X)), run_time=0.98)
        self.at("read what happened around")
        self.play(Transform(window, reading_window(width=8.02)), run_time=2.46)
        self.at("their inherited risks")
        self.play(Indicate(clip, color=VIOLET, scale_factor=1), run_time=1.20)
        self.finish()


class S13End(EndCard):
    LINE = "Mood risk blends inherited vulnerability,\nbrain biology, thinking habits, and life stress."
