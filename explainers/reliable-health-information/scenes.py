"""Four Checks for Health Claims. The same schematic posts carry the comparison."""

import os

from bp_parts import *
from bp_style import EndCard

# Color map: GREY = unassessed posts, GOLD = surface clues and questions,
# BLUE = checking tools, TEAL = expert-reviewed guidance, RED = warning signs,
# GREEN = people who can help, TEXT = neutral reading text.
CONDENSED = "Avenir Next Condensed"
SLATE = "#303A49"
INSET = "#1C2531"
RAIL_FILL = "#253947"
DATE_FILL = "#574835"
LOOK_FILL = "#43566D"
QUESTION_FILL = "#55503B"
WARNING_FILL = "#613D47"
WARNING_RAIL_FILL = "#774852"
REPLY_FILL = "#AA4D51"
REVIEW_FILL = "#2E5B64"
EXPERT_FILL = "#306B77"
TOOL_FILL = "#34566B"
AMBER = GOLD
CORAL = RED
REVIEWED = "#63CDD0"
POST_NAMES = {
    "A": "Post A • video",
    "B": "Post B • .org page",
    "C": "Post C • hospital",
}
BOARD_X = (-4.23, 0, 4.23)
RAIL_X = (-4.65, -1.55, 1.55, 4.65)
QUESTIONS = ("1. Who runs it?", "2. Who pays?", "3. What evidence?", "4. When updated?")
CHECK_NAMES = ("Source", "Funding", "Evidence", "Last review")


def at_xy(x, y):
    return np.array([x, y, 0.0])


def paper(w, h, at, color=GREY, fill=SLATE):
    return RoundedRectangle(
        width=w, height=h, corner_radius=0.18, stroke_color=color,
        stroke_width=2.5, fill_color=fill, fill_opacity=1,
    ).move_to(at)


def page_art(color):
    """A document thumbnail used for pages and outside references."""
    leaf = paper(1.16, 1.44, ORIGIN, color, INSET)
    strokes = VGroup(*[
        Line(at_xy(-0.33, y), at_xy(right, y), stroke_width=4, color=color)
        for y, right in [(0.32, 0.29), (0, 0.34), (-0.32, 0.08)]
    ])
    return VGroup(leaf, strokes)


def post_art(key, color):
    if key == "A":
        preview = paper(1.8, 1.19, ORIGIN, color, INSET)
        play = Triangle(fill_color=color, fill_opacity=1, stroke_width=0)
        play.rotate(-PI / 2).scale_to_fit_height(0.48).move_to(ORIGIN)
        return VGroup(preview, play)
    if key == "B":
        return page_art(color)
    if key == "C":
        building = paper(1.66, 1.28, ORIGIN, color, INSET)
        cross = VGroup(
            Line(LEFT * 0.31, RIGHT * 0.31, color=color, stroke_width=8),
            Line(DOWN * 0.31, UP * 0.31, color=color, stroke_width=8),
        )
        return VGroup(building, cross)
    return page_art(color)


def post_card(key, x, y, w, h, color=GREY, title=None):
    """Build the same post at a board, comparison, or focus position."""
    box = paper(w, h, at_xy(x, y), color)
    box.set_z_index(-2)
    title = title or POST_NAMES[key]
    if "\n" in title:
        heading = T(title, 30, font=CONDENSED, weight=BOLD, line_spacing=0.35)
        header_offset, rule_offset = 0.58, 1.12
    else:
        heading = fit_text(title, max_w=w - 0.45, size=32, min_size=28, weight=BOLD)
        header_offset, rule_offset = 0.47, 0.86
    heading.move_to(at_xy(x, y + h / 2 - header_offset))
    rule = Line(
        at_xy(x - w / 2 + 0.3, y + h / 2 - rule_offset),
        at_xy(x + w / 2 - 0.3, y + h / 2 - rule_offset),
        stroke_width=2, color=color, stroke_opacity=0.58,
    )
    rule.set_z_index(-1)
    art = post_art(key, color).scale(1.24).move_to(at_xy(x, y - 0.05)).set_z_index(-1)
    result = VGroup(box, rule, art, heading)
    result.key = key
    result.box, result.rule, result.art, result.heading = box, rule, art, heading
    result.badge_at = at_xy(x, y - h / 2 + 0.63)
    return result


def board_post(key, color=GREY):
    x = BOARD_X["ABC".index(key)]
    post = post_card(key, x, -0.05, 3.91, 4.95, color)
    if key == "C":
        post.rule.set_stroke(opacity=1)
    return post


def board_posts():
    return [board_post(key) for key in POST_NAMES]


def hook_end_posts(title_beat=False):
    a, b, c = posts = board_posts()
    a.box.set_fill(QUESTION_FILL if title_beat else WARNING_FILL)
    b.box.set_fill(QUESTION_FILL)
    c.box.set_fill(LOOK_FILL)
    return posts


def board_badges(posts, first="2.4M likes", first_color=AMBER):
    return post_badge(posts[0], first, first_color), post_badge(posts[1], ".org", AMBER)


def post_badge(post, text, color, size=30):
    return boxed_label(text, color, size=size, min_size=28, pad=0.15, fill_opacity=0.07).move_to(post.badge_at)


def wide_posts(keys, colors=(GREY, GREY)):
    return [
        post_card(key, x, 0, 5.8, 5.12, color)
        for key, x, color in zip(keys, (-3.02, 3.02), colors)
    ]


def comparison_posts(c_color=GREY):
    return [
        post_card("B", -3.02, 0.72, 5.77, 3.96),
        post_card("C", 3.02, 0.72, 5.77, 3.96, c_color),
    ]


def focused_b(y=0.55):
    return post_card("B", 0, y, 5.9, 4.12)


def focus_a(color=GREY):
    return post_card("A", -2.9, 0, 6.45, 5.36, color)


def inspection_a():
    return post_card("A", 0, 0.72, 5.77, 3.96)


def scope():
    return scope_tag(size=28)


def outline(post, color, fill):
    """Change a post’s status without moving its contents."""
    art = post_art(post.key, color).scale(1.24).move_to(post.art).set_z_index(-1)
    return AnimationGroup(
        post.box.animate.set_stroke(color).set_fill(fill),
        post.rule.animate.set_stroke(color),
        Transform(post.art, art),
    )


def underline_at(x, y, width=2.15, color=BLUE):
    return Line(at_xy(x - width / 2, y), at_xy(x + width / 2, y), color=color, stroke_width=6)


class CheckRail(VGroup):
    """The same four check slots, with room below the heading for evidence."""

    def __init__(self, headings=QUESTIONS):
        super().__init__()
        self.boxes = VGroup()
        for x in RAIL_X:
            box = paper(2.92, 1.72, at_xy(x, -2.53), BLUE, RAIL_FILL)
            box.set_stroke(width=0).set_z_index(-2)
            self.boxes.add(VGroup(box, underline_at(x, -1.69, width=2.58)))
        self.headings = VGroup(*[self.heading(i, text) for i, text in enumerate(headings)]).set_z_index(2)
        self.add(self.boxes, self.headings)

    def heading(self, i, text):
        return T(text, 29, BLUE, font=CONDENSED).move_to(
            at_xy(RAIL_X[i], -2.02)
        ).set_z_index(2)

    def clue(self, i, text, color):
        return T(text, 28, color, font=CONDENSED, line_spacing=0.35).move_to(
            at_xy(RAIL_X[i], -2.79)
        )

    def highlight(self, i, fill, accent):
        box, top = self.boxes[i]
        return AnimationGroup(box.animate.set_fill(fill), top.animate.set_color(accent))

    def show_reviews(self):
        for i in C_CLUES:
            box, top = self.boxes[i]
            box.set_fill(REVIEW_FILL)
            top.set_color(REVIEWED)

    def mark_review(self, i):
        return AnimationGroup(Create(self.tick(i)), self.highlight(i, REVIEW_FILL, REVIEWED))

    def tick(self, i):
        x = RAIL_X[i]
        return VMobject(color=REVIEWED, stroke_width=3.5).set_points_as_corners([
            at_xy(x - 0.11, -3.15), at_xy(x - 0.025, -3.23), at_xy(x + 0.12, -3.08)
        ])

    def beam(self, i, post, color):
        """Trace an inspection from its check slot toward the post being read."""
        x = RAIL_X[i]
        goal = post.get_x() + np.clip(x - post.get_x(), -2.35, 2.35)
        return VMobject(color=color, stroke_width=4).set_points_as_corners([
            at_xy(x, -1.57), at_xy(x, -1.49), at_xy(goal, -1.45), at_xy(goal, -1.35)
        ])


B_CLUES = {
    0: "No named\nmedical reviewers",
    1: "Paid course ads",
    3: "Updated 2016",
}
C_CLUES = {
    0: "Children’s hospital",
    2: "Cited sleep studies",
    3: "Reviewed last year",
}


def rail_clues(rail, clues, color):
    return VGroup(*[
        VGroup(rail.clue(i, line, color), rail.tick(i)) for i, line in clues.items()
    ])


def choice(text, y):
    box = paper(2.46, 1.18, at_xy(4.48, y), AMBER, SLATE)
    ring = Circle(radius=0.22, color=AMBER, stroke_width=3).move_to(at_xy(3.83, y))
    label = T(text, 33).next_to(ring, RIGHT, buff=0.2)
    return VGroup(box, ring, label)


def prediction():
    """The final voiced prediction frame and the still pause share this builder."""
    post = focused_b()
    date = post_badge(post, "Updated this year", AMBER)
    question = question_card("Fresh date alone: reliable?", y=3.17, size=40, color=AMBER).question
    question.set_x(0)
    return post, date, question, choice("Yes", 0.96), choice("No", -0.52), scope()


def balance():
    """A single tilt toward the payment illustrates the risk of biased advice."""
    pivot = at_xy(3.6, 0.22)
    base = Polygon(
        pivot + DOWN * 0.07, pivot + LEFT * 0.65 + DOWN * 1.04,
        pivot + RIGHT * 0.65 + DOWN * 1.04,
        color=CORAL, stroke_width=3, fill_color=CORAL, fill_opacity=0.18,
    )
    bar = Line(pivot + LEFT * 1.72, pivot + RIGHT * 1.72, color=CORAL, stroke_width=7)
    advice = page_art(GREY).scale(0.48).move_to(pivot + LEFT * 1.46 + UP * 0.55)
    coin = Circle(radius=0.4, color=CORAL, stroke_width=3, fill_color=INSET, fill_opacity=1)
    coin.move_to(pivot + RIGHT * 1.42 + UP * 0.54)
    money = T("$", 31, CORAL).move_to(coin)
    return base, VGroup(bar, advice), VGroup(coin, money), pivot


class S00Hook(SpokenScene):
    def construct(self):
        a, b, c = posts = board_posts()
        c.rule.set_stroke(opacity=0.58)
        self.add(*(VGroup(p.box, p.rule, p.art) for p in posts), scope())
        q = T("?", 60, AMBER, weight=BOLD).move_to(at_xy(0, 3.09))
        self.at("how can you tell")
        self.play(FadeIn(q, shift=UP * 0.36), run_time=0.94)
        self.at("which health claim", lead=0)
        self.play(LaggedStart(*(FadeIn(p.heading) for p in posts), lag_ratio=0.5), run_time=2.2)
        self.at("three sleep posts")
        self.play(LaggedStart(*(p.box.animate.set_fill(LOOK_FILL) for p in posts), lag_ratio=0.48),
                  run_time=2.46)
        self.at("in 60 seconds", lead=0.15)
        self.play(FadeOut(q), *(p.box.animate.set_fill(SLATE) for p in posts), run_time=0.89)
        likes, org = board_badges(posts)
        self.at("one video has")
        self.play(GrowFromCenter(likes.box), a.box.animate.set_fill(QUESTION_FILL), run_time=0.75)
        self.play(FadeIn(likes.label), run_time=0.4)
        likes = VGroup(likes.box, likes.label)
        self.at("sells a spray", lead=0.5)
        self.play(swap(likes, post_badge(a, "$29 spray", CORAL), run_time=1.1),
                  a.box.animate.set_fill(WARNING_FILL), run_time=1.1)
        self.at("another ends in")
        self.play(FadeIn(org, shift=UP * 0.2), b.box.animate.set_fill(QUESTION_FILL), run_time=0.85)
        self.at("a hospital", lead=0.65)
        self.play(c.rule.animate.set_stroke(opacity=1), c.box.animate.set_fill(LOOK_FILL), run_time=0.8)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Finding Reliable Help and Health Information"
    TITLE = "Four Checks for Health Claims"

    def construct(self):
        posts = hook_end_posts()
        spray, org = board_badges(posts, "$29 spray", CORAL)
        self.add(*posts, spray, org, scope())
        title = T(self.TITLE, 48, TEXT, font=TITLE_FONT).move_to(at_xy(0, 3.13))
        self.play(FadeIn(title, shift=UP * 0.14), run_time=0.48)
        likes, _ = board_badges(posts)
        self.play(swap(spray, likes, run_time=0.73),
                  posts[0].box.animate.set_fill(QUESTION_FILL), run_time=0.73)
        self.wait(0.79)


class S02SurfaceClues(SpokenScene):
    def construct(self):
        posts = hook_end_posts(title_beat=True)
        old_likes, org = board_badges(posts)
        a, b = wide_posts("AB")
        self.add(*posts, old_likes, org, scope())
        self.at("quick surface clues")
        self.play(FadeOut(posts[2], shift=RIGHT * 0.25), FadeOut(old_likes), FadeOut(org), run_time=0.75)
        self.play(ReplacementTransform(posts[0], a), ReplacementTransform(posts[1], b), run_time=1.45)
        likes = post_badge(a, "2.4M likes", AMBER)
        self.at("likes show")
        self.play(FadeIn(likes, shift=UP * 0.15), a.box.animate.set_fill(QUESTION_FILL), run_time=0.66)
        reactions = post_badge(a, "Reactions ≠ accuracy", AMBER)
        self.at("people react", lead=0.1)
        self.play(swap(likes, reactions, run_time=1.25),
                  a.box.animate.set_fill(LOOK_FILL), run_time=1.25)
        self.at("feeds that reward reactions")
        self.play(FadeOut(a.art), FadeOut(reactions), run_time=0.55)
        accurate = boxed_label("Accurate post", TEXT, size=31, box=(4.25, 0.88), fill_opacity=0.09)
        accurate.move_to(at_xy(-3.02, 0.57))
        emotional = boxed_label("Emotional post", AMBER, size=31, box=(4.25, 0.88), fill_opacity=0.19)
        emotional.move_to(at_xy(-3.02, -0.72))
        self.play(FadeIn(accurate), FadeIn(emotional, shift=UP * 0.26), run_time=1.0)
        self.at("favor emotional posts")
        self.play(FadeOut(accurate), run_time=0.33)
        self.play(emotional.animate.shift(UP * 1.63), run_time=0.84)
        accurate.move_to(at_xy(-3.02, -0.84))
        self.play(FadeIn(accurate), run_time=0.44)
        self.at("a org ending", lead=0.5)
        org = post_badge(b, ".org", AMBER, size=40)
        self.play(FadeOut(emotional), FadeOut(accurate), FadeIn(org),
                  b.box.animate.set_fill(QUESTION_FILL), a.box.animate.set_fill(SLATE), run_time=0.64)
        self.play(FadeIn(a.art), run_time=0.42)
        review = post_badge(b, "Review unconfirmed", CORAL)
        self.at("confirm review", lead=0.3)
        self.play(swap(org, review, run_time=0.95))
        register = post_badge(b, "Almost anyone can register", CORAL)
        self.at("almost anyone can register", lead=0.35)
        self.play(swap(review, register, run_time=0.95),
                  b.box.animate.set_fill(WARNING_FILL), run_time=0.95)
        self.finish()


def verified_social():
    post = post_card("C", 0, -0.05, 3.91, 4.95, REVIEWED, "Verified hospital")
    return post, post_badge(post, "Social media post", REVIEWED)


def finished_hospital():
    post = board_post("C", REVIEWED)
    post.box.set_stroke(width=5).set_fill(REVIEW_FILL)
    return post


class S03LiteracyAndReliable(SpokenScene):
    def construct(self):
        wide_a, wide_b = wide_posts("AB")
        register = post_badge(wide_b, "Almost anyone can register", CORAL)
        wide_b.box.set_fill(WARNING_FILL)
        a, b, c = board_posts()
        self.add(wide_a, wide_b, register, scope())
        self.at("instead of guessing")
        self.play(FadeOut(register), run_time=0.35)
        self.play(ReplacementTransform(wide_a, a), ReplacementTransform(wide_b, b), run_time=0.92)
        self.play(FadeIn(c), run_time=0.33)
        lens = boxed_label("Health literacy", BLUE, size=31, pad=0.18).move_to(at_xy(-4.23, 3.09))
        self.at("health literacy", lead=0)
        self.play(FadeIn(lens), run_time=0.55)
        self.at("finding judging and using", lead=0.05)
        self.play(lens.animate.shift(RIGHT * 8.08), run_time=3.65, rate_func=smooth)
        self.at("spot a reliable source", lead=0.42)
        self.play(outline(c, REVIEWED, REVIEW_FILL), run_time=0.85)
        reliable = post_badge(c, "Reliable source", REVIEWED)
        self.play(FadeIn(reliable, shift=UP * 0.16), run_time=0.7)
        expertise = post_badge(c, "Expert review", REVIEWED)
        self.at("expert review", lead=0.46)
        self.play(swap(reliable, expertise, run_time=0.85),
                  c.box.animate.set_fill(EXPERT_FILL), run_time=0.85)
        self.at("social media", lead=0.35)
        self.play(FadeOut(lens), FadeOut(expertise), FadeOut(a), FadeOut(b), run_time=0.85)
        social, social_label = verified_social()
        self.play(FadeIn(social, shift=RIGHT * 0.45), run_time=1.0)
        self.at("verified hospitals", lead=0.45)
        self.play(FadeIn(social_label), social.box.animate.set_fill(TOOL_FILL), run_time=0.75)
        self.at("share accurate guidance", lead=0.6)
        self.play(
            social.box.animate.set_stroke(REVIEWED, width=5).set_fill(REVIEW_FILL),
            c.box.animate.set_stroke(REVIEWED, width=5).set_fill(REVIEW_FILL),
            run_time=1.28,
        )
        self.finish()


class S04WarningSigns(SpokenScene):
    def construct(self):
        previous_c = finished_hospital()
        social, social_label = verified_social()
        social.box.set_stroke(REVIEWED, width=5).set_fill(REVIEW_FILL)
        self.add(previous_c, social, social_label, scope())
        a = focus_a()
        self.at("two warning signs")
        self.play(FadeOut(social_label), FadeOut(social, shift=RIGHT * 0.35),
                  FadeOut(previous_c, shift=RIGHT * 0.35), run_time=0.6)
        self.play(FadeIn(a, shift=RIGHT * 0.45), run_time=1.15)
        button = post_badge(a, "$29 spray", CORAL, 36)
        button.shift(UP * 0.18)
        base, lever, coin, pivot = balance()
        lens = underline_at(button.get_x(), button.get_bottom()[1] - 0.18, width=2.02)
        balance_panel = paper(5.12, 5.36, at_xy(pivot[0], 0), CORAL, INSET).set_z_index(-2)
        self.at("conflict of interest", lead=0.55)
        self.play(FadeIn(button), Create(lens), FadeIn(balance_panel),
                  Create(base), Create(lever[0]), run_time=0.7)
        conflict = T("Conflict of interest", 36, CORAL, weight=BOLD).move_to(at_xy(pivot[0], 2.19))
        self.play(FadeIn(conflict), FadeIn(lever[1]), lens.animate.set_color(CORAL), run_time=0.78)
        self.at("when money risks", lead=0.15)
        self.play(FadeIn(coin, shift=DOWN * 0.35), run_time=1.0)
        self.play(Rotate(VGroup(lever, coin), angle=-0.32, about_point=pivot),
                  balance_panel.animate.set_fill(WARNING_FILL), run_time=1.95)
        self.at("make money from", lead=0.3)
        link = Arrow(
            at_xy(a.box.get_right()[0], pivot[1]), at_xy(balance_panel.get_left()[0], pivot[1]),
            buff=0.07, color=CORAL, stroke_width=5, tip_length=0.17,
        )
        self.play(GrowArrow(link), run_time=0.9)
        self.play(button.box.animate.set_stroke(CORAL, width=5),
                  a.box.animate.set_fill(WARNING_FILL), run_time=0.75)
        self.at("claiming an untested", lead=0.45)
        self.play(FadeOut(button), FadeOut(link), FadeOut(conflict), FadeOut(base),
                  FadeOut(lever), FadeOut(coin), FadeOut(lens), FadeOut(balance_panel),
                  FadeOut(a.art), a.box.animate.set_fill(SLATE), run_time=0.7)
        promise = claim_card(a, "“Fixes mornings overnight”")
        self.at("fixes tired mornings", lead=0.38)
        self.play(FadeIn(promise, shift=UP * 0.25), run_time=0.95)
        self.at("health misinformation", lead=0.55)
        warning = claim_card(a, "Health misinformation")
        self.play(swap(promise, warning, run_time=1.05), a.box.animate.set_fill(WARNING_FILL), run_time=1.05)
        self.at("presented as fact", lead=0.65)
        self.play(a.box.animate.set_stroke(CORAL, width=5), warning.box.animate.set_fill(CORAL, opacity=0.29),
                  run_time=1.25)
        self.finish()


def claim_card(post, text):
    card = boxed_label(text, CORAL, size=39, min_size=32, box=(5.55, 1.66), pad=0.27,
                       fill_opacity=0.15).move_to(at_xy(post.get_x(), -0.05))
    card.label.set_color(TEXT)
    return card


class S05FourChecksRule(SpokenScene):
    def construct(self):
        old_a = focus_a(CORAL)
        old_a.box.set_fill(WARNING_FILL).set_stroke(CORAL, width=5)
        old_a.art.set_opacity(0)
        warning = claim_card(old_a, "Health misinformation")
        warning.box.set_fill(CORAL, opacity=0.29)
        a = inspection_a()
        rail = CheckRail(CHECK_NAMES)
        self.add(old_a, warning)
        self.at("reliable health information")
        self.play(FadeOut(warning), run_time=0.28)
        self.play(ReplacementTransform(old_a, a), run_time=1.03)
        lens = underline_at(a.get_x(), -1.51, width=2.35)
        self.play(Create(lens), run_time=0.36)
        for index, cue in enumerate(("its source", "funding", "evidence", "last review")):
            self.at(cue, lead=0.27)
            self.play(FadeIn(rail.boxes[index], shift=UP * 0.12),
                      lens.animate.set_x(RAIL_X[index]), run_time=0.28)
            self.play(FadeIn(rail.headings[index]), run_time=0.29)
        self.at("national institutes of health")
        tag = T("Based on NIH guides", 30, BLUE).move_to(at_xy(0, 3.18))
        self.play(FadeOut(lens), FadeIn(tag), a.box.animate.set_fill(TOOL_FILL), run_time=0.75)
        self.at("four core checks", lead=0.42)
        self.play(LaggedStart(*(rail.highlight(i, TOOL_FILL, BLUE) for i in range(4)),
                              lag_ratio=0.48), run_time=2.5)
        self.play(a.box.animate.set_fill(SLATE), run_time=0.51)
        for index, cue in enumerate(("ask who runs it", "who pays for it", "what evidence backs it", "when it was updated")):
            self.at(cue, lead=0.36)
            self.play(swap(rail.headings[index], rail.heading(index, QUESTIONS[index]), run_time=0.68),
                      rail.highlight(index, RAIL_FILL, BLUE), run_time=0.68)
        self.finish()


class S06CompareBAndC(SpokenScene):
    def construct(self):
        a = inspection_a()
        rail = CheckRail()
        tag = T("Based on NIH guides", 30, BLUE).move_to(at_xy(0, 3.18))
        b, c = comparison_posts()
        self.add(rail, a, tag)
        self.at("test post b and post c")
        self.play(FadeOut(a), FadeOut(tag), run_time=0.55)
        self.play(FadeIn(b, shift=RIGHT * 0.55), FadeIn(c, shift=LEFT * 0.55), run_time=1.3)
        previous, values = None, []
        for index, cue in ((0, "names no medical reviewers"), (1, "advertises a paid"), (3, "dates back to")):
            self.at(cue, lead=0.55)
            beam = rail.beam(index, b, CORAL)
            switch = FadeOut(previous) if previous else b.box.animate.set_fill(LOOK_FILL)
            self.play(Create(beam), switch, run_time=0.7)
            value = rail.clue(index, B_CLUES[index], TEXT)
            self.play(FadeIn(value, shift=UP * 0.1), rail.highlight(index, WARNING_RAIL_FILL, CORAL),
                      run_time=0.66)
            values.append(value)
            previous = beam
        self.at("post c names", lead=0.85)
        self.play(FadeOut(VGroup(*values, previous)), b.box.animate.set_fill(SLATE),
                  *(rail.highlight(i, RAIL_FILL, BLUE) for i in B_CLUES), run_time=0.55)
        self.play(outline(c, REVIEWED, REVIEW_FILL), run_time=0.75)
        beam = rail.beam(0, c, REVIEWED)
        self.play(Create(beam), run_time=0.55)
        self.play(FadeIn(rail.clue(0, C_CLUES[0], REVIEWED)), rail.mark_review(0), run_time=0.56)
        self.at("cites sleep studies", lead=0.35)
        next_beam = rail.beam(2, c, REVIEWED)
        self.play(FadeOut(beam), Create(next_beam), run_time=0.63)
        self.play(FadeIn(rail.clue(2, C_CLUES[2], REVIEWED)), rail.mark_review(2), run_time=0.58)
        self.at("doctor reviewed it", lead=0.64)
        beam = rail.beam(3, c, REVIEWED)
        self.play(FadeOut(next_beam), Create(beam), run_time=0.64)
        doctor = rail.clue(3, "Children’s doctor\nreviewed", REVIEWED)
        self.play(FadeIn(doctor), run_time=0.46)
        self.at("last year", lead=0.05)
        self.play(swap(doctor, rail.clue(3, C_CLUES[3], REVIEWED), run_time=0.62),
                  FadeOut(beam), rail.mark_review(3), run_time=0.62)
        self.finish()


class S07Predict(SpokenScene):
    def construct(self):
        b, c = comparison_posts(REVIEWED)
        rail = CheckRail()
        old = rail_clues(rail, C_CLUES, REVIEWED)
        rail.show_reviews()
        c.box.set_fill(REVIEW_FILL)
        post, date, question, yes, no, tag = prediction()
        old_date = post_badge(post, "Updated 2016", AMBER)
        self.add(b, c, rail, old)
        self.at("change just 1 detail")
        self.play(FadeOut(old), FadeOut(c),
                  *(rail.highlight(i, RAIL_FILL, BLUE) for i in C_CLUES), run_time=0.61)
        self.play(ReplacementTransform(b, post), run_time=1.3)
        old_value = rail.clue(3, B_CLUES[3], AMBER)
        self.play(FadeIn(old_date), FadeIn(old_value), run_time=0.76)
        self.at("update its 2016 date", lead=0.16)
        self.play(FadeOut(old_date.label, shift=UP * 0.27), FadeOut(old_value), run_time=0.65)
        self.play(old_date.box.animate.stretch(0.08, 1), run_time=0.48)
        self.at("this year", lead=0.3)
        self.play(ReplacementTransform(old_date.box, date.box), run_time=0.43)
        current = rail.clue(3, "Updated this year", AMBER)
        self.play(FadeIn(date.label, shift=UP * 0.14), FadeIn(current),
                  rail.highlight(3, DATE_FILL, AMBER), run_time=0.65)
        self.at("missing reviewer names", lead=0.4)
        missing = rail.clue(0, B_CLUES[0], TEXT)
        self.play(FadeIn(missing), run_time=0.78)
        self.at("paid course ads", lead=0.48)
        paid = rail.clue(1, B_CLUES[1], TEXT)
        self.play(FadeIn(paid), run_time=0.9)
        self.at("does that fresh", lead=0.65)
        self.play(FadeOut(VGroup(rail, current, missing, paid)), run_time=0.67)
        self.play(FadeIn(question), FadeIn(tag), run_time=0.63)
        self.play(LaggedStart(FadeIn(yes, shift=LEFT * 0.56), FadeIn(no, shift=LEFT * 0.72),
                              lag_ratio=0.7), run_time=2.87)
        self.finish()


class S08PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(*prediction())
        self.wait(float(os.environ.get("KX_DURATION", "4.5")))


class S09Reveal(SpokenScene):
    def construct(self):
        post, date, question, yes, no, tag = prediction()
        self.add(post, date, question, yes, no, tag)
        self.at("now", lead=0)
        no[0].set_fill(REPLY_FILL).set_stroke(CORAL)
        no[1].set_fill(TEXT, opacity=1).set_stroke(TEXT)
        self.wait(1.5)
        self.play(FadeOut(yes), FadeOut(no), FadeOut(question), run_time=0.5)
        rail = CheckRail()
        self.at("health knowledge improves")
        self.play(FadeOut(tag), run_time=0.3)
        self.play(FadeIn(rail.boxes), run_time=0.68)
        self.play(LaggedStart(*(FadeIn(label) for label in rail.headings), lag_ratio=0.24), run_time=1.25)
        self.at("date fits the topic", lead=0.6)
        new_date = rail.clue(3, "Updated this year", AMBER)
        self.play(FadeIn(new_date), rail.highlight(3, DATE_FILL, AMBER), run_time=0.92)
        self.at("date alone cannot", lead=0.45)
        limit = T("Date alone isn’t enough", 39, AMBER, weight=BOLD).move_to(at_xy(0, 3.17))
        self.play(FadeIn(limit, shift=UP * 0.15), run_time=0.88)
        b, c = comparison_posts(REVIEWED)
        self.at("postbe still names", lead=0.72)
        self.play(FadeOut(date), run_time=0.34)
        self.play(ReplacementTransform(post, b), run_time=0.82)
        missing = rail.clue(0, B_CLUES[0], CORAL)
        self.play(FadeIn(missing), run_time=0.69)
        self.at("advertises a paid", lead=0.4)
        paid = rail.clue(1, B_CLUES[1], CORAL)
        self.play(FadeIn(paid), run_time=0.62)
        # Start the transition after "course" ends at 16.60 s.
        self.at("paid sleep course", lead=-1.0)
        self.play(FadeOut(VGroup(missing, paid, new_date)), rail.highlight(3, RAIL_FILL, BLUE),
                  run_time=0.2)
        c.box.set_fill(REVIEW_FILL)
        self.play(FadeIn(c, shift=LEFT * 0.38), FadeIn(rail_clues(rail, C_CLUES, REVIEWED)),
                  *(rail.highlight(i, REVIEW_FILL, REVIEWED) for i in C_CLUES),
                  FadeOut(limit), run_time=0.4)
        self.finish()


def outside_reference(x):
    return post_card("R", x, 0.22, 3.36, 4.99, REVIEWED, "Outside medical\nreference")


def outside_post():
    return post_card("U", 0, 0.22, 3.96, 4.99, AMBER, "Unfamiliar source")


def search_connection(side):
    return VMobject(color=BLUE, stroke_width=5).set_points_as_corners([
        at_xy(side * 2.11, -0.5), at_xy(side * 2.38, -0.5),
        at_xy(side * 2.73, 0.5), at_xy(side * 2.96, 0.5),
    ])


class S10OutsideReference(SpokenScene):
    def construct(self):
        b, c = comparison_posts(REVIEWED)
        rail = CheckRail()
        values = rail_clues(rail, C_CLUES, REVIEWED)
        rail.show_reviews()
        c.box.set_fill(REVIEW_FILL)
        self.add(b, c, rail, values)
        unknown = outside_post()
        self.at("source feels unfamiliar", lead=0.72)
        self.play(FadeOut(values), FadeOut(b), FadeOut(c), run_time=0.65)
        self.play(FadeOut(rail), run_time=0.45)
        self.play(FadeIn(unknown, shift=UP * 0.32), FadeIn(scope()), run_time=1.0)
        left, right = outside_reference(-4.76), outside_reference(4.76)
        links = [search_connection(-1), search_connection(1)]
        self.at("compare its claim", lead=0.48)
        self.play(Create(links[0]), Create(links[1]), unknown.box.animate.set_fill(QUESTION_FILL),
                  run_time=1.44)
        self.at("reliable sources outside", lead=0.7)
        self.play(LaggedStart(FadeIn(left, shift=LEFT * 0.22), FadeIn(right, shift=RIGHT * 0.22),
                              lag_ratio=0.5), run_time=1.65)
        self.at("those sources can help", lead=0.4)
        scans = [Dot(path.get_end(), radius=0.09, color=BLUE) for path in links]
        self.play(*[MoveAlongPath(dot, path.copy().reverse_points()) for dot, path in zip(scans, links)],
                  left.box.animate.set_fill(REVIEW_FILL), right.box.animate.set_fill(REVIEW_FILL),
                  rate_func=linear, run_time=1.95)
        missing = post_badge(unknown, "Evidence missing?", CORAL)
        self.at("lack evidence", lead=0.5)
        self.play(FadeOut(VGroup(*scans)), FadeIn(missing),
                  unknown.box.animate.set_fill(WARNING_FILL), run_time=0.85)
        hedge = caption("Helps check, no guarantee", 30, color=TEXT)
        hedge.set_x(-3.55)
        self.at("without guaranteeing accuracy")
        self.play(FadeIn(hedge), run_time=0.85)
        self.finish()


def recap_posts():
    return [
        post_card(key, x, 0.72, 3.91, 3.96, CORAL if key != "C" else REVIEWED)
        for key, x in zip(POST_NAMES, BOARD_X)
    ]


def helper():
    """A person beside the page, with the same visual weight as the post art."""
    head = Circle(radius=0.51, color=GREEN, fill_color=GREEN, fill_opacity=0.28, stroke_width=4)
    head.move_to(at_xy(3.48, 0.83))
    body = RoundedRectangle(
        width=2.4, height=1.58, corner_radius=0.64, color=GREEN,
        fill_color=GREEN, fill_opacity=0.28, stroke_width=4,
    ).move_to(at_xy(3.48, -0.52))
    return VGroup(body, head)


class S11ReturnAndHandoff(SpokenScene):
    def construct(self):
        a, b, c = recap_posts()
        rail = CheckRail()
        self.add(a, b, c, rail.boxes)
        self.at("checking who runs")
        self.play(FadeIn(rail.headings[0], shift=UP * 0.12), run_time=0.68)
        for index, phrase in ((1, "pays for backs"), (2, "backs"), (3, "updates a post")):
            self.at(phrase, lead=0.23)
            self.play(FadeIn(rail.headings[index], shift=UP * 0.12), run_time=0.48)
        self.at("separate reviewed guidance", lead=0.45)
        self.play(FadeOut(a, shift=LEFT * 0.25), FadeOut(b, shift=LEFT * 0.25), run_time=0.9)
        center = post_card("C", 0, 0.72, 5.77, 3.96, REVIEWED)
        self.play(ReplacementTransform(c, center), run_time=1.07)
        checks = rail_clues(rail, C_CLUES, REVIEWED)
        self.play(LaggedStart(*(FadeIn(clue) for clue in checks), lag_ratio=0.33), run_time=1.2)
        self.at("adds 1 final note", lead=0.55)
        self.play(FadeOut(rail), FadeOut(checks), run_time=0.77)
        hospital = post_card("C", -2.62, 0, 6.19, 5.36, REVIEWED)
        self.play(ReplacementTransform(center, hospital), run_time=1.33)
        general = post_badge(hospital, "General facts", REVIEWED, 34)
        self.at("shares general facts", lead=0.45)
        self.play(FadeIn(general), hospital.box.animate.set_fill(REVIEW_FILL), run_time=0.87)
        cannot = post_badge(hospital, "Cannot examine you", AMBER, 33)
        self.at("cannot examine your body", lead=0.36)
        self.play(swap(general, cannot, run_time=0.9), hospital.box.animate.set_fill(SLATE),
                  run_time=0.9)
        self.at("next comes knowing")
        person = helper()
        note = post_badge(hospital, "Parent and doctor", GREEN, 33)
        self.play(swap(cannot, note, run_time=1.2))
        self.at("ask a real person", lead=0.4)
        self.play(FadeIn(person.scale(1.22), shift=LEFT * 0.55), run_time=1.35)
        self.finish()


class S12End(EndCard):
    LINE = "Check the source, funding, evidence, and date before trusting advice."
