"""An overhead tabletop for the movie example and the two dissonance studies.

TEAL marks observable actions, BLUE marks context and evidence, GOLD marks
private beliefs or evaluations, and PURPLE marks surface cues on the phone.
Paper position is shared across cuts whenever the same object carries over.
"""

from bp_parts import *
from bp_style import EndCard


PAPER = "#F1E8D5"
GOLD_PAPER = "#F0D59B"
BLUE_PAPER = "#CBE7EB"
PAPER_EDGE = "#CEC3B4"
INK = "#17202B"
DESK = "#181D29"
DESK_EDGE = "#252C3A"
PHONE = "#101720"
METAL = "#445269"
SCREEN = "#202938"
PURPLE = "#A888E0"
RULE = "#A99E90"
TEAL_INK = "#15565D"
GOLD_INK = "#76501B"
BLUE_INK = "#234958"
POINT = "#A96916"
QUESTION = "Change choice, same task?"

PHONE_HOME = (0, 1.45, 0)
WORDS_HOME = (-3.55, -1.57, 0)
OPINION_HOME = (3.55, -1.57, 0)
WORDS_MEET = (-2.48, -1.57, 0)
OPINION_MEET = (2.48, -1.57, 0)
ESSAY_CENTER = (-2.65, -0.02, 0)
ESSAY_NUDGE = RIGHT * 0.48
CAMPUS_CENTER = (3.96, 1.08, 0)
RATING_CENTER = (0, -0.05, 0)
SCHEMATIC_MEAN = 2.55
STANDARD_DEVIATION = 1.91
PAYMENT_SHEETS = ((-3.05, -0.52, 0), (3.05, -0.52, 0))


def tabletop():
    return RoundedRectangle(
        width=13.52, height=7.46, corner_radius=0.30,
        fill_color=DESK, fill_opacity=1, stroke_color=DESK_EDGE, stroke_width=2.5,
    ).set_z_index(-20)


def rounded(w, h, fill, outline=None, radius=0.13):
    return RoundedRectangle(
        width=w, height=h, corner_radius=radius, fill_color=fill, fill_opacity=1,
        stroke_color=outline or fill, stroke_width=2 if outline else 0,
    )


def phone(at=PHONE_HOME, w=8.10, h=3.64):
    shadow = rounded(w + 0.14, h + 0.10, "#0A0D13", radius=0.32).shift(RIGHT * 0.06 + DOWN * 0.08)
    body = rounded(w, h, PHONE, METAL, 0.28)
    face = rounded(w - 0.50, h - 0.35, SCREEN, radius=0.16)
    lens = Dot([w / 2 - 0.13, 0, 0], radius=0.043, color=METAL)
    return VGroup(shadow, body, face, lens).shift(at)


def movie_credits(offset=0.0):
    """Abstract credit rows, with all rolling travel inside the phone screen."""
    rows = VGroup()
    for y, width in ((0.55, 2.90), (0.26, 3.54), (0.00, 2.68), (-0.28, 3.88), (-0.57, 2.28)):
        color = PURPLE if y == 0.55 else "#909AB7"
        height = 0.13 if y == 0.55 else 0.075
        rows.add(rounded(width, height, color, radius=0.03).move_to([0, 1.30 + y + offset, 0]))
    return rows


def movie_desk(offset=0.0):
    return phone(), movie_credits(offset)


def index_card(text="", color=TEAL, at=ORIGIN, angle=0, w=4.66, h=1.68, size=36):
    tint = {TEAL: TEAL_INK, BLUE: BLUE_INK, GOLD: GOLD_INK}[color]
    stock = {TEAL: PAPER, BLUE: BLUE_PAPER, GOLD: GOLD_PAPER}[color] if text else PAPER
    body = rounded(w, h, stock, PAPER_EDGE)
    tab = rounded(w - 0.68, 0.12, color, radius=0.05).move_to([0, h / 2 - 0.22, 0])
    label = fit_text(text, max_w=w - 0.52, size=size, min_size=28, color=tint, weight=BOLD)
    label.shift(DOWN * 0.09).set_z_index(2)
    card = VGroup(body, tab, label).rotate(angle).move_to(at)
    card.body, card.tab, card.label = body, tab, label
    return card


def movie_cards(words_at=WORDS_HOME, opinion_at=OPINION_HOME, opinion="I was bored"):
    return (
        index_card("That was fun", TEAL, words_at, -0.065),
        index_card(opinion, GOLD, opinion_at, 0.065),
    )


def paper(w, h, at, heading="", size=35, heading_inset=0.57, rows=0, accent=BLUE):
    body = rounded(w, h, PAPER, PAPER_EDGE, 0.12).move_to(at)
    title_y = at[1] + h / 2 - heading_inset
    title = fit_text(heading, max_w=w - 0.56, size=size, min_size=28, color=INK, weight=BOLD)
    title.move_to([at[0], title_y, 0]).set_z_index(2)
    mark = rounded(min(1.12, w - 0.5), 0.07, accent, radius=0.03)
    mark.move_to([at[0], min(title_y - 0.37, title.get_bottom()[1] - 0.14), 0]).set_z_index(1)
    lines = VGroup()
    for k in range(rows):
        y = min(title_y - 0.92, mark.get_center()[1] - 0.39) - k * 0.40
        lines.add(Line([at[0] - w / 2 + 0.43, y, 0], [at[0] + w / 2 - 0.43, y, 0],
                       color=RULE, stroke_width=1.8))
    page = VGroup(body, title, mark, lines)
    page.body, page.title, page.mark, page.lines = body, title, mark, lines
    return page


def rating_sheet(at, heading="Private enjoyment"):
    return paper(4.90, 4.12, at, heading, rows=5)


def payment_chips():
    return VGroup(*[
        boxed_label(label, BLUE_INK, size=30, pad=0.20, fill_opacity=0.12)
        .move_to([x, -2.07, 0])
        for label, (x, _, _) in zip(("Paid", "Not paid"), PAYMENT_SHEETS)
    ])


def essay_page():
    page = paper(7.20, 6.10, ESSAY_CENTER, "Support the policy", size=40,
                 heading_inset=2.03, rows=0)
    x, y, _ = ESSAY_CENTER
    page.lines.add(*[
        Line([x - 2.96, y - 0.73 - 0.42 * k, 0], [x + 2.96, y - 0.73 - 0.42 * k, 0],
             color=RULE, stroke_width=1.8) for k in range(5)
    ])
    return page


def campus_phone(policy="Unpopular policy", credit=True):
    device = phone(CAMPUS_CENTER, w=4.78, h=3.20)
    x, y, _ = CAMPUS_CENTER
    notice = rounded(3.76, 1.86, "#27354A", "#51657E").move_to([x, y + 0.28, 0])
    icon = VGroup(
        Polygon([-0.44, 0.13, 0], [0, 0.37, 0], [0.44, 0.13, 0], color=BLUE,
                fill_color=BLUE, fill_opacity=1, stroke_width=0),
        *[Rectangle(width=0.10, height=0.23, stroke_width=0, fill_color=BLUE,
                    fill_opacity=1).move_to([dx, -0.04, 0]) for dx in (-0.26, 0, 0.26)],
        Line([-0.43, -0.20, 0], [0.43, -0.20, 0], color=BLUE, stroke_width=3),
    ).move_to([x, y + 0.65, 0])
    label = fit_text(policy, max_w=3.42, size=34, min_size=28, color=TEXT, weight=BOLD)
    label.move_to([x, y - 0.10, 0])
    attribution = T("Vaidis et al., 2024", 28, BLUE).move_to([x, y - 1.03, 0]) if credit else VGroup()
    return device, VGroup(notice, icon, label, attribution)


def tuition_opinion():
    return index_card("Strong opinion", GOLD, (CAMPUS_CENTER[0], -1.90, 0), 0.065)


def prediction_world():
    page = essay_page()
    prompt_back = rounded(5.38, 0.88, BLUE_INK).move_to(page.title)
    page.title.set_color(PAPER)
    page.add(prompt_back)
    page.prompt_back = prompt_back
    page.mark.set_opacity(0)
    device, notice = campus_phone()
    options = VGroup(
        index_card(color=BLUE, at=(-4.22, 2.14, 0), angle=0.04, w=2.68, h=0.96),
        index_card(color=BLUE, at=(-1.08, 2.14, 0), angle=-0.04, w=2.68, h=0.96),
    )
    question = question_card(QUESTION, y=-0.12, size=36, color=GOLD_INK)
    question.set_x(ESSAY_CENTER[0])
    return page, device, notice, options, question


def compact_essay(x, heading="Support the policy", y=-1.07):
    return paper(4.04, 3.74, (x, y, 0), heading, size=29, rows=4)


def rating_scale():
    sheet = paper(12.35, 5.86, RATING_CENTER, "Policy support", heading_inset=1.65)
    sheet.mark.set_opacity(0)
    # A horizontal response instrument with unit ticks, using the component's
    # coordinate map. The vertical axis is absent because nothing is plotted.
    scale = Plot(box=(-4.68, 4.68, 0, 1), xr=(1, 9), yr=(0, 1), xticks=range(1, 10),
                 color=INK, size=30, stroke=3.8)
    scale.axes.remove(scale.axes[1])
    scale.tick_labels.shift(DOWN * 0.13)
    endpoints = VGroup(
        T("Strongly disagree", 32, INK).move_to([-4.28, -1.06, 0]),
        T("Strongly agree", 32, INK).move_to([4.28, -1.06, 0]),
    )
    instructions = boxed_label("You may decline", BLUE_INK, size=30, pad=0.19,
                               fill_opacity=0.06).move_to([0, 2.11, 0])
    # Place the point at an unnumbered schematic position, not at a reported mean.
    point = Dot(scale.pt(SCHEMATIC_MEAN, 0), radius=0.135, color=POINT, stroke_width=0)
    point.set_z_index(2)
    average = place_label(T("Average", 34, GOLD_INK, weight=BOLD), point,
                          dirs=(UP,), buff=0.16)
    tag = scope_tag(size=28, color=GOLD_INK).move_to([0, -1.45, 0])
    return sheet, scale, endpoints, instructions, VGroup(point, average, tag)


def sample_spread(scale):
    # Center the schematic bracket on the mean, offset just above the rating axis.
    rise = UP * 0.19
    center = scale.pt(SCHEMATIC_MEAN, 0) + rise
    left = scale.pt(SCHEMATIC_MEAN - STANDARD_DEVIATION, 0)
    right = scale.pt(SCHEMATIC_MEAN + STANDARD_DEVIATION, 0)
    guides = VGroup(*[
        VMobject(color=POINT, stroke_width=5).set_points_as_corners([center, end + rise, end])
        for end in (left, right)
    ])
    panel = rounded(7.80, 0.94, "#4E3C25", "#978059").move_to([0, -2.25, 0])
    label = T("Standard deviation", 34, PAPER, weight=BOLD).move_to([-1.55, -2.25, 0])
    value = boxed_label(f"{STANDARD_DEVIATION:.2f} points", INK, size=34, pad=0.20,
                        stroke=0, fill_opacity=1).move_to([2.00, -2.25, 0])
    value.box.set_fill(GOLD)
    return guides, panel, label, value


def overlap_pages():
    labels = VGroup(
        boxed_label("Essay assignment", BLUE_INK, size=30, box=(4.12, 0.58), pad=0.18,
                    fill_opacity=0.10).move_to([-2.48, -2.02, 0]),
        boxed_label("Neutral essay", INK, size=30, box=(3.42, 0.58), pad=0.18,
                    fill_opacity=0.07).move_to([2.48, -2.02, 0]),
    )
    # The paper slips overlap below the two fixed group labels.
    left = rounded(3.64, 0.38, "#396775", BLUE_INK, radius=0.06).move_to([-0.78, -2.57, 0])
    right = rounded(3.64, 0.38, "#7C664B", "#543F2C", radius=0.06).move_to([0.78, -2.68, 0])
    return labels, left, right


def spool(at):
    rims = VGroup(
        rounded(0.69, 0.30, "#A38A70", radius=0.07),
        rounded(0.51, 0.48, "#D8C29F", radius=0.08).shift(UP * 0.18),
        rounded(0.68, 0.27, "#E5CEAA", radius=0.07).shift(UP * 0.44),
    )
    return rims.move_to(at)


def spool_tray():
    tray = rounded(5.62, 4.40, "#6E655E", "#A99B8E", 0.19).move_to([-3.32, -0.58, 0])
    insert = rounded(5.02, 3.80, "#514C4F", radius=0.14).move_to(tray)
    sites = [np.array([x, y, 0.0]) for y in (0.57, -0.47, -1.51) for x in (-4.94, -3.86, -2.78, -1.70)]
    marks = VGroup(*[rounded(0.77, 0.63, "#3E3B44").move_to(site) for site in sites])
    contents = VGroup(*[spool(site) for site in sites[:-2]])
    return VGroup(tray, insert, marks, contents), sites[-2:]


def peg_board():
    board = rounded(4.46, 4.46, "#86786D", "#C1AE98", 0.16).move_to([3.42, -0.58, 0])
    pegs = VGroup()
    for row in range(6):
        for col in range(8):
            pos = [1.71 + 0.49 * col, 0.99 - 0.62 * row, 0]
            base = rounded(0.35, 0.35, "#5D5455", radius=0.05).move_to(pos)
            top = rounded(0.26, 0.26, "#D9C3A8", radius=0.042).move_to(pos)
            notch = Line([0, -0.075, 0], [0, 0.075, 0], color="#6A584D", stroke_width=2.4).move_to(pos)
            pegs.add(VGroup(base, VGroup(top, notch)))
    return VGroup(board, pegs), [pegs[i][1] for i in (30, 29, 28, 27)]


def hand(at, pinching=False):
    """An overhead hand silhouette with a working finger or a spool grip."""
    skin = "#C78D70"
    palm = rounded(0.66, 0.84, skin, radius=0.29).move_to([0.50, -0.42, 0])
    cuff = rounded(0.62, 0.36, "#536984", radius=0.08).move_to([0.69, -0.89, 0])
    if pinching:
        finger = rounded(0.79, 0.18, skin, radius=0.08).move_to([0.10, 0.04, 0])
        thumb = rounded(0.67, 0.20, skin, radius=0.09).rotate(-0.14).move_to([0.12, -0.41, 0])
    else:
        finger = rounded(0.98, 0.22, skin, radius=0.09).rotate(-0.31).move_to([0.06, -0.13, 0])
        thumb = rounded(0.51, 0.21, skin, radius=0.09).rotate(-0.36).move_to([0.30, -0.49, 0])
    return VGroup(cuff, palm, thumb, finger).shift(at)


def flip_page(page, next_page, run_time=0.85):
    """Turn a sheet through its edge, exchanging the two faces at the fold."""
    return Succession(
        FadeOut(VGroup(page.title, page.mark, page.lines), run_time=run_time * 0.18),
        page.body.animate(run_time=run_time * 0.29).stretch(0.025, 0),
        ReplacementTransform(page.body, next_page.body, run_time=run_time * 0.33),
        FadeIn(VGroup(next_page.title, next_page.mark, next_page.lines), run_time=run_time * 0.20),
    )


def chat_bubble():
    bubble = boxed_label("That was fun", BG, size=35, pad=0.31, stroke=0,
                         fill_opacity=1).move_to([0, 0.93, 0])
    bubble.box.set_fill(TEAL, 1)
    tail = Polygon([-0.54, 0.54, 0], [-0.16, 0.54, 0], [-0.53, 0.28, 0],
                   stroke_width=0, fill_color=TEAL, fill_opacity=1)
    return VGroup(tail, bubble)


class S00Hook(SpokenScene):
    def construct(self):
        device, credits = movie_desk(-0.53)
        words, opinion = movie_cards()
        self.add(tabletop(), device, credits)
        self.at("attitudes can guide actions")
        bubble = chat_bubble()
        self.play(FadeIn(bubble, shift=DOWN * 0.35), credits.animate.shift(UP * 0.27), run_time=1.20)
        self.at("can a compliment")
        self.play(credits.animate.shift(UP * 0.49), run_time=2.45, rate_func=linear)
        self.at("you call a boring movie")
        self.play(FadeOut(bubble), FadeIn(words.body, shift=LEFT * 0.65),
                  FadeIn(words.tab, shift=LEFT * 0.65), run_time=0.92)
        self.at("to spare a friend's")
        self.play(FadeIn(opinion.body, shift=RIGHT * 0.65), FadeIn(opinion.tab, shift=RIGHT * 0.65),
                  run_time=0.90)
        self.at("your words say")
        self.play(FadeIn(words.label), run_time=0.72)
        self.at("your private opinion")
        self.play(FadeIn(opinion.label), run_time=0.75)
        self.finish()


class S01Title(TitleCard):
    TITLE = "When Actions Test Beliefs"
    LESSON = "Social Thinking: Attributions and Attitudes"

    def construct(self):
        device, credits = movie_desk(0.23)
        self.add(tabletop(), device, credits, *movie_cards())
        title = T(self.TITLE, 54, TEXT, font=TITLE_FONT).move_to([0, -2.98, 0])
        self.play(FadeIn(title, shift=DOWN * 0.13), credits.animate.shift(UP * 0.20),
                  run_time=0.58)
        self.play(credits.animate.shift(UP * 0.23), run_time=1.15, rate_func=linear)
        self.wait(0.28)


class S02Dissonance(SpokenScene):
    def construct(self):
        device, credits = movie_desk(0.66)
        words, opinion = movie_cards()
        self.add(tabletop(), device, credits, words, opinion)
        self.at("an uncomfortable clash")
        self.play(words.animate.move_to(WORDS_MEET), opinion.animate.move_to(OPINION_MEET),
                  run_time=2.28)
        self.at("is called cognitive dissonance")
        name = caption("Cognitive dissonance", size=40, color=GOLD, y=-3.23).set_x(0)
        self.play(FadeIn(name, shift=DOWN * 0.17),
                  words.animate.rotate(-0.07).shift(UP * 0.16),
                  opinion.animate.rotate(0.07).shift(DOWN * 0.12), run_time=1.22)
        self.at("when two beliefs clash")
        self.play(words.body.animate.set_fill(GOLD_PAPER), words.tab.animate.set_fill(GOLD),
                  words.label.animate.set_color(GOLD_INK), run_time=0.76)
        self.at("you could take back")
        self.play(words.body.animate.set_fill(PAPER), words.tab.animate.set_fill(TEAL),
                  words.label.animate.set_color(TEAL_INK), FadeOut(name), run_time=0.38)
        self.play(FadeOut(words, shift=LEFT * 1.30), run_time=0.70)
        self.at("tell yourself you were")
        context = index_card("Spare their\nfeelings", BLUE, (0, -1.57, 0), w=2.65, h=1.68, size=31)
        words.rotate(0.07).move_to([-3.83, -1.57, 0])
        self.play(FadeIn(words, shift=RIGHT * 0.40),
                  opinion.animate.rotate(-0.07).move_to([3.83, -1.57, 0]), run_time=0.73)
        self.play(FadeIn(context, shift=DOWN * 0.46), run_time=0.52)
        self.at("deciding the movie had")
        self.play(FadeOut(context, shift=DOWN * 0.34), run_time=0.39)
        self.play(words.animate.move_to(WORDS_HOME), opinion.animate.move_to(OPINION_HOME),
                  run_time=0.43)
        possible = index_card("It had its moments", GOLD, OPINION_HOME, 0.065)
        self.play(swap(opinion.label, possible.label, run_time=1.10))
        self.at("could ease the tension")
        opinion.remove(opinion.label)
        opinion.add(possible.label)
        self.play(opinion.animate.rotate(-0.065), run_time=1.13)
        self.finish()


class S03PaymentSetup(SpokenScene):
    def construct(self):
        device, credits = movie_desk(0.66)
        words, opinion = movie_cards(opinion="It had its moments")
        opinion.rotate(-0.065)
        self.add(tabletop(), device, credits, words, opinion)
        self.at("ask someone to speak")
        self.play(words.animate.shift(UP * 0.24), FadeOut(credits), run_time=1.30)
        self.at("what they report privately")
        private = paper(4.75, 1.72, OPINION_HOME, "Private opinion", heading_inset=0.74, accent=GOLD)
        self.play(FadeOut(opinion, shift=DOWN * 0.3), run_time=0.48)
        self.play(FadeIn(private, shift=RIGHT * 0.45), run_time=1.15)
        self.at("help test for a shift")
        study_phone = phone((0, 2.56, 0), w=6.44, h=1.60)
        self.play(Transform(device, study_phone), run_time=1.35)
        self.at("festinger and carlsmith")
        authors = T("Festinger and Carlsmith", 35, TEXT).move_to([0, 2.78, 0])
        year = T("1959", 28, BLUE).move_to([0, 2.27, 0])
        self.play(FadeIn(authors), FadeIn(year), run_time=0.57)
        self.at("with dull tasks")
        tray, targets = spool_tray()
        board, selected = peg_board()
        self.remove(words, private)
        self.play(FadeIn(tray, shift=RIGHT * 0.52), run_time=0.75)
        self.play(FadeIn(board, shift=LEFT * 0.50), run_time=0.72)
        self.at("packed spools")
        start = np.array([-2.85, -0.57, 0])
        loose = spool(start)
        grip = hand(start, pinching=True)
        self.play(FadeIn(loose), FadeIn(grip), run_time=0.25)
        self.play(loose.animate.move_to(targets[0]), grip.animate.shift(targets[0] - start), run_time=0.63)
        self.play(FadeOut(grip, shift=RIGHT * 0.30), run_time=0.28)
        self.at("turned pegs")
        finger = hand(selected[0].get_center())
        self.play(FadeIn(finger, shift=RIGHT * 0.35), run_time=0.22)
        for peg in selected[:3]:
            self.play(finger.animate.move_to(peg.get_center() + RIGHT * 0.15 + DOWN * 0.42),
                      Rotate(peg, angle=-PI / 2), run_time=0.30)
        task_words = index_card("The tasks were fun", TEAL, (0, -3.22, 0), w=5.60, h=0.75, size=31)
        self.play(FadeOut(finger, shift=DOWN * 0.20), FadeIn(task_words, shift=DOWN * 0.08), run_time=0.38)
        self.finish()


class S04PaymentRatings(SpokenScene):
    def construct(self):
        words = index_card("The tasks were fun", TEAL, (2.90, 1.62, 0), w=5.48, h=1.94, size=41)
        payment = index_card("Payment", BLUE, (-3.50, 1.62, 0), w=3.85, h=1.94, size=40)
        self.add(tabletop(), words)
        self.at("students were paid")
        self.play(FadeIn(payment, shift=LEFT * 0.67), run_time=1.15)
        self.play(payment.animate.shift(RIGHT * 0.91), run_time=1.16)
        self.at("others went straight")
        direct = rating_sheet(PAYMENT_SHEETS[1])
        self.play(FadeOut(words, shift=UP * 0.55), FadeOut(payment, shift=LEFT * 0.65),
                  FadeIn(direct, shift=UP * 0.66), run_time=0.94)
        self.at("an interviewer who didn't")
        paid = rating_sheet(PAYMENT_SHEETS[0])
        self.play(FadeIn(paid, shift=LEFT * 0.65), run_time=0.90)
        self.at("know their group")
        left_back = rating_sheet(PAYMENT_SHEETS[0], "")
        right_back = rating_sheet(PAYMENT_SHEETS[1], "")
        left_back.mark.set_opacity(0)
        right_back.mark.set_opacity(0)
        self.play(flip_page(paid, left_back), flip_page(direct, right_back))
        self.at("how enjoyable the tasks")
        self.play(flip_page(left_back, paid, 1.15), flip_page(right_back, direct, 1.15))
        self.at("average ratings differed", lead=0.58)
        self.play(FadeIn(payment_chips(), shift=UP * 0.14), run_time=0.62)
        self.at("across groups in this study")
        self.play(Indicate(paid.title, color=GOLD_INK, scale_factor=1.05),
                  Indicate(direct.title, color=GOLD_INK, scale_factor=1.05), run_time=1.10)
        self.at("60 male undergraduates")
        sample = T("60 male undergraduates", 34, BLUE).move_to([0, 2.50, 0])
        self.play(FadeIn(sample, shift=UP * 0.24), run_time=0.73)
        self.finish()


class S05PredictChoice(SpokenScene):
    def construct(self):
        paid, direct = [rating_sheet(at) for at in PAYMENT_SHEETS]
        groups = payment_chips()
        sample = T("60 male undergraduates", 34, BLUE).move_to([0, 2.50, 0])
        page, device, notice, options, question = prediction_world()
        page.mark.set_opacity(1)
        page.title.set_color(INK)
        self.add(tabletop(), paid, direct, groups, sample)
        self.at("acting against a belief")
        self.play(FadeOut(direct, shift=RIGHT * 0.47), FadeOut(groups), FadeOut(sample), run_time=0.95)
        blank = paper(7.20, 6.10, ESSAY_CENTER, "", heading_inset=2.03)
        blank.mark.set_opacity(0)
        blank.lines.add(*page.lines.copy())
        self.play(flip_page(paid, blank, 1.65))
        self.at("strength of that pull")
        self.play(FadeIn(device, shift=RIGHT * 0.59), run_time=1.50)
        self.at("and colleagues tested")
        self.play(FadeIn(notice, shift=DOWN * 0.18), run_time=1.32)
        self.at("essays supporting an")
        self.remove(blank.body, blank.lines)
        self.add(page.body, page.lines)
        self.play(FadeIn(VGroup(page.title, page.mark)), run_time=1.16)
        self.at("unpopular campus policy")
        options[0].shift(UP * 0.12 + LEFT * 0.24).rotate(0.12)
        options[1].shift(UP * 0.12 + RIGHT * 0.24).rotate(-0.12)
        self.play(FadeIn(options[0], shift=RIGHT * 0.55), run_time=0.76)
        self.play(FadeIn(options[1], shift=LEFT * 0.55), run_time=0.77)
        self.at("how could you vary")
        self.play(FadeIn(question, shift=DOWN * 0.19), run_time=1.06)
        self.at("while keeping the writing task")
        self.play(FadeOut(page.mark),
                  options[0].animate.rotate(-0.12).shift(DOWN * 0.12 + RIGHT * 0.24),
                  options[1].animate.rotate(0.12).shift(DOWN * 0.12 + LEFT * 0.24),
                  run_time=1.08)
        self.at("task the same")
        self.play(FadeOut(page.title), run_time=0.20)
        page.title.set_color(PAPER)
        self.play(GrowFromEdge(page.prompt_back, LEFT), run_time=1.18, rate_func=linear)
        self.play(FadeIn(page.title), run_time=0.41)
        self.finish()


class S06PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(tabletop(), *prediction_world())
        self.wait(4.5)


class S07RevealChoice(SpokenScene):
    def construct(self):
        page, device, notice, _, _ = prediction_world()
        page.remove(page.prompt_back)
        page.title.set_color(INK)
        self.add(tabletop(), page, device, notice)
        first = compact_essay(-4.26)
        second = compact_essay(0)
        neutral = compact_essay(4.48, "Neutral essay")
        phone_target = phone((0, 2.54, 0), w=5.36, h=1.55)
        campus = T("Unpopular policy", 33, TEXT).move_to([0, 2.54, 0])
        self.at("two groups got")
        self.play(FadeOut(notice), FadeOut(page.title), FadeOut(page.lines), run_time=0.42)
        self.play(Transform(device, phone_target), ReplacementTransform(page.body, first.body), run_time=0.80)
        self.play(FadeIn(VGroup(first.title, first.mark, first.lines)),
                  FadeIn(second, shift=RIGHT * 0.61), FadeIn(campus), run_time=1.05)
        self.at("one group was told")
        choice = index_card("You may decline", BLUE, (-4.26, 1.37, 0), w=4.09, h=0.94, size=30)
        self.play(FadeIn(VGroup(choice.body, choice.tab), shift=UP * 0.42), run_time=0.75)
        self.at("they could decline")
        self.play(FadeIn(choice.label), run_time=0.72)
        self.at("the other got")
        low = index_card("Essay assignment", BLUE, (0, 0.81, 0), w=4.09, h=0.95, size=30)
        # The assignment rests on the sheet above its prompt, so make room first.
        self.play(first.animate.shift(DOWN * 0.55), second.animate.shift(DOWN * 0.55),
                  choice.animate.shift(DOWN * 0.56), run_time=1.05)
        self.at("no mention of choice")
        self.play(FadeIn(low, shift=DOWN * 0.26), run_time=0.95)
        self.at("a third group")
        self.play(FadeIn(neutral, shift=RIGHT * 0.55), run_time=1.54)
        self.at("keeping the prompt the same")
        self.play(Indicate(first.title, color=BLUE_INK, scale_factor=1.04),
                  Indicate(second.title, color=BLUE_INK, scale_factor=1.04), run_time=1.63)
        self.at("researchers test")
        self.play(VGroup(first, second, choice, low).animate.shift(UP * 0.38), run_time=1.60)
        self.at("choice instructions made")
        self.play(Indicate(choice.tab, color=BLUE, scale_factor=1.09),
                  Indicate(low.tab, color=BLUE, scale_factor=1.09), run_time=1.0)
        self.finish()


class S08ReadMean(SpokenScene):
    def construct(self):
        sheet, scale, endpoints, instructions, average = rating_scale()
        essay = compact_essay(0, y=-1.24)
        self.add(tabletop(), essay)
        self.at("after writing")
        self.play(FadeOut(essay.title), FadeOut(essay.mark), FadeOut(essay.lines), run_time=0.49)
        self.play(Transform(essay.body, sheet.body), run_time=0.94)
        self.at("rated their support")
        self.play(FadeIn(sheet.title), Create(scale.axes), Create(scale.ticks), run_time=0.99)
        self.at("one to nine")
        self.play(FadeIn(scale.tick_labels), FadeIn(endpoints), run_time=0.99)
        self.at("take the group told")
        self.play(FadeIn(instructions, shift=UP * 0.42), run_time=1.18)
        self.at("their average shows")
        self.play(GrowFromCenter(average[0]), run_time=0.55)
        self.at("where the group's ratings")
        self.play(FadeIn(average[1]), FadeIn(average[2]), run_time=0.68)
        self.at("how spread out")
        _, panel, _, _ = sample_spread(scale)
        panel.stretch(0.27, 0)
        self.play(FadeIn(panel, shift=DOWN * 0.24), run_time=1.38)
        self.finish()


class S09ReadSpread(SpokenScene):
    def construct(self):
        sheet, scale, endpoints, instructions, average = rating_scale()
        guides, panel, label, value = sample_spread(scale)
        panel.stretch(0.27, 0)
        self.add(tabletop(), sheet, scale, endpoints, instructions, average, panel)
        self.at("standard deviation describes")
        self.play(panel.animate.stretch(1 / 0.27, 0), run_time=1.26)
        self.play(FadeIn(label), run_time=0.52)
        self.at("how widely scores")
        self.play(Create(guides[0]), Create(guides[1]), run_time=2.14)
        self.at("it was 1 .91")
        self.play(FadeIn(value, shift=UP * 0.12), run_time=0.82)
        self.at("the other groups")
        self.play(FadeOut(VGroup(panel, label, value, guides)), run_time=0.55)
        labels, left, right = overlap_pages()
        left_target, right_target = left.get_center(), right.get_center()
        left.set_x(labels[0].get_x())
        right.set_x(labels[1].get_x())
        self.play(FadeIn(labels), FadeIn(left), FadeIn(right), run_time=1.13)
        self.at("individual ratings overlapped")
        self.play(left.animate.move_to(left_target), right.animate.move_to(right_target), run_time=1.70)
        self.at("the average alone hides")
        self.play(Indicate(average[0], color=POINT, scale_factor=1.44), run_time=1.35)
        self.finish()


class S10Scope(SpokenScene):
    def construct(self):
        sheet, scale, endpoints, instructions, average = rating_scale()
        labels, left, right = overlap_pages()
        device, tuition = campus_phone("Tuition hike", credit=False)
        self.add(tabletop(), sheet, scale, endpoints, instructions, average, labels, left, right)
        self.at("the main analysis")
        self.play(FadeOut(VGroup(scale, endpoints, instructions, average, labels, left, right, sheet.title)),
                  run_time=0.88)
        blank = paper(7.20, 6.10, ESSAY_CENTER)
        blank.mark.set_opacity(0)
        self.play(Transform(sheet.body, blank.body), run_time=0.56)
        self.play(FadeIn(device, shift=LEFT * 0.32), run_time=0.42)
        self.at("3 ,822 students")
        x, y, _ = CAMPUS_CENTER
        data = VGroup(
            T("3,822 students", 39, BLUE, weight=BOLD).move_to([x, y + 0.58, 0]),
            T("38 labs", 38, TEXT, weight=BOLD).move_to([x, y - 0.51, 0]),
        )
        self.play(FadeIn(data[0], shift=DOWN * 0.18), run_time=0.96)
        self.at("across 38 labs")
        self.play(FadeIn(data[1], shift=DOWN * 0.18), run_time=0.96)
        self.at("being told you could decline")
        cards = VGroup(
            boxed_label("You may decline", BLUE_INK, size=31, pad=0.22, fill_opacity=0.07),
            boxed_label("Essay assignment", BLUE_INK, size=31, pad=0.22, fill_opacity=0.07),
        ).arrange(DOWN, buff=0.44).move_to([-2.65, 0.89, 0])
        self.play(FadeIn(cards[0], shift=UP * 0.36), run_time=0.61)
        self.play(FadeIn(cards[1], shift=DOWN * 0.36), run_time=0.61)
        self.at("no reliable difference")
        result = T("No reliable difference", 37, INK, weight=BOLD).move_to([-2.65, -0.89, 0])
        self.play(FadeIn(result, shift=DOWN * 0.18), run_time=0.90)
        self.at("this classic test")
        self.play(FadeOut(cards, shift=LEFT * 0.35), run_time=0.82)
        self.at("most sites asked")
        self.play(FadeOut(result), FadeOut(data), run_time=0.50)
        page = essay_page()
        blank.body = sheet.body
        self.play(flip_page(blank, page, 1.12), FadeIn(tuition), run_time=1.12)
        self.at("strong opinions may resist")
        opinion = tuition_opinion()
        self.play(FadeIn(opinion, shift=RIGHT * 0.35), run_time=0.78)
        self.at("the pull of a short essay")
        self.play(page.animate.shift(ESSAY_NUDGE), run_time=1.20)
        self.finish()


class S11Return(SpokenScene):
    def construct(self):
        page = essay_page().shift(ESSAY_NUDGE)
        device, tuition = campus_phone("Tuition hike", credit=False)
        words, opinion = movie_cards()
        strong_opinion = tuition_opinion()
        original_device, credits = movie_desk(-0.10)
        self.add(tabletop(), page, device, tuition, strong_opinion)
        self.at("back at the movie")
        self.play(FadeOut(page, shift=LEFT * 0.68), FadeOut(tuition), FadeOut(strong_opinion), run_time=0.34)
        self.play(Transform(device, original_device), FadeIn(words, shift=RIGHT * 0.50),
                  FadeIn(opinion, shift=LEFT * 0.40), run_time=0.72)
        self.play(FadeIn(credits), run_time=0.28)
        self.at("rethinking it could")
        self.play(words.animate.move_to(WORDS_MEET), opinion.animate.move_to(OPINION_MEET), run_time=0.72)
        self.at("ease the discomfort")
        alternative = index_card("It had its moments", GOLD, OPINION_MEET, 0.065)
        self.play(swap(opinion.label, alternative.label, run_time=0.84))
        opinion.remove(opinion.label)
        opinion.add(alternative.label)
        self.play(opinion.animate.rotate(-0.065).shift(RIGHT * 0.18), run_time=1.0)
        self.at("to see whether beliefs moved")
        self.play(words.animate.shift(LEFT * 0.58), opinion.animate.shift(RIGHT * 0.58),
                  run_time=0.75)
        parked = phone((0, 2.57, 0), w=5.36, h=1.54)
        first = rating_sheet((-0.15, -0.48, 0), "Private rating")
        self.at("ask what people think privately")
        self.play(FadeOut(words, shift=LEFT * 0.58), FadeOut(opinion, shift=RIGHT * 0.48),
                  FadeOut(credits), Transform(device, parked), GrowFromCenter(first.body), run_time=0.91)
        self.play(FadeIn(VGroup(first.title, first.mark, first.lines)),
                  FadeOut(device, shift=UP * 0.32), run_time=0.51)
        self.at("how much their answers vary")
        responses = VGroup(*[
            Dot(line.point_from_proportion(position), radius=0.105, color=POINT, stroke_width=0)
            for line, position in zip(first.lines, (0.24, 0.75, 0.52, 0.14, 0.86))
        ])
        self.play(LaggedStart(*[GrowFromCenter(dot) for dot in responses], lag_ratio=0.25), run_time=1.40)
        first.add(responses)
        self.at("to see whether a shift lasts")
        self.play(first.animate.shift(LEFT * 2.52), run_time=0.88)
        self.at("check again later")
        later = rating_sheet((2.86, -0.48, 0), "Later rating")
        self.play(FadeIn(later, shift=RIGHT * 0.60), run_time=0.94)
        self.play(VGroup(first, later).animate.shift(LEFT * 0.10 + UP * 0.16), run_time=0.44)
        self.finish()


class S12End(EndCard):
    LINE = "Test whether actions shift beliefs\nby asking private opinions, not just averages."
