"""Biomedical Treatments and Choosing Care.

Colour map: WHITE people and ordinary text; TEAL psychological care; BLUE
biomedical care and neural signals; GOLD research and monitoring; PURPLE
patient priorities and circumstances. Every inset is a page on the same
overhead consultation table.
"""

from bp_parts import *
from bp_style import EndCard

PURPLE = "#A888E0"
TABLE = "#303A49"
TABLE_RIM = "#485467"
PAPER = "#18232F"
INK = "#EDF0F7"
QUESTION = "What could complicate care?"
OPEN_NOTEBOOK = "#2E5359"
SIGNAL_CARD = "#305367"


def pt(x, y):
    return np.array([x, y, 0.0])


def surface(w, h, color, at=ORIGIN, fill=PAPER, radius=0.22, stroke=2.5):
    return RoundedRectangle(
        width=w, height=h, corner_radius=radius,
        fill_color=fill, fill_opacity=1, stroke_color=color, stroke_width=stroke,
    ).move_to(at)


def table():
    return surface(13.0, 7.0, TABLE_RIM, fill=TABLE, radius=0.65, stroke=3)


def page(color=BLUE):
    return surface(11.55, 5.58, color, pt(0, 0.14), radius=0.32)


def label(text, at, size=34, color=INK, width=10.6):
    return fit_text(text, max_w=width, size=size, min_size=28, color=color).move_to(at)


def tab(text, at, color=BLUE, size=32):
    return boxed_label(text, color, size=size, pad=0.25, fill_opacity=0.18).move_to(at)


def schematic():
    return scope_tag(size=24, color=INK).shift(pt(-0.22, 0.28))


def turn(node, direction=UP):
    """Lift a new page or tab from its hinge without cross-fading its text."""
    return FadeIn(node, shift=direction * 0.28)


def person(at, height=1.38, clinician=False):
    head = Circle(radius=0.29, color=INK, stroke_width=3, fill_color=INK, fill_opacity=0.94)
    torso = surface(1.20, 0.65, INK, fill="#67768A", radius=0.30, stroke=3)
    head.move_to(pt(0, 0.38))
    torso.move_to(pt(0, -0.25))
    group = VGroup(torso, head)
    if clinician:
        badge = surface(0.24, 0.15, INK, pt(0.25, -0.25), fill=INK, radius=0.04, stroke=1)
        group.add(badge)
    return group.scale_to_fit_height(height).move_to(at)


def capsule(at=ORIGIN, width=1.60):
    shell = surface(1.6, 0.67, BLUE, fill="#284453", radius=0.33, stroke=4)
    seam = Line(DOWN * 0.31, UP * 0.31, color=BLUE, stroke_width=4)
    return VGroup(shell, seam).rotate(PI / 5).scale_to_fit_width(width).move_to(at)


def coil(at=ORIGIN, width=1.3):
    discs = VGroup(*[
        Circle(radius=0.33, color=BLUE, stroke_width=5, fill_color="#263F51", fill_opacity=1)
        .move_to(pt(x, 0)) for x in (-0.35, 0.35)
    ])
    handle = Line(pt(0, -0.04), pt(0, -0.67), color=BLUE, stroke_width=9)
    return VGroup(handle, discs).scale_to_fit_width(width).move_to(at)


def notebook(at=ORIGIN, width=1.4, opened=False):
    if opened:
        paper = surface(2.38, 1.44, TEAL, fill="#224244", radius=0.16, stroke=4)
        binding = Line(DOWN * 0.56, UP * 0.56, color=TEAL, stroke_width=3)
        lines = VGroup(*[
            Line(pt(x - 0.33, y), pt(x + 0.33, y), color=TEAL, stroke_width=3)
            for x in (-0.57, 0.57) for y in (-0.31, 0, 0.31)
        ])
        drawing = VGroup(paper, binding, lines)
    else:
        cover = surface(1.30, 1.50, TEAL, fill="#224244", radius=0.13, stroke=4)
        binding = Line(pt(-0.35, -0.58), pt(-0.35, 0.58), color=TEAL, stroke_width=3)
        lines = VGroup(*[
            Line(pt(-0.14, y), pt(0.40, y), color=TEAL, stroke_width=3) for y in (0.31, 0.12)
        ])
        drawing = VGroup(cover, binding, lines)
    return drawing.scale_to_fit_width(width).move_to(at)


def chairs():
    def seat():
        cushion = surface(0.78, 0.79, TEAL, fill="#284749", radius=0.22, stroke=4)
        back = Arc(radius=0.53, start_angle=0.47 * PI, angle=1.06 * PI, color=TEAL, stroke_width=7)
        return VGroup(cushion, back)

    left = seat().move_to(pt(-0.69, 0))
    right = seat().rotate(PI).move_to(pt(0.69, 0))
    return VGroup(left, right)


def head_profile(at, width=2.0):
    outline = VMobject(color=INK, stroke_width=4, fill_color="#293C50", fill_opacity=1)
    outline.set_points_as_corners([
        pt(-0.65, -0.80), pt(-0.65, -0.42), pt(-0.88, 0.00),
        pt(-0.85, 0.50), pt(-0.58, 0.84), pt(0.00, 0.96),
        pt(0.48, 0.77), pt(0.67, 0.46), pt(0.68, 0.19),
        pt(0.93, -0.06), pt(0.68, -0.17), pt(0.61, -0.52),
        pt(0.19, -0.56), pt(0.20, -0.80), pt(-0.65, -0.80),
    ])
    return outline.scale_to_fit_width(width).move_to(at)


def medical_card(at, face="tools"):
    card = surface(3.05, 2.12, BLUE, at, fill=SIGNAL_CARD if face == "head" else "#203646")
    if face == "head":
        art = head_profile(at, 1.62)
    elif face == "pill":
        art = capsule(at, 1.68)
    else:
        art = VGroup(capsule(width=1.03), coil(width=1.04)).arrange(RIGHT, buff=0.26).move_to(at)
    return VGroup(card, art)


def psych_card(at, opened=False):
    card = surface(3.05, 2.12, TEAL, at, fill=OPEN_NOTEBOOK if opened else "#203C43")
    art = notebook(at, 1.92, opened=True) if opened else chairs().move_to(at)
    return VGroup(card, art)


def head_signals(offset=ORIGIN):
    return VGroup(*[
        Dot(pt(2.76 + 0.10 * i, 0.34 - 0.10 * i) + offset, radius=0.055, color=BLUE)
        for i in range(3)
    ])


def evidence_folder(at, opened=False):
    backing = surface(2.65, 1.57, GOLD, at, fill="#423922", radius=0.18)
    index = surface(0.75, 0.20, GOLD, at + pt(-0.69, 0.84), fill="#776238", radius=0.07)
    if opened:
        sheets = VGroup(*[
            surface(1.78, 0.36, GOLD, at + pt(dx, y), fill="#665734", radius=0.08, stroke=1.6)
            for dx, y in ((-0.08, 0.42), (0.05, 0), (0.18, -0.42))
        ])
        return VGroup(backing, index, sheets)
    rule = Line(at + pt(-0.62, 0.11), at + pt(0.62, 0.11), color=GOLD, stroke_width=4)
    return VGroup(backing, index, rule)


def priorities(at, opened=False):
    if opened:
        card = boxed_label("My priorities", PURPLE, size=30, box=(2.73, 1.15),
                           fill_opacity=0.32).move_to(at)
        card.label.set_color(INK)
        return card
    return surface(2.44, 0.81, PURPLE, at, fill="#382D50")


def consultation():
    return person(pt(0, -2.28), 1.47), person(pt(0, 2.22), 1.34, clinician=True)


def three_inputs(first=False):
    return (
        evidence_folder(pt(-3.75, 0.38), opened=first),
        medical_card(pt(0, 0.38), "pill"),
        priorities(pt(3.75, 0.38), opened=True),
    )


def clinic_chair(reclined=True):
    if reclined:
        segments = [pt(-4.48, 0.98), pt(-2.87, 0.04), pt(-1.57, 0.04), pt(-0.57, -0.58)]
        head, shoulder, hip, knee, foot = (
            pt(-4.02, 1.20), pt(-3.55, 0.83), pt(-2.65, 0.37), pt(-1.56, 0.37), pt(-0.59, -0.23)
        )
    else:
        segments = [pt(-3.55, 1.33), pt(-3.13, -0.10), pt(-1.86, -0.10), pt(-1.55, -0.94)]
        head, shoulder, hip, knee, foot = (
            pt(-2.91, 1.47), pt(-2.82, 0.92), pt(-2.61, 0.21), pt(-1.67, 0.18), pt(-1.35, -0.67)
        )
    cushion = VMobject(color=BLUE, stroke_width=20).set_points_as_corners(segments)
    stem = Line(pt(-2.96, -1.14), pt(-2.96, -0.09), color=BLUE, stroke_width=9)
    base = Line(pt(-3.65, -1.15), pt(-2.18, -1.15), color=BLUE, stroke_width=9)
    body = VMobject(color=INK, stroke_width=12).set_points_as_corners([shoulder, hip, knee, foot])
    patient = VGroup(body, Dot(head, radius=0.30, color=INK))
    return VGroup(stem, base, cushion), patient


def route_map():
    """The question, hold and reveal share the same map and landmarks."""
    home_at, clinic_at = pt(-4.38, 0.68), pt(4.28, 0.68)
    home = VGroup(
        surface(0.94, 0.79, PURPLE, home_at, fill="#3B3150", radius=0.09),
        Polygon(home_at + pt(-0.66, 0.31), home_at + pt(0, 0.92), home_at + pt(0.66, 0.31),
                color=PURPLE, fill_color="#49395D", fill_opacity=1, stroke_width=3),
    )
    clinic = VGroup(
        surface(1.30, 1.26, BLUE, clinic_at + UP * 0.20, fill="#24404F"),
        coil(clinic_at + UP * 0.23, 0.84),
    )
    track = CubicBezier(pt(-3.54, 0.42), pt(-1.0, 2.34), pt(0.68, -0.92), pt(3.40, 0.43),
                        color=PURPLE, stroke_width=8)
    names = VGroup(label("Home", pt(-4.38, 1.98), color=PURPLE), label("Clinic", pt(4.28, 1.98), color=BLUE))
    return VGroup(page(PURPLE), track, home, clinic, names)


def access_question():
    question = question_card(QUESTION, y=-1.70, size=39, color=INK).shift(RIGHT * 0.5)
    backing = surface(9.36, 0.96, PURPLE, pt(0, -1.70), fill="#604B74")
    return VGroup(backing, question)


class S00Hook(SpokenScene):
    def construct(self):
        patient, _ = consultation()
        psych = psych_card(pt(-3.60, 0.47))
        bio = medical_card(pt(3.60, 0.47))
        folder = evidence_folder(pt(0, 1.73))
        self.add(table(), patient, folder, psych, bio, schematic())
        self.at("what makes one")
        question = label("?", pt(0, -0.62), 68)
        self.play(
            psych.animate.shift(pt(0.49, -0.28)),
            bio.animate.shift(pt(-0.49, -0.28)), GrowFromCenter(question), run_time=1.45,
        )
        self.at("psychological care uses")
        psych_name = label("Psychological care", pt(-3.37, 1.65), 31, TEAL)
        self.play(FadeOut(question), FadeIn(psych_name), run_time=0.40)
        self.at("conversation and practice")
        opened = psych_card(psych.get_center(), opened=True)
        self.play(Transform(psych, opened), run_time=1.65)
        self.at("biomedical care uses")
        bio_name = label("Biomedical care", pt(3.11, 1.65), 31, BLUE)
        self.play(FadeIn(bio_name), Indicate(bio[1][0], color=BLUE, scale_factor=1.17), run_time=1.0)
        self.at("brain stimulation to")
        self.play(Indicate(bio[1][1], color=BLUE, scale_factor=1.32), run_time=0.72)
        self.at("adjust signaling in")
        profile = head_profile(bio.get_center(), 1.65)
        self.play(ReplacementTransform(bio[1], profile),
                  bio[0].animate.set_fill(SIGNAL_CARD), run_time=0.60)
        signals = head_signals()
        self.play(FadeIn(signals), run_time=0.20)
        self.play(signals.animate.shift(pt(0.48, 0.12)), run_time=1.20)
        self.at("different trade offs")
        self.play(FadeIn(priorities(pt(0, -0.50), opened=True), shift=UP * 0.52), run_time=0.84)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Psychological and Biomedical Therapies"
    TITLE = "Biomedical Treatments and Choosing Care"

    def construct(self):
        patient, _ = consultation()
        folder = evidence_folder(pt(0, 1.73))
        psych = psych_card(pt(-3.11, 0.19), opened=True)
        bio = medical_card(pt(3.11, 0.19), "head")
        signals = head_signals(pt(0.48, 0.12))
        preference = priorities(pt(0, -0.50), opened=True)
        surrounding = VGroup(
            patient, folder, psych, signals, preference, schematic(),
            label("Psychological care", pt(-3.37, 1.65), 31, TEAL),
            label("Biomedical care", pt(3.11, 1.65), 31, BLUE),
        )
        self.add(table(), bio, surrounding)
        self.play(FadeOut(surrounding), run_time=0.27)
        self.play(Transform(bio, medical_card(pt(0, -1.52), "pill")), run_time=0.48)
        title = T(self.TITLE, size=46, font=TITLE_FONT).move_to(pt(0, 1.13))
        fit(title, max_w=11.65)
        lesson = T(self.LESSON, size=27, color=INK).move_to(pt(0, 2.16))
        self.play(FadeIn(lesson), FadeIn(title, shift=UP * 0.17), run_time=0.39)
        self.wait(0.86)


class S02Antidepressants(SpokenScene):
    def construct(self):
        cover = medical_card(pt(0, -1.52), "pill")
        self.add(table(), cover)
        self.at("serotonin is a")
        panel = page()
        upper_cell = surface(8.72, 0.69, BLUE, pt(0, 1.30), fill="#28506A", radius=0.24)
        lower_cell = surface(8.72, 0.68, BLUE, pt(0, -1.12), fill="#28506A", radius=0.24)
        notch = VMobject(color=BLUE, stroke_width=8).set_points_as_corners([
            pt(1.67, -0.73), pt(1.67, -0.36), pt(1.76, -0.22),
            pt(2.24, -0.22), pt(2.33, -0.36), pt(2.33, -0.73),
        ])
        dot = Dot(pt(-2.72, 0.89), radius=0.135, color=BLUE)
        self.play(ReplacementTransform(cover[0], panel), FadeOut(cover[1]), run_time=0.62)
        self.play(FadeIn(VGroup(upper_cell, lower_cell, notch)), FadeIn(dot), FadeIn(schematic()), run_time=0.48)
        serotonin = label("Serotonin", pt(-3.22, 2.10), color=BLUE)
        self.play(FadeIn(serotonin), dot.animate.move_to(pt(-1.30, 0.22)), run_time=1.70)
        self.at("proteins called transporters")
        transporter = label("Transporter", pt(2.00, -1.99), color=BLUE)
        uptake = CubicBezier(dot.get_center(), pt(-0.12, 0.62), pt(2.12, 0.40), pt(2.00, -0.53))
        self.play(FadeIn(transporter), MoveAlongPath(dot, uptake), run_time=2.65)
        self.play(FadeOut(dot, shift=DOWN * 0.45), FadeOut(serotonin), run_time=0.50)

        self.at("selective serotonin reuptake", lead=0.65)
        medicine = tab("Serotonin reuptake inhibitors", pt(0, 2.24))
        self.play(turn(medicine, DOWN), run_time=0.68)
        self.at("block those transporters")
        stopper = surface(0.85, 0.20, BLUE, pt(2.0, 0.33), fill=BLUE, radius=0.08)
        self.play(FadeIn(stopper), run_time=0.26)
        self.at("right away")
        bypass = Dot(pt(0.11, 0.58), radius=0.135, color=BLUE)
        blocking = tab("Transporter blocking", pt(-2.77, -2.01))
        self.play(stopper.animate.move_to(pt(2, -0.12)), FadeIn(bypass), run_time=0.55)
        self.play(MoveAlongPath(bypass, CubicBezier(
            bypass.get_center(), pt(0.92, 0.12), pt(2.41, 0.58), pt(3.80, 0.30)
        )), turn(blocking), run_time=0.96)

        self.at("fuller relief commonly", lead=0.58)
        self.play(FadeOut(VGroup(blocking, transporter, notch, upper_cell, lower_cell, bypass, stopper)), run_time=0.28)
        relief = label("Fuller relief commonly\ntakes weeks", pt(0, 0.42), 48)
        day_one, weeks_later = pt(-2.8, -1.08), pt(2.8, -1.08)
        rail = Line(day_one, weeks_later, color=BLUE, stroke_width=3)
        ticks = VGroup(*[
            Line(rail.point_from_proportion(i / 8) + DOWN * 0.10,
                 rail.point_from_proportion(i / 8) + UP * 0.10, color=BLUE, stroke_width=3)
            for i in range(9)
        ])
        time_strip = VGroup(
            rail, ticks, label("Day 1", day_one + DOWN * 0.55, 30),
            label("Weeks later", weeks_later + DOWN * 0.55, 30),
        )
        elapsed = Dot(day_one, radius=0.13, color=INK)
        self.play(turn(relief), FadeIn(time_strip), FadeIn(elapsed), run_time=0.55)
        self.at("takes weeks", lead=0.04)
        self.play(elapsed.animate.move_to(weeks_later), run_time=0.79, rate_func=linear)
        self.at("later changes in")
        self.play(FadeOut(VGroup(medicine, time_strip, elapsed)), run_time=0.38)
        self.at("may help explain")
        later = tab("Later signaling changes?", pt(0, -1.62))
        self.play(turn(later), run_time=1.05)
        self.at("suicidal thoughts or")
        concern = label("Suicidal thoughts or behavior\nmay rise early", pt(1.02, 0.82), 40)
        clinician = person(pt(-4.12, -0.45), height=1.82, clinician=True)
        self.play(FadeOut(VGroup(relief, later)), FadeIn(clinician, shift=RIGHT * 0.35), run_time=0.62)
        self.play(turn(concern), run_time=0.9)
        self.at("clinicians watch closely")
        self.play(turn(tab("Early monitoring", pt(0.92, -1.43), GOLD)), run_time=0.64)
        self.finish()


class S03Benzodiazepines(SpokenScene):
    def construct(self):
        cover = medical_card(pt(0, -1.52), "pill")
        self.add(table(), cover)
        self.at("for acute anxiety")
        panel = page()
        self.play(ReplacementTransform(cover[0], panel), FadeOut(cover[1]), run_time=0.55)
        title = label("Benzodiazepines", pt(0, 2.22), 43, BLUE)
        origin = pt(2, -0.44)
        pivot = Dot(origin, radius=0.15, color=INK)
        flap = Line(origin, origin + pt(2.10, 1.30), color=BLUE, stroke_width=18)
        edges = VGroup(*[
            surface(0.43, 2.02, BLUE, pt(x, 0.41), fill="#2C556B", radius=0.16)
            for x in (-4.15, 0.68)
        ])
        activity = label("Neural activity", pt(3.02, -1.36), 31)
        self.play(FadeIn(VGroup(edges, pivot, flap, activity)), FadeIn(title), FadeIn(schematic()), run_time=0.82)
        self.at("relief within hours")
        result = tab("Can help within hours", pt(-2.75, -1.53))
        self.play(turn(result), run_time=0.69)
        self.at("boosting signals that")
        signal = Dot(pt(-3.67, 0.53), radius=0.19, color=BLUE)
        self.play(GrowFromCenter(signal), run_time=0.26)
        self.play(signal.animate.move_to(pt(1.72, -0.14)), run_time=1.10)
        self.at("dampen brain activity")
        self.play(Rotate(flap, angle=-0.42, about_point=origin), FadeOut(signal), run_time=0.92)
        self.play(Rotate(flap, angle=0.15, about_point=origin), rate_func=there_and_back, run_time=0.80)

        self.at("they can cause")
        sedation = tab("Sedation", pt(-2.75, -1.53))
        self.play(swap(result, sedation, 0.62))
        self.at("with repeated daily use")
        self.play(FadeOut(VGroup(sedation, activity, edges, pivot, flap)), run_time=0.34)
        days = VGroup(*[
            surface(2.52, 2.17, BLUE, pt(x, y), fill=fill, radius=0.15)
            for x, y, fill in [(0.34, -0.38, "#213749"), (0.17, -0.17, "#254258"), (0, 0.04, "#2F566D")]
        ])
        self.play(FadeIn(days), run_time=0.34)
        for leaf in [days[2], days[1]]:
            self.play(FadeOut(leaf, shift=UP * 0.9 + LEFT * 1.2), run_time=0.52)
        self.at("tolerance and dependence")
        outcome = label("Tolerance and dependence", pt(0, 0.28), 44)
        self.play(FadeOut(days[0]), run_time=0.32)
        self.play(turn(outcome), run_time=0.56)
        self.at("can develop", lead=0)
        self.play(turn(tab("Can develop", pt(0, -1.20))), run_time=0.53)
        self.finish()


def monitoring_list(names):
    rows = [(name, "✓", GOLD) for name in names]
    return Ledger(rows, top_left=(0.24, 0.42), row_h=0.77, key_w=3.24, width=4.3, size=32)


class S04MedicationMonitoring(SpokenScene):
    def construct(self):
        panel = page()
        med = medical_card(pt(-3.16, -0.25), "pill")
        clipboard = surface(4.80, 3.63, GOLD, pt(2.38, -0.15), fill="#302B20")
        check_title = label("Monitoring", pt(2.38, 1.09), 34, GOLD)
        self.add(table(), panel, med)
        self.at("what clinicians monitor")
        self.play(turn(clipboard), run_time=1.05)
        self.play(FadeIn(check_title), run_time=0.48)
        self.at("lithium treats bipolar")
        lithium = label("Lithium", pt(-3.16, 1.64), 39, BLUE)
        self.play(turn(lithium), run_time=0.63)
        self.at("narrow safety margin")
        self.play(FadeOut(VGroup(clipboard, check_title)), run_time=0.34)
        margin_page = surface(6.44, 3.25, BLUE, pt(1.76, -0.11), fill="#223449")
        margin_title = label("Narrow safety margin", pt(1.76, 0.91), 35)
        margin_scope = schematic()
        self.play(turn(margin_page), FadeIn(margin_scope), run_time=0.53)
        self.play(FadeIn(margin_title), run_time=0.36)
        self.at("helpful blood levels")
        helpful = tab("Helpful level", pt(0.13, -0.59), size=28)
        harmful = tab("Harmful level", pt(3.40, -0.59), size=28)
        self.play(turn(helpful), turn(harmful), run_time=0.69)
        self.at("can be close")
        self.play(helpful.animate.shift(RIGHT * 0.20), harmful.animate.shift(LEFT * 0.20), run_time=1.34)
        self.at("clinicians check blood levels")
        self.play(FadeOut(VGroup(margin_page, margin_title, helpful, harmful, margin_scope)), run_time=0.36)
        lithium_checks = monitoring_list(["Blood levels", "Kidneys", "Thyroid"])
        self.play(turn(clipboard), FadeIn(check_title), run_time=0.43)
        self.play(lithium_checks.reveal(0), run_time=0.40)
        self.at("kidneys and thyroid", lead=0.08)
        self.play(lithium_checks.reveal(1), run_time=0.46)
        self.at("thyroid function")
        self.play(lithium_checks.reveal(2), run_time=0.55)

        self.at("for antipsychotics used")
        self.play(FadeOut(VGroup(lithium, med, clipboard, check_title, *lithium_checks.rows)), run_time=0.47)
        antipsychotics = label("Antipsychotics", pt(-3.16, 1.64), 37, BLUE)
        self.play(FadeIn(med, shift=LEFT * 0.55), turn(antipsychotics), run_time=0.68)
        self.at("in schizophrenia")
        self.play(turn(clipboard), FadeIn(check_title), run_time=0.73)
        checks = monitoring_list(["Movement", "Weight", "Blood sugar"])
        self.at("monitoring includes movement", lead=0)
        self.play(checks.reveal(0), run_time=0.70)
        self.at("weight and blood", lead=0)
        self.play(checks.reveal(1), run_time=0.39)
        self.at("blood sugar", lead=0)
        self.play(checks.reveal(2), run_time=0.50)
        self.finish()


def monitor():
    housing = surface(4.78, 2.00, GOLD, pt(2.62, 0.55), fill="#2D2A23")
    screen = surface(4.21, 1.29, GOLD, pt(2.62, 0.54), fill="#191A20", stroke=2)
    stem = Line(pt(2.62, -0.45), pt(2.62, -0.77), color=GOLD, stroke_width=7)
    base = Line(pt(2.11, -0.77), pt(3.13, -0.77), color=GOLD, stroke_width=7)
    return VGroup(stem, base, housing, screen)


def monitor_trace(seizure=False):
    """An unscaled visual symbol for monitoring, using a damped sine wave."""
    trace = VMobject(color=GOLD, stroke_width=4)
    x = np.linspace(0, 1, 121)
    envelope = 0.42 * np.exp(-11 * (x - 0.56) ** 2) if seizure else 0.04
    y = envelope * np.sin(16 * PI * x)
    return trace.set_points_as_corners([pt(0.75 + t * 3.72, 0.55 + a) for t, a in zip(x, y)])


class S05ElectricalStimulation(SpokenScene):
    def construct(self):
        panel = page()
        card = medical_card(pt(0, 0.10))
        self.add(table(), panel, card)
        self.at("severe depression persists")
        depression = label("Severe depression persists", pt(0, 2.20), 38)
        self.play(turn(depression), run_time=0.68)
        self.at("after therapy and medication")
        self.play(Indicate(card[1][0], scale_factor=1.20, color=BLUE), run_time=0.90)
        self.at("consider brain stimulation")
        chair, patient = clinic_chair()
        display = monitor()
        base_trace = monitor_trace()
        self.play(FadeOut(depression), FadeOut(card[0]), Transform(card[1], chair), run_time=0.85)
        self.remove(card)
        self.add(chair)
        self.play(FadeIn(patient), turn(display, RIGHT), Create(base_trace), FadeIn(schematic()), run_time=1.2)
        self.at("in electroconvulsive therapy")
        heading = label("Electroconvulsive therapy", pt(0, 2.27), 43, BLUE)
        self.play(turn(heading), run_time=0.67)
        self.at("general anesthesia")
        anesthetic = tab("General anesthesia", pt(-3.01, -1.96), size=29)
        self.play(turn(anesthetic), run_time=0.50)
        self.at("muscle relaxant")
        relaxant = tab("Muscle relaxant", pt(2.23, -1.96), size=29)
        self.play(turn(relaxant), run_time=0.50)
        self.at("a brief electrical current")
        pulse_shape = VMobject(color=BLUE, stroke_width=9).set_points_as_corners([
            pt(-4.95, 1.70), pt(-4.56, 1.49), pt(-4.75, 1.29), pt(-4.30, 1.15),
        ])
        self.play(Create(pulse_shape), run_time=0.48)
        self.play(FadeOut(pulse_shape), run_time=0.40)
        self.at("induces a monitored seizure")
        event = monitor_trace(seizure=True)
        monitored = label("Monitored seizure", pt(2.60, -1.17), 29, GOLD)
        self.play(ReplacementTransform(base_trace, event), FadeIn(monitored), run_time=1.08)
        self.at("memory trouble sometimes")
        self.play(FadeOut(VGroup(anesthetic, relaxant, display, event, monitored)), run_time=0.45)
        memory = tab("Memory trouble", pt(2.60, 0.52), size=38)
        self.play(turn(memory), run_time=0.73)
        self.at("sometimes lasting")
        self.play(FadeIn(label("Sometimes lasting", pt(2.60, -0.53), 31)), run_time=0.62)
        self.finish()


class S06MagneticStimulation(SpokenScene):
    def construct(self):
        panel = page()
        reclined_chair, reclined_patient = clinic_chair()
        chair, seated_patient = clinic_chair(reclined=False)
        applicator = coil(pt(-2.91, 2.15), 1.03).rotate(PI)
        self.add(table(), panel, reclined_chair, reclined_patient, schematic())
        self.at("a scalp coil")
        self.play(Transform(reclined_chair, chair), Transform(reclined_patient, seated_patient), run_time=0.60)
        self.play(turn(applicator), run_time=0.39)
        self.at("delivers magnetic pulses")
        rings = VGroup(*[
            Arc(radius=r, start_angle=PI + 0.30, angle=PI - 0.60, color=BLUE, stroke_width=4)
            .move_arc_center_to(pt(-2.88, 1.74)) for r in (0.38, 0.55, 0.71)
        ])
        self.play(LaggedStart(*[Create(ring) for ring in rings], lag_ratio=0.36), run_time=1.06)
        awake = tab("Awake", pt(2.42, 0.34), size=36)
        self.at("an awake patient")
        self.play(FadeOut(rings), turn(awake), run_time=0.69)
        self.at("repetitive transcranial magnetic")
        heading = label("Repetitive transcranial\nmagnetic stimulation", pt(2.29, 1.76), 35, BLUE, width=5.7)
        self.play(turn(heading), run_time=1.03)
        self.at("without anesthesia", lead=0.40)
        no_anesthesia = label("No anesthesia", pt(2.37, -0.67), 35)
        self.play(FadeOut(awake), turn(no_anesthesia), run_time=0.63)
        self.at("resume normal activities")
        resumes = label("Most resume normal activities", pt(1.29, -1.56), 31)
        self.play(turn(resumes), run_time=1.05)
        self.at("seizures are a rare risk")
        self.play(FadeOut(VGroup(no_anesthesia, resumes)), run_time=0.34)
        risk = tab("Rare seizure risk", pt(3.03, 0.31), size=35)
        self.play(turn(risk), run_time=0.60)

        self.at("for severe depression")
        self.play(FadeOut(VGroup(risk, heading)), run_time=0.52)
        self.at("average effect is")
        comparison = label("Usually smaller\naverage effect", pt(2.25, 1.81), 37, GOLD)
        bars = VGroup()
        names = VGroup()
        for name, x, height in (("rTMS", 0.84, 0.86), ("ECT", 3.66, 1.63)):
            bars.add(surface(1.84, height, GOLD, pt(x, -1.04 + height / 2),
                             fill="#665734", radius=0.12))
            names.add(label(name, pt(x, -1.55), 32))
        self.play(*[GrowFromEdge(bar, DOWN) for bar in bars], turn(comparison), run_time=0.88)
        self.play(FadeIn(names), run_time=0.40)
        self.finish()


class S07PredictAccess(SpokenScene):
    def construct(self):
        patient, clinician = consultation()
        folder, _, preference = three_inputs()
        self.add(table(), patient)
        self.at("weighing the research")
        research = label("Research", pt(-3.75, -0.86), 33, GOLD)
        self.play(FadeIn(folder, shift=LEFT * 0.64), run_time=0.70)
        self.play(FadeIn(research), run_time=0.35)
        self.at("clinical expertise")
        expertise = label("Clinical expertise", pt(0, -0.86), 33)
        self.play(FadeIn(clinician, shift=UP * 0.46), run_time=0.44)
        self.play(clinician.animate.move_to(pt(0, 0.38)), FadeIn(expertise), run_time=0.70)
        self.at("patient's circumstances and")
        circumstances = label("Circumstances", pt(3.75, -0.86), 33, PURPLE)
        self.play(turn(preference, RIGHT), run_time=0.58)
        self.play(FadeIn(circumstances), run_time=0.40)

        self.at("imagine a patient")
        route = route_map()
        route_scope = schematic()
        self.play(FadeOut(VGroup(research, expertise, circumstances, patient, clinician, folder, preference.label)),
                  run_time=0.53)
        self.play(ReplacementTransform(preference.box, route[0]), run_time=0.76)
        self.at("magnetic stimulation")
        self.play(turn(route[3], LEFT), FadeIn(route[4][1]), FadeIn(route_scope), run_time=0.74)
        self.at("the clinic is far")
        self.play(FadeIn(route[2]), FadeIn(route[4][0]), run_time=0.47)
        self.play(Create(route[1]), run_time=1.30)
        self.at("what could complicate care")
        self.play(FadeIn(access_question(), shift=pt(0.90, 0.37)), run_time=2.30, rate_func=linear)
        self.finish()


class S08PredictPause(NarratedScene):
    def construct(self):
        self.add(table(), route_map(), schematic(), access_question())
        self.wait(self.narration_s)


def calendar():
    leaves = VGroup(*[
        surface(2.05, 1.00, PURPLE, pt(x, y), fill=fill, radius=0.14)
        for x, y, fill in ((0.20, -1.03, "#392E50"), (0.08, -0.92, "#514169"), (-0.04, -0.81, "#6D5785"))
    ])
    binding = Line(pt(-0.84, -0.54), pt(0.76, -0.54), color=PURPLE, stroke_width=4)
    return VGroup(*leaves, binding)


class S09RevealAccess(SpokenScene):
    def construct(self):
        route = route_map()
        question = access_question()
        route_scope = schematic()
        self.add(table(), route, route_scope, question)
        self.at("magnetic stimulation usually")
        self.play(FadeOut(question), Indicate(route[3][1], scale_factor=1.20, color=BLUE), run_time=0.92)
        self.at("daily clinic visits")
        schedule = tab("Daily visits for weeks", pt(0, -2.05), PURPLE, 36)
        leaves = calendar()
        self.play(FadeIn(schedule), FadeIn(VGroup(leaves[0], leaves[1])), run_time=0.72)
        self.at("for weeks")
        self.play(FadeIn(VGroup(leaves[2], leaves[3]), shift=RIGHT * 0.64), run_time=0.83)

        self.at("a manageable trip")
        path = route[1].copy().shift(UP * 0.72)
        traveler = person(path.get_start(), 1.02)
        self.play(FadeIn(traveler), run_time=0.28)
        self.play(MoveAlongPath(traveler, path), FadeOut(VGroup(leaves[2], leaves[3]), shift=UP * 0.62),
                  run_time=1.78)
        self.at("when it repeats every day")
        back = path.copy().reverse_direction()
        self.play(MoveAlongPath(traveler, back), FadeOut(leaves[1], shift=UP * 0.33), run_time=1.65)
        self.play(FadeOut(VGroup(*leaves, schedule)), run_time=0.39)
        self.at("cost", lead=0.03)
        cost = tab("Cost", pt(0, -2.05), PURPLE, 38)
        self.play(turn(cost), run_time=0.49)
        self.at("stigma and a", lead=0.04)
        stigma = tab("Stigma", pt(0, -2.05), PURPLE, 38)
        self.play(swap(cost, stigma, 0.45))
        self.at("shortage of providers", lead=0)
        providers = tab("Provider shortages", pt(0, -2.05), PURPLE, 38)
        self.play(swap(stigma, providers, 0.74))
        self.finish()


class S10WhoProvidesCare(SpokenScene):
    def construct(self):
        route = route_map()
        patient, clinician = consultation()
        folder = evidence_folder(pt(-4.42, 2.06))
        self.add(table(), route, patient)
        self.at("different clinicians can")
        self.play(FadeOut(VGroup(*route[1:])), run_time=0.34)
        self.play(Transform(route[0], priorities(pt(-4.42, 1.81))), run_time=0.62)
        self.play(FadeIn(folder), FadeIn(clinician, shift=UP * 0.40), run_time=1.16)
        self.at("psychiatrists are physicians")
        psychiatrist = label("Psychiatrist", pt(0, 1.14), 39)
        self.play(turn(psychiatrist), run_time=0.63)
        self.at("can prescribe medication")
        drug = medical_card(pt(-3.20, -0.21), "pill")
        self.play(FadeIn(drug, shift=UP * 0.56), run_time=0.86)
        self.at("may provide psychotherapy")
        book = notebook(pt(3.20, -0.21), 1.65)
        self.play(FadeIn(book, shift=UP * 0.65), run_time=0.94)

        self.at("clinical and counseling")
        self.play(FadeOut(VGroup(psychiatrist, clinician, drug)), run_time=0.43)
        _, psychologist_marker = consultation()
        psychologist = label("Psychologist", pt(0, 1.14), 39)
        self.play(FadeIn(psychologist_marker, shift=UP * 0.38), turn(psychologist), run_time=0.89)
        self.at("focus on assessment")
        read_book = notebook(pt(1.14, -0.43), 2.42, opened=True)
        assessment = tab("Assessment", pt(4.02, -0.96), TEAL)
        self.play(ReplacementTransform(book, read_book), run_time=0.72)
        self.play(turn(assessment), run_time=0.53)

        self.at("clinical social workers")
        self.play(FadeOut(VGroup(psychologist_marker, psychologist, assessment)), run_time=0.48)
        _, coordinator = consultation()
        counselor = label("Social worker or counselor", pt(0.26, 0.98), 37)
        self.play(FadeIn(coordinator, shift=UP * 0.38), turn(counselor), run_time=0.94)
        self.at("provide therapy and")
        self.play(read_book.animate.move_to(pt(-1.86, -0.30)), run_time=0.82)
        self.at("help coordinate care")
        self.play(read_book.animate.move_to(pt(0, -0.30)), run_time=0.85)
        self.finish()


def envelope(at):
    packet = surface(3.83, 1.06, PURPLE, at, fill="#372B49", radius=0.12)
    folds = VMobject(color=PURPLE, stroke_width=2.5).set_points_as_corners([
        at + pt(-1.83, 0.43), at + pt(-1.40, 0.25),
        at + pt(1.40, 0.25), at + pt(1.83, 0.43),
    ])
    name = label("Private records", at + DOWN * 0.14, 30)
    return VGroup(packet, folds, name)


class S11ConsentAndPrivacy(SpokenScene):
    def construct(self):
        patient, clinician = consultation()
        self.add(table(), patient, clinician)
        self.at("planning also takes")
        foldout = surface(9.81, 2.70, PURPLE, pt(0, -0.11), fill="#292337", radius=0.24)
        self.play(Rotate(clinician, angle=-0.15), turn(foldout), run_time=0.82)
        self.at("informed consent an")
        consent = label("Informed consent", pt(0, 0.68), 41, PURPLE)
        self.play(FadeIn(consent), run_time=0.54)

        self.at("discussion of options")
        options = tab("Options", pt(0, -0.54), PURPLE)
        self.play(turn(options), run_time=0.55)
        self.at("benefits risks fees", lead=0.28)
        benefits = tab("Benefits and risks", pt(0, -0.54), PURPLE)
        self.play(swap(options, benefits, 0.52))
        self.at("fees and care rules", lead=0)
        rules = tab("Fees and care rules", pt(0, -0.54), PURPLE)
        self.play(swap(benefits, rules, 0.56))

        self.at("confidentiality means protecting")
        self.play(FadeOut(rules), run_time=0.30)
        records = envelope(pt(-1.47, -0.61))
        self.play(FadeIn(records), run_time=0.62)
        self.at("what the patient shares")
        confidentiality = label("Confidentiality", pt(2.37, -0.55), 33)
        self.play(records.animate.shift(LEFT * 1.0), FadeIn(confidentiality), run_time=1.43)
        self.at("clinicians explain privacy")
        self.play(FadeOut(confidentiality), run_time=0.34)
        self.at("privacy limits early")
        privacy = tab("Privacy limits", pt(2.51, -0.55), PURPLE, 34)
        self.play(turn(privacy), run_time=0.67)
        self.at("during informed consent")
        self.play(Indicate(consent, color=PURPLE, scale_factor=1.08), run_time=0.77)
        self.finish()


class S12Return(SpokenScene):
    def construct(self):
        patient, clinician = consultation()
        folder, treatment, preference = three_inputs(first=True)
        closed_folder = evidence_folder(folder.get_center() + pt(0, -0.06))
        self.add(table(), patient, clinician, closed_folder)
        self.at("trial averages show")
        self.play(ReplacementTransform(closed_folder, folder), run_time=1.18)
        self.at("across groups")
        trial = label("Trial averages", pt(-3.75, -0.92), 32, GOLD)
        self.play(FadeIn(trial), Indicate(folder[2], color=GOLD, scale_factor=1.08), run_time=1.1)
        self.at("weigh benefits and risks")
        judgment = label("Clinical judgment", pt(0, -1.03), 32)
        self.play(FadeIn(treatment, shift=UP * 0.64), run_time=1.0)
        self.play(FadeIn(judgment), run_time=0.42)
        self.at("goals values and")
        self.play(FadeIn(preference, shift=DOWN * 1.02 + RIGHT * 0.60), run_time=1.38)
        self.at("together they choose")
        self.play(FadeOut(trial), FadeOut(judgment), run_time=0.35)
        self.at("the tested options")
        self.play(
            folder.animate.shift(pt(0.60, -0.45)),
            treatment.animate.shift(pt(0, -0.45)),
            preference.animate.shift(pt(-0.60, -0.45)), run_time=0.98,
        )
        self.finish()


class S13End(EndCard):
    LINE = "Weigh treatment evidence, clinical judgment, and what the patient values."
