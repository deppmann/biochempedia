"""From Reliable Facts to Real Help, continuing Chapter 1's slate workspace."""

import importlib.util
import os
from pathlib import Path

from bp_parts import *
from bp_style import EndCard

# Use the slate, hospital illustration and person from the previous chapter.
_previous = importlib.util.spec_from_file_location(
    "reliable_health_chapter_one", Path(__file__).resolve().parents[1] / "scenes.py"
)
chapter_one = importlib.util.module_from_spec(_previous)
_previous.loader.exec_module(chapter_one)

# TEAL: reviewed sources. GREEN: people who help. AMBER: questions and barriers.
# BLUE: checking tools or confidential helplines. CORAL: warnings and emergencies.
AMBER, CORAL, REVIEWED = chapter_one.AMBER, chapter_one.CORAL, chapter_one.REVIEWED
SLATE, INSET, REVIEW_FILL = chapter_one.SLATE, chapter_one.INSET, chapter_one.REVIEW_FILL
RAIL_FILL, TOOL_FILL = chapter_one.RAIL_FILL, chapter_one.TOOL_FILL
QUESTION_FILL, WARNING_FILL = chapter_one.QUESTION_FILL, chapter_one.WARNING_FILL
EXPERT_FILL, REPLY_FILL = chapter_one.EXPERT_FILL, chapter_one.REPLY_FILL
CONDENSED = chapter_one.CONDENSED
HELP_FILL = "#30483E"

at_xy = chapter_one.at_xy
paper = chapter_one.paper
POST_X, POST_Y, POST_W, POST_H = -3.35, 0.31, 5.72, 4.06
HELP_X = 3.38
QUESTION_Y = (1.04, -0.90)


def label(words, size=30, color=TEXT, **kwargs):
    return T(words, size, color, font=CONDENSED, **kwargs)


def slab(w, h, x=0, y=0, accent=GREY, fill=SLATE):
    return paper(w, h, at_xy(x, y), accent, fill).set_z_index(-8)


def badge(words, x, y, accent, fill=INSET, size=31, width=None, height=None, ink=None, line_spacing=0.32):
    text = label(words, size, ink or accent, line_spacing=line_spacing)
    width = max(width or 0, text.width + 0.48)
    height = max(height or 0, text.height + 0.32)
    box = paper(width, height, at_xy(x, y), accent, fill).set_z_index(0)
    return VGroup(box, text.move_to(box).set_z_index(1))


def emphasize(box, color, width=6):
    return box.animate(rate_func=there_and_back).set_stroke(color, width=width)


def hospital(x=POST_X, y=POST_Y, w=POST_W, h=POST_H, title="Post C: hospital"):
    post = chapter_one.post_card("C", x, y, w, h, REVIEWED, title)
    post.box.set_fill(REVIEW_FILL)
    return post


def check_rail():
    rows = (
        ("Source", -4.79, -2.16, True),
        ("Evidence", -1.91, -2.16, True),
        ("Funding", -4.79, -2.98, False),
        ("Last review", -1.91, -2.98, True),
    )
    return VGroup(*(
        badge(word, x, y, REVIEWED if lit else BLUE, REVIEW_FILL if lit else RAIL_FILL,
              size=29, width=2.70, height=0.62)
        for word, x, y, lit in rows
    ))


def person(x=HELP_X, y=0.48, scale=1.22):
    return chapter_one.helper().scale(scale).move_to(at_xy(x, y))


def divider(color=AMBER):
    return DashedLine(at_xy(0, -2.81), at_xy(0, 2.48), dash_length=0.095,
                      dashed_ratio=0.42, stroke_width=3, color=color)


def workspace():
    return hospital(), slab(5.52, 4.06, HELP_X, POST_Y, GREEN, HELP_FILL), scope_tag(size=28)


def opening():
    post, panel, tag = workspace()
    return post, panel, tag, check_rail(), person(), divider()


def general_facts_post():
    return hospital(POST_X, -0.08, POST_W, 5.36)


def general_facts_panel():
    return slab(5.52, 4.06, HELP_X, POST_Y, REVIEWED, RAIL_FILL)


def general_facts_content():
    facts = badge("general facts", POST_X, -1.44, REVIEWED, INSET, size=36, width=4.70, height=0.84)
    example = label("sleep and memory", 34, REVIEWED).move_to(at_xy(POST_X, -2.22))
    habits = badge("everyday habits", HELP_X, 0.31, REVIEWED, RAIL_FILL, size=34, width=4.61, height=1.04)
    edge = Line(at_xy(-0.49, 0.31), at_xy(0.62, 0.31), color=REVIEWED, stroke_width=4)
    return facts, example, habits, edge


def question_bubbles():
    return [
        badge("how sleep helps memory", HELP_X, QUESTION_Y[0], AMBER, QUESTION_FILL, width=4.72, height=1.08),
        badge("why wake up tired?", HELP_X, QUESTION_Y[1], AMBER, QUESTION_FILL, width=4.72, height=1.08),
    ]


def predict_choices():
    prompt = question_card("Reliable site: answers both?", y=3.18, size=39, color=AMBER).question.set_x(-1.95)
    choices = []
    for word, x in (("Yes", 2.74), ("No", 4.87)):
        frame = paper(1.82, 0.64, at_xy(x, 3.17), AMBER, INSET)
        ring = Circle(radius=0.155, color=AMBER, stroke_width=3).move_to(at_xy(x - 0.47, 3.17))
        text = label(word, 32).next_to(ring, RIGHT, buff=0.15)
        choices.append(VGroup(frame, ring, text))
    return prompt, *choices


def prediction():
    return (*workspace(), *question_bubbles(), *predict_choices())


def separated_questions():
    general = badge("how sleep helps memory", POST_X, -1.13, REVIEWED, RAIL_FILL, width=4.72, height=0.76)
    personal = badge("why wake up tired?", HELP_X, -1.13, GREEN, INSET, width=4.72, height=0.76)
    return general, personal


def boundary_labels():
    return (
        badge("general facts: site", POST_X, -2.57, REVIEWED, REVIEW_FILL, size=35, width=5.00, height=0.80),
        badge("personal care: real helper", HELP_X, -2.57, GREEN, HELP_FILL, size=35, width=5.00, height=0.80),
    )


def trusted_adult():
    circle = Circle(radius=1.48, stroke_width=3.5, color=GREEN, fill_color=INSET, fill_opacity=1)
    circle.move_to(at_xy(0.55, 0.15))
    icon = person(0.55, 0.60, scale=0.61)
    name = label("trusted adult", 31, GREEN).move_to(at_xy(0.55, -0.57))
    return VGroup(circle.set_z_index(-0.5), icon, name.set_z_index(1))


def trusted_workspace():
    panel = slab(9.1, 5.58, 2.01, 0.07, GREEN, HELP_FILL)
    parked = hospital(-4.65, 0.15, 3.42, 3.88, "Post C\nhospital")
    return parked, panel, trusted_adult(), scope_tag(size=28)


def support_badge():
    return badge("caring support protects health", 3.69, -1.60, GREEN, INSET,
                 size=30, width=4.75, height=0.90)


def privacy_workspace():
    return slab(12.25, 5.64, 0, 0.07, GREEN, HELP_FILL), scope_tag(size=28)


def privacy_bubble(x, y):
    return badge("Ask what stays private", x, y, BLUE, TOOL_FILL, size=32, width=4.22, height=0.80)


def shield():
    edge = VMobject(color=GREEN, stroke_width=4, fill_color=INSET, fill_opacity=1)
    edge.set_points_as_corners([
        at_xy(-2.89, 1.94), at_xy(-1.37, 1.45), at_xy(-1.45, 0.02),
        at_xy(-1.85, -0.84), at_xy(-2.89, -1.58), at_xy(-3.93, -0.84),
        at_xy(-4.33, 0.02), at_xy(-4.41, 1.45), at_xy(-2.89, 1.94),
    ])
    lock = VGroup(
        Arc(radius=0.29, start_angle=0, angle=PI, color=GREEN, stroke_width=4).move_arc_center_to(at_xy(-2.89, 0.80)),
        paper(0.83, 0.61, at_xy(-2.89, 0.51), GREEN, HELP_FILL),
        Dot(at_xy(-2.89, 0.51), radius=0.053, color=GREEN),
    )
    name = label("confidential", 35, GREEN).move_to(at_xy(-2.89, -0.39))
    return VGroup(edge, lock, name).scale(1.25, about_point=at_xy(-2.89, 0.10))


LANE_Y = (2.24, 0.74, -0.76, -2.26)
LANE_COLORS = (REVIEWED, GREEN, BLUE, CORAL)
LANE_FILLS = (REVIEW_FILL, HELP_FILL, TOOL_FILL, WARNING_FILL)
LANE_WORDS = (
    ("General facts", "reliable site"),
    ("Personal health", "adult or doctor"),
    ("Urgent distress", "crisis helpline"),
    ("Immediate danger", "local emergency\nservices"),
)


def lane(i, active=False):
    y, color = LANE_Y[i], LANE_COLORS[i]
    box = slab(12.22, 1.27, 0, y, color, LANE_FILLS[i] if active else SLATE)
    track = Line(at_xy(-1.40, y), at_xy(1.40, y), color=color, stroke_width=5, stroke_opacity=0.70)
    terminals = VGroup(Dot(track.get_start(), radius=0.061, color=color),
                       Dot(track.get_end(), radius=0.061, color=color))
    group = VGroup(box, track, terminals)
    group.box, group.track = box, track
    return group


def lane_label(i, word, side):
    multiline = "\n" in word
    return badge(word, side * 3.79, LANE_Y[i], LANE_COLORS[i], INSET, ink=TEXT,
                 size=28 if multiline else 32, width=4.08, height=0.94,
                 line_spacing=0.05 if multiline else 0.32)


def lane_labels(i):
    concern, response = LANE_WORDS[i]
    return lane_label(i, concern, -1), lane_label(i, response, 1)


def flow(scene, row, color, seconds, response):
    dot = Dot(row.track.get_start(), radius=0.17, color=color, stroke_width=2, stroke_color=INSET)
    trace = row.track.copy().set_stroke(color, width=20, opacity=0.82)
    scene.add(dot.set_z_index(2))
    scene.play(Create(trace, rate_func=linear), MoveAlongPath(dot, row.track, rate_func=linear), run_time=seconds)
    scene.play(FadeOut(dot), FadeOut(trace), emphasize(response[0], color), run_time=0.37)


def access_workspace():
    return slab(12.22, 5.58, 0, 0.07, GREEN, HELP_FILL), scope_tag(size=28)


def bridge_path():
    return ArcBetweenPoints(at_xy(-5.73, -1.29), at_xy(5.73, -1.29),
                            angle=-0.82, color=GREEN, stroke_width=8)


def access_fees():
    return (
        badge("federally funded health centers", 0, 1.59, GREEN, INSET, size=37, width=7.05, height=0.90),
        badge("fees based on income", 0, 0.55, GREEN, INSET, size=35, width=5.55, height=0.82),
    )


def survey_shell():
    return slab(10.02, 5.65, 1.14, 0.06, BLUE, SLATE)


def map_icon():
    box = paper(1.92, 2.47, at_xy(-5.04, 0.40), GREY, SLATE).set_z_index(-1)
    paths = VGroup(*(
        Line(at_xy(-5.64, y), at_xy(-4.45, y), color=color, stroke_width=5)
        for color, y in zip(LANE_COLORS, (1.12, 0.64, 0.16, -0.32))
    ))
    return VGroup(box, paths)


class S00LinkAndQuestion(SpokenScene):
    def construct(self):
        post, panel, tag, rail, helper, split = opening()
        self.add(post, panel, tag, rail, helper)
        self.at("four checks done", lead=0)
        self.play(
            LaggedStart(*(emphasize(rail[i][0], BLUE) for i in (0, 1, 3)), lag_ratio=0.25),
            post.box.animate(rate_func=there_and_back).set_fill(EXPERT_FILL), run_time=1.40,
        )
        self.at("when should you", lead=0.55)
        self.play(Create(split), run_time=0.66)
        mark = label("?", 64, AMBER, weight=BOLD).move_to(at_xy(0, 2.93))
        self.play(FadeIn(mark), run_time=0.48)
        self.play(Indicate(mark, color=YELLOW, scale_factor=1.10),
                  panel.animate(rate_func=there_and_back).set_fill("#3E5B49"), run_time=0.92)
        self.at("sleep studies", lead=0.55)
        evidence = badge("Cited sleep studies", POST_X, -1.14, REVIEWED, INSET)
        review = badge("Reviewed by a children’s doctor", POST_X, -1.14, REVIEWED, INSET)
        self.play(FadeIn(evidence), emphasize(rail[1][0], REVIEWED), run_time=0.92)
        self.at("shows a review", lead=0.45)
        self.play(swap(evidence, review, run_time=1.08),
                  emphasize(rail[3][0], REVIEWED), run_time=1.08)
        self.at("even a reliable", lead=0.85)
        self.play(FadeOut(review), FadeOut(mark), run_time=0.52)
        self.play(split.animate.set_stroke(width=6), run_time=1.24)
        self.play(split.animate.set_stroke(width=3), run_time=0.88)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Finding Reliable Help and Health Information"
    TITLE = "From Reliable Facts to Real Help"

    def construct(self):
        self.add(*opening())
        title = T(self.TITLE, 48, TEXT, font=TITLE_FONT).move_to(at_xy(0, 3.13))
        self.play(FadeIn(title, shift=UP * 0.12), run_time=0.40)
        self.wait(1.20)
        self.play(FadeOut(title), run_time=0.40)


class S02GeneralFacts(SpokenScene):
    def construct(self):
        post, panel, tag, rail, helper, split = opening()
        self.add(post, panel, tag, rail, helper, split)
        self.at("reliable websites", lead=0)
        self.play(FadeOut(rail), FadeOut(helper), run_time=0.64)
        expanded = general_facts_post()
        facts, example, habits, edge = general_facts_content()
        self.play(ReplacementTransform(post, expanded), run_time=1.37)
        self.at("they share general", lead=0.55)
        self.play(GrowFromCenter(facts[0]), run_time=0.45)
        self.play(FadeIn(facts[1]), run_time=0.37)
        self.add(facts)
        self.at("like how sleep", lead=0.29)
        self.play(FadeIn(example, shift=UP * 0.09), run_time=0.83)
        self.at("public health agencies", lead=0.85)
        agencies = badge("public health agency", HELP_X, 1.27, REVIEWED, RAIL_FILL, width=4.61, height=0.80)
        hospitals = badge("children’s hospital", HELP_X, 0.22, REVIEWED, RAIL_FILL, width=4.61, height=0.80)
        medline = badge("MedlinePlus", HELP_X, -0.83, REVIEWED, RAIL_FILL, width=4.61, height=0.80)
        self.play(ReplacementTransform(panel, general_facts_panel()), run_time=0.40)
        self.play(FadeIn(agencies, shift=UP * 0.15), run_time=0.66)
        self.at("children's hospitals", lead=0.43)
        self.play(FadeIn(hospitals, shift=UP * 0.15), run_time=0.66)
        self.at("medline plus", lead=0.50)
        self.play(FadeIn(medline, shift=UP * 0.15), run_time=0.82)
        self.at("reviewed guidance", lead=0.3)
        self.play(LaggedStart(*(emphasize(source[0], REVIEWED)
                                for source in (agencies, hospitals, medline)), lag_ratio=0.38),
                  run_time=1.49)
        self.at("those facts support", lead=0.2)
        self.play(FadeOut(VGroup(agencies, hospitals, medline)), run_time=0.55)
        self.play(FadeOut(split), run_time=0.30)
        self.play(Create(edge), run_time=0.60)
        self.play(FadeIn(habits), run_time=0.57)
        self.at("routine stress", lead=0.22)
        self.play(emphasize(habits[0], REVIEWED), run_time=0.85)
        self.finish()


class S03Predict(SpokenScene):
    def construct(self):
        post, panel, tag, general, personal, prompt, yes, no = prediction()
        rail = check_rail()
        prior_post, prior_panel = general_facts_post(), general_facts_panel()
        prior_content = VGroup(*general_facts_content())
        self.add(prior_post, prior_panel, tag, prior_content)
        self.at("now suppose", lead=0)
        self.play(FadeOut(prior_content), run_time=0.31)
        self.play(ReplacementTransform(prior_post, post),
                  ReplacementTransform(prior_panel, panel), run_time=0.61)
        self.play(FadeIn(rail), run_time=0.30)
        self.at("student looks up", lead=0)
        self.play(FadeIn(general, shift=RIGHT * 0.38), run_time=1.25)
        self.at("on a hospital", lead=0.35)
        self.play(Indicate(post.art, color=REVIEWED, scale_factor=1.06), run_time=1.08)
        self.at("next they wonder", lead=0.48)
        self.play(FadeIn(personal, shift=RIGHT * 0.38), run_time=1.53)
        self.at("waking up tired", lead=0)
        self.play(emphasize(personal[0], AMBER), run_time=1.14)
        self.at("post c is", lead=0.43)
        verified = badge("Reviewed source", POST_X, -1.13, REVIEWED, INSET, width=4.72, height=0.76)
        self.play(FadeIn(verified), post.box.animate(rate_func=there_and_back).set_fill(EXPERT_FILL),
                  run_time=1.25)
        self.at("can that reliable", lead=0.68)
        self.play(FadeOut(rail), FadeOut(verified), run_time=0.45)
        self.play(FadeIn(prompt), run_time=0.63)
        self.at("answer both questions", lead=0.21)
        self.play(LaggedStart(FadeIn(yes, shift=UP * 0.20, rate_func=linear),
                              FadeIn(no, shift=UP * 0.20, rate_func=linear), lag_ratio=0.68),
                  run_time=2.20)
        self.finish()


class S04PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(*prediction())
        self.wait(float(os.environ.get("KX_DURATION", "4.5")))


class S05RevealAndRule(SpokenScene):
    def construct(self):
        post, panel, tag, general, personal, prompt, yes, no = prediction()
        self.add(post, panel, tag, general, personal, prompt, yes, no)
        self.at("now", lead=0)  # The transcript renders the spoken “No” as “Now.”
        no[0].set_fill(REPLY_FILL).set_stroke(CORAL, width=5)
        no[1].set_fill(CORAL, opacity=1).set_stroke(CORAL)
        post.box.set_fill(SLATE)
        self.wait(1.5)
        self.at("a webpage cannot", lead=0.30)
        split = divider(CORAL)
        examine = badge("Cannot examine you", POST_X, -1.13, AMBER, INSET, width=4.72, height=0.76)
        history = badge("Doesn’t know your history", POST_X, -1.13, AMBER, INSET, width=4.72, height=0.76)
        self.play(Create(split, run_time=0.84), FadeOut(VGroup(prompt, yes, no), run_time=0.56))
        self.play(FadeIn(examine), run_time=0.65)
        self.at("know your health history", lead=0.22)
        self.play(swap(examine, history, run_time=0.81))
        self.at("work out why", lead=0.36)
        self.play(personal.animate.shift(LEFT * 0.31),
                  panel.animate.set_fill(INSET), run_time=0.74)
        self.play(personal.animate.shift(RIGHT * 0.31),
                  panel.animate.set_fill(HELP_FILL), run_time=0.73)
        self.at("use reliable websites", lead=0.68)
        left, right = separated_questions()
        left_label, right_label = boundary_labels()
        self.play(FadeOut(general), FadeOut(history), post.box.animate.set_fill(REVIEW_FILL), run_time=0.41)
        route = CubicBezier(at_xy(HELP_X, QUESTION_Y[0]), at_xy(0.56, 0.91),
                            at_xy(-1.50, -1.03), at_xy(POST_X, -1.13))
        query = Dot(route.get_start(), radius=0.13, color=REVIEWED)
        self.play(MoveAlongPath(query, route), split.animate.set_stroke(AMBER, width=3), run_time=1.08)
        self.play(FadeOut(query), FadeIn(left), run_time=0.45)
        self.at("general health facts", lead=0.2)
        self.play(FadeIn(left_label), run_time=0.71)
        self.at("turn to real helpers", lead=0.30)
        helper = person(y=0.81, scale=1.0)
        self.play(FadeIn(helper, shift=LEFT * 0.16), run_time=0.75)
        self.play(ReplacementTransform(personal, right), run_time=0.57)
        self.at("personal or urgent", lead=0.16)
        self.play(FadeIn(right_label), run_time=0.70)
        self.at("that boundary keeps", lead=0.72)
        self.play(post.box.animate.set_fill(EXPERT_FILL), split.animate.set_stroke(width=5.5), run_time=0.77)
        self.play(post.box.animate.set_fill(REVIEW_FILL),
                  split.animate.set_stroke(width=3, opacity=0.72), run_time=0.81)
        self.finish()


class S06TrustedAdults(SpokenScene):
    def construct(self):
        post, panel, tag = workspace()
        general, personal = separated_questions()
        left, right = boundary_labels()
        split = divider().set_stroke(opacity=0.72)
        helper = person(y=0.81, scale=1.0)
        self.add(post, panel, tag, general, personal, left, right, split, helper)
        self.at("for personal questions", lead=0)
        self.play(FadeOut(VGroup(general, personal, left, right, split)),
                  FadeOut(post.heading), run_time=0.54)
        parked, wide, trusted, _ = trusted_workspace()
        self.play(ReplacementTransform(post[:3], parked[:3]),
                  ReplacementTransform(panel, wide), run_time=0.90)
        self.play(FadeIn(parked.heading), run_time=0.35)
        self.at("ask a trusted adult", lead=0.27)
        self.play(ReplacementTransform(helper, trusted[:2]), run_time=0.94)
        self.play(FadeIn(trusted[2]), run_time=0.54)
        self.remove(trusted[:2], trusted[2])
        self.add(trusted)
        self.at("connects you to", lead=0.35)
        junction = Line(at_xy(2.15, 0.15), at_xy(2.50, 0.15), color=GREEN, stroke_width=5)
        self.play(Create(junction), trusted[0].animate.set_fill(HELP_FILL), run_time=1.07)
        self.play(trusted[0].animate.set_fill(INSET), run_time=0.95)
        roles, links = [], []
        for phrase, name, y, lead, seconds in (
            ("includes a parent", "parent or guardian", 1.74, 0.25, 1.04),
            ("school nurse", "school nurse", 0.66, 0.39, 0.97),
            ("counselor", "counselor", -0.42, 0.39, 0.57),
            ("teacher or coach", "teacher or coach", -1.50, 0.06, 0.90),
        ):
            self.at(phrase, lead=lead)
            role = badge(name, 4.49, y, GREEN, INSET, width=3.21, height=0.75)
            link = CubicBezier(at_xy(2.50, 0.15), at_xy(2.68, 0.15), at_xy(2.40, y), at_xy(2.76, y),
                               color=GREEN, stroke_width=3.6)
            roles.append(role)
            links.append(link)
            self.play(Succession(Create(link, run_time=seconds * 0.50),
                                 FadeIn(role, run_time=seconds * 0.50)))
        self.at("feeling cared for", lead=0.52)
        self.play(LaggedStart(*(emphasize(role[0], GREEN) for role in roles),
                              lag_ratio=0.46), run_time=1.64)
        self.at("also helps protect", lead=0.48)
        self.play(FadeOut(VGroup(junction, *links)), FadeOut(VGroup(*roles), shift=DOWN * 0.18), run_time=0.72)
        support = support_badge()
        support_anchor = support[0].get_corner(UL) + RIGHT * 0.45
        support_link = Line(trusted[0].point_at_angle(-PI / 4), support_anchor, color=GREEN, stroke_width=4)
        self.play(FadeIn(support), FadeIn(support_link), run_time=0.72)
        self.at("student health", lead=0.04)
        self.play(FadeOut(support_link), run_time=0.32)
        self.finish()


class S07Confidentiality(SpokenScene):
    def construct(self):
        parked, panel, trusted, tag = trusted_workspace()
        support = support_badge()
        self.add(parked, panel, trusted, tag, support)
        self.at("before sharing something", lead=0)
        self.play(FadeOut(parked), FadeOut(support), run_time=0.63)
        wide, _ = privacy_workspace()
        self.play(ReplacementTransform(panel, wide), run_time=0.61)
        shield_badge = shield()
        self.at("check what confidential", lead=0.81)
        self.play(FadeOut(trusted[2]), run_time=0.29)
        self.play(ReplacementTransform(trusted[:2], shield_badge[:2]), run_time=0.98)
        self.play(FadeIn(shield_badge[2]), run_time=0.58)
        self.remove(shield_badge[:2], shield_badge[2])
        self.add(shield_badge)
        self.at("keeping details private", lead=0.58)
        rules = badge("private within clear rules", 2.84, 0.86, GREEN, INSET, size=35, width=4.81, height=1.05)
        self.play(FadeIn(rules), run_time=1.02)
        self.at("not total secrecy", lead=0.38)
        secrecy = badge("total secrecy", 3.12, -0.66, AMBER, QUESTION_FILL, width=3.91, height=0.92)
        barred_lock = VGroup(
            Arc(radius=0.15, start_angle=0, angle=PI, color=AMBER, stroke_width=3)
            .move_arc_center_to(at_xy(0.61, -0.54)),
            paper(0.43, 0.31, at_xy(0.61, -0.71), AMBER, QUESTION_FILL),
        )
        slash = Line(at_xy(0.35, -0.92), at_xy(0.87, -0.41), color=AMBER, stroke_width=5)
        self.play(FadeIn(secrecy), Create(barred_lock), run_time=0.57)
        self.play(Create(slash), run_time=0.48)
        self.at("for example", lead=0.45)
        self.play(FadeOut(VGroup(rules, secrecy, barred_lock, slash)), run_time=0.55)
        chart_tab = paper(1.04, 0.39, at_xy(2.15, 0.90), BLUE, TOOL_FILL)
        chart_face = paper(2.69, 1.42, at_xy(2.86, 0.10), BLUE, TOOL_FILL)
        chart = VGroup(chart_tab, chart_face).set_z_index(-1)
        chart_name = place_label(label("patient chart", 34, BLUE), chart, dirs=(DOWN,), buff=0.27)
        self.play(FadeIn(chart, shift=RIGHT * 0.23), run_time=0.70)
        self.at("a patient's chart", lead=0.61)
        self.play(FadeIn(chart_name), run_time=0.53)
        self.at("out of public view", lead=0.40)
        self.play(FadeOut(chart_name), run_time=0.36)
        shield_badge.set_z_index(1)
        self.play(chart.animate.move_to(at_xy(-2.89, 0.35)).scale(0.72), run_time=1.20)
        self.remove(chart)
        self.at("ask up front", lead=0.54)
        speech = privacy_bubble(2.72, 0.45)
        self.play(FadeIn(speech, shift=RIGHT * 0.19), run_time=0.88)
        self.at("what must be shared", lead=0.47)
        self.play(emphasize(speech[0], BLUE), run_time=1.06)
        self.finish()


class S08FourPaths(SpokenScene):
    def construct(self):
        board, tag = privacy_workspace()
        protected = shield()
        speech = privacy_bubble(2.72, 0.45)
        self.add(board, tag, protected, speech)
        self.at("match each concern", lead=0)
        self.play(FadeOut(protected), FadeOut(speech), run_time=0.56)
        rows = [lane(i) for i in range(4)]
        self.play(FadeOut(board), LaggedStart(*(FadeIn(row, shift=RIGHT * 0.18) for row in rows),
                                             lag_ratio=0.30), run_time=1.72)
        entries = (
            (0, "general facts fit", "reliable sites", 0.63, 0.56),
            (1, "personal health fits", "fits parents", 0.72, 2.28),
            (2, "urgent emotional distress", "confidential crisis helplines", 0.50, 1.58),
            (1, "bring routine medical", "a trusted adult", 0.49, 1.89),
        )
        active = None
        for i, start, answer, lead, seconds in entries:
            row, color = rows[i], LANE_COLORS[i]
            concern, response = lane_labels(i)
            if start == "bring routine medical":
                concern = lane_label(i, "Routine medical\nquestions", -1)
                response = lane_label(i, "adult or health\nprofessional", 1)
            self.at(start, lead=lead)
            if active is not None:
                old_index, old_labels = active
                self.play(FadeOut(old_labels), rows[old_index].box.animate.set_fill(SLATE), run_time=0.33)
            self.play(row.box.animate.set_fill(LANE_FILLS[i]), FadeIn(concern), run_time=0.42)
            self.at(answer, lead=0.34)
            self.play(FadeIn(response), run_time=0.52)
            flow(self, row, color, seconds, response)
            active = i, VGroup(concern, response)
        self.at("immediate danger", lead=0.65)
        i, old_labels = active
        self.play(FadeOut(old_labels), rows[i].box.animate.set_fill(SLATE), run_time=0.43)
        danger, services = lane_labels(3)
        emergency = lane_label(3, "Medical emergency", -1)
        self.play(rows[3].box.animate.set_fill(WARNING_FILL), FadeIn(danger), run_time=0.57)
        self.at("medical emergency", lead=0.36)
        self.play(swap(danger, emergency, run_time=0.69))
        self.at("local emergency services", lead=0.51)
        self.play(FadeIn(services), run_time=0.55)
        flow(self, rows[3], CORAL, 1.51, services)
        self.finish()


def emergency_end():
    board = [lane(i, active=i == 3) for i in range(4)]
    _, services = lane_labels(3)
    emergency = lane_label(3, "Medical emergency", -1)
    return board, VGroup(emergency, services), scope_tag(size=28)


def service_icon(kind, x, y):
    """Four pictograms for the access bridge."""
    p = at_xy(x, y)
    if kind == "nurse":
        return chapter_one.post_art("C", GREEN).scale(0.73).move_to(p)
    if kind == "counselor":
        return person(x, y, scale=0.38)
    if kind == "library":
        left = Polygon(p + at_xy(-0.65, 0.35), p + at_xy(-0.11, 0.31), p + at_xy(0, 0.12),
                       p + at_xy(0, -0.44), p + at_xy(-0.65, -0.25),
                       color=GREEN, fill_color=HELP_FILL, fill_opacity=1, stroke_width=3)
        right = left.copy().flip(UP, about_point=p)
        return VGroup(left, right)
    roof = Polygon(p + at_xy(-0.66, 0.20), p + at_xy(0, 0.60), p + at_xy(0.66, 0.20),
                   color=GREEN, fill_color=HELP_FILL, fill_opacity=1, stroke_width=3)
    base = paper(1.08, 0.64, p + DOWN * 0.22, GREEN, HELP_FILL)
    door = paper(0.30, 0.35, p + DOWN * 0.36, GREEN, INSET)
    return VGroup(base, roof, door).scale(0.87, about_point=p)


def option_card(kind, name, x):
    frame = paper(2.67, 2.12, at_xy(x, 1.14), GREEN, INSET)
    icon = service_icon(kind, x, 1.57)
    text = label(name, 29, GREEN, line_spacing=0.30).move_to(at_xy(x, 0.62))
    return VGroup(frame, icon, text)


class S09AccessOptions(SpokenScene):
    def construct(self):
        rows, emergency, tag = emergency_end()
        self.add(*rows, emergency, tag)
        self.at("reaching help", lead=0)
        self.play(FadeOut(emergency), *(FadeOut(rows[i]) for i in (0, 2, 3)), run_time=0.66)
        panel, _ = access_workspace()
        track = Line(at_xy(-5.73, -0.53), at_xy(5.73, -0.53), color=GREEN, stroke_width=10)
        self.play(ReplacementTransform(rows[1].box, panel),
                  ReplacementTransform(rows[1].track, track), FadeOut(rows[1][2]), run_time=1.40)
        destination = person(4.90, 0.96, scale=0.63)
        self.play(FadeIn(destination), run_time=0.72)
        self.wait(0.81)
        self.play(FadeOut(destination), run_time=0.37)
        hurdles, gates = [], []
        for phrase, name, x, lead in (("cost travel", "cost", -4.43, 0.30), ("travel language", "travel", -1.48, 0.26),
                                       ("language or", "language", 1.48, 0.23), ("uncertainty can", "uncertainty", 4.43, 0.36)):
            self.at(phrase, lead=lead)
            block = badge(name, x, 0.14, AMBER, QUESTION_FILL, size=34, width=2.53, height=0.97)
            gate = Line(at_xy(x, -0.42), at_xy(x, -0.89), color=AMBER, stroke_width=11)
            hurdles.append(block)
            gates.append(gate)
            self.play(FadeIn(block, shift=UP * 0.16), Create(gate), run_time=0.46)
        self.at("can block access", lead=0.27)
        signal = Dot(at_xy(-5.60, -0.53), radius=0.18, color=GREEN)
        self.play(FadeIn(signal), run_time=0.36)
        self.play(signal.animate.move_to(at_xy(-4.72, -0.53)), run_time=0.68)
        self.at("free or low", lead=0.64)
        self.play(FadeOut(VGroup(*hurdles, *gates, signal)), run_time=0.48)
        bridge = bridge_path()
        self.play(ReplacementTransform(track, bridge), run_time=1.22)
        options = []
        for phrase, kind, name, x, lead, seconds in (
            ("school nurses", "nurse", "school nurse", -4.43, 0.57, 0.82),
            ("counselors", "counselor", "counselor", -1.48, 0.44, 0.68),
            ("public libraries", "library", "public library", 1.48, 0.22, 0.80),
            ("community health centers", "center", "community\nhealth center", 4.43, 0.45, 0.90),
        ):
            self.at(phrase, lead=lead)
            option = option_card(kind, name, x)
            options.append(option)
            self.play(FadeIn(option, shift=UP * 0.14), run_time=seconds)
        self.play(ShowPassingFlash(bridge.copy().set_stroke(width=12), time_width=0.34), run_time=1.13)
        self.at("availability varies", lead=0.60)
        self.play(FadeOut(VGroup(*options)), run_time=0.52)
        varied = badge("availability varies", 0, -1.63, AMBER, QUESTION_FILL, size=36, width=5.55, height=0.90)
        self.play(FadeIn(varied), run_time=0.55)
        self.at("federally funded centers", lead=0.58)
        centers, fees = access_fees()
        self.play(FadeIn(centers), run_time=0.78)
        self.at("income based fees", lead=0.44)
        self.play(FadeOut(varied), FadeIn(fees), run_time=0.97)
        self.finish()


class S10HandoffElaborate(SpokenScene):
    def construct(self):
        panel, tag = access_workspace()
        bridge = bridge_path()
        centers, fees = access_fees()
        self.add(panel, tag, bridge, centers, fees)
        self.at("next you will read", lead=0)
        icon = map_icon()
        survey = survey_shell()
        self.play(FadeOut(VGroup(centers, fees)), run_time=0.40)
        self.play(ReplacementTransform(panel, survey), ReplacementTransform(bridge, icon[1][1]), run_time=0.76)
        self.play(FadeIn(icon[0]), FadeIn(VGroup(icon[1][0], icon[1][2], icon[1][3])), run_time=0.40)
        survey_title = label("National survey", 40, BLUE).move_to(at_xy(1.14, 2.09))
        location = label("U.S. adult social media users", 34).move_to(at_xy(1.14, 1.34))
        bars = VGroup(*(
            paper(5.75, 0.41, at_xy(1.14, y), BLUE, INSET)
            for y in (0.58, -0.02, -0.62)
        ))
        self.at("national survey", lead=0)
        self.play(FadeIn(survey_title), run_time=0.63)
        self.at("united states adult", lead=0.35)
        self.play(FadeIn(location), run_time=0.65)
        self.play(LaggedStart(*(FadeIn(bar, shift=UP * 0.08) for bar in bars), lag_ratio=0.28), run_time=1.56)
        self.at("self -report survey", lead=0.40)
        meaning = label("self-report: adults’ own views", 36, BLUE).move_to(at_xy(1.14, -1.59))
        self.play(FadeIn(meaning, shift=UP * 0.16), run_time=0.90)
        self.at("answer questions about", lead=0.45)
        self.play(LaggedStart(*(emphasize(bar, BLUE) for bar in bars),
                              lag_ratio=0.40), run_time=1.68)
        self.at("then you will plan", lead=0.70)
        self.play(FadeOut(VGroup(survey_title, location, bars, meaning)), run_time=0.49)
        fair_shell = survey_shell()
        self.play(ReplacementTransform(survey, fair_shell), run_time=0.46)
        group_cards = []
        for word, x in (("Group A", -0.99), ("Group B", 3.27)):
            frame = paper(3.75, 2.27, at_xy(x, 0.87), BLUE, INSET)
            name = label(word, 38, BLUE).move_to(at_xy(x, 0.87))
            group_cards.append(VGroup(frame, name))
        self.at("a fair test", lead=0.60)
        self.play(FadeIn(group_cards[0], shift=RIGHT * 0.16),
                  FadeIn(group_cards[1], shift=LEFT * 0.16), run_time=0.77)
        self.at("the four checks", lead=0.29)
        slider_title = label("test the four checks", 33, BLUE).move_to(at_xy(1.14, -0.92))
        slider = Line(at_xy(-0.95, -1.65), at_xy(3.23, -1.65), color=BLUE, stroke_width=6)
        slider_knob = Circle(radius=0.18, color=BLUE, fill_color=TOOL_FILL, fill_opacity=1).move_to(slider)
        self.play(Create(slider), FadeIn(slider_title), run_time=0.79)
        self.play(GrowFromCenter(slider_knob), run_time=0.60)
        self.finish()


def return_cards():
    return [
        badge("trusted adult or doctor", HELP_X, 1.35, GREEN, INSET, size=33, width=4.73, height=0.83),
        badge("confidential helpline", HELP_X, 0.23, BLUE, INSET, size=33, width=4.73, height=0.83),
        badge("emergency services", HELP_X, -0.89, CORAL, INSET, size=33, width=4.73, height=0.83),
    ]


class S11Return(SpokenScene):
    def construct(self):
        post, panel, tag, rail, _, split = opening()
        self.add(post, panel, tag, rail, split)
        self.at("reviewed websites", lead=0)
        self.play(Indicate(post.art, color=REVIEWED, scale_factor=1.07), run_time=1.04)
        summary = badge("general facts", POST_X, -1.13, REVIEWED, INSET, width=4.72, height=0.76)
        self.at("solid background facts", lead=0.36)
        self.play(FadeIn(summary), run_time=0.59)
        self.play(FadeOut(rail), run_time=0.76)
        helpers = return_cards()
        links = []
        for phrase, card, color, lead, seconds in (
            ("trusted adults", helpers[0], GREEN, 0.46, 1.03),
            ("helplines", helpers[1], BLUE, 0.42, 0.83),
            ("emergency services", helpers[2], CORAL, 0.13, 0.88),
        ):
            self.at(phrase, lead=lead)
            y = card.get_y()
            link = Line(at_xy(0.0, y), at_xy(0.62, y), color=color, stroke_width=5)
            links.append(link)
            self.play(FadeIn(card, shift=RIGHT * 0.12), Create(link), run_time=seconds)
        self.at("guide personal", lead=0.18)
        self.play(LaggedStart(*(emphasize(card[0], color)
                                for card, color in zip(helpers, (GREEN, BLUE, CORAL))), lag_ratio=0.48),
                  run_time=1.61)
        self.at("ask about privacy", lead=0.52)
        privacy = privacy_bubble(HELP_X, 3.06)
        self.play(FadeIn(privacy), run_time=0.67)
        self.play(emphasize(privacy[0], BLUE), run_time=0.88)
        self.at("match every question", lead=0.46)
        self.play(FadeOut(privacy), run_time=0.39)
        for card, color, link in zip(helpers, (GREEN, BLUE, CORAL), links):
            self.play(emphasize(card[0], color),
                      ShowPassingFlash(link.copy().set_stroke(width=9)), run_time=0.53)
        self.finish()


class S12End(EndCard):
    LINE = "Reliable sites cover general facts; personal health calls for real helpers."
