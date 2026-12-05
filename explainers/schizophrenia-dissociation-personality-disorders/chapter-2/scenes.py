"""Dissociation and Personality Disorders, drawn on one dark folio.

Cyan (#58C4DD) is reality testing, amber (#D4A843) is integration,
violet (#A888E0) is personality patterns, and white is neutral evidence.
Green is reserved for the dopamine pathway elsewhere in the lesson.
"""

from bp_parts import *
from bp_style import EndCard

CYAN, AMBER, VIOLET, INK = BLUE, GOLD, "#A888E0", TEXT
MAT, PAPER, WHITE_PAPER = "#202833", "#303944", "#424E5B"
AMBER_PAPER, VIOLET_PAPER, CYAN_PAPER = "#4D4536", "#453950", "#224B5A"
CENTER = 0.45


def p(x, y):
    return np.array([x, y, 0.0])


def rect(x, y, width, height, color=INK, fill=PAPER, stroke=2.4, radius=0.17):
    return RoundedRectangle(
        width=width, height=height, corner_radius=min(radius, height / 2, width / 2),
        stroke_color=color, stroke_width=stroke, fill_color=fill, fill_opacity=1,
    ).move_to(p(x, y))


def trace(points, color=INK, width=3):
    return VMobject(stroke_color=color, stroke_width=width).set_points_as_corners(
        [p(x, y) for x, y in points]
    ).set_cap_style(CapStyleType.ROUND)


def eye(x, y, width, color=CYAN):
    lid = VMobject(stroke_color=color, stroke_width=3.5, fill_color=MAT, fill_opacity=1)
    lid.start_new_path(p(-0.84, 0))
    lid.add_cubic_bezier_curve_to(p(-0.45, 0.59), p(0.45, 0.59), p(0.84, 0))
    lid.add_cubic_bezier_curve_to(p(0.45, -0.59), p(-0.45, -0.59), p(-0.84, 0))
    lid.close_path()
    iris = Circle(radius=0.22, color=color, fill_color=color, fill_opacity=1)
    return VGroup(lid, iris, Dot(radius=0.077, color=MAT)).set_width(width).move_to(p(x, y))


def tile(x, y, size=0.8):
    shell = rect(0, 0, 1.52, 1.55, VIOLET, VIOLET_PAPER, stroke=3.5, radius=0.20)
    rungs = VGroup(*[
        Line(p(-0.39, level), p(0.39, level), color=VIOLET, stroke_width=6)
        for level in (0.29, 0, -0.29)
    ])
    return VGroup(shell, rungs).set_width(size).move_to(p(x, y))


def folio():
    """The companion film's light table, paper and three indexed tabs."""
    edge = rect(-0.02, -0.02, 12.73, 6.72, "#BFC8D3", MAT, stroke=2, radius=0.20)
    sheet = rect(CENTER, -0.02, 11.47, 6.34, "#8392A1", PAPER, stroke=2, radius=0.11)
    tabs = VGroup(*[
        rect(-5.91, y, 0.91, 1.29, color, MAT, stroke=2.6, radius=0.15)
        for y, color in ((1.82, CYAN), (0, AMBER), (-1.82, VIOLET))
    ])
    links = VGroup(*[
        VGroup(
            rect(x, 0, 1.70, 1.60, AMBER, AMBER_PAPER, stroke=4, radius=0.27),
            Circle(radius=0.25, fill_color=AMBER, fill_opacity=1, stroke_width=0).move_to(p(x, 0)),
        ) for x in (-0.55, 0.55)
    ]).set_width(0.64).move_to(p(-5.91, 0))
    emblems = VGroup(eye(-5.91, 1.82, 0.65), links, tile(-5.91, -1.82, 0.58))
    return VGroup(edge, sheet, tabs, emblems)


def label(text, y, x=CENTER, color=INK, size=32, width=10.5):
    return fit_text(text, max_w=width, size=size, min_size=28,
                    color=color, max_lines=2, weight=SEMIBOLD).move_to(p(x, y))


def schematic():
    return scope_tag("Schematic", size=28, color=INK).move_to(p(4.90, -2.65))


def person(x, y, height=2.8, color=INK, fill=WHITE_PAPER):
    head = Circle(radius=height * 0.15, color=color, stroke_width=3,
                  fill_color=fill, fill_opacity=1).move_to(p(x, y + height * 0.31))
    trunk = rect(x, y - height * 0.18, height * 0.49, height * 0.57,
                 color, fill, stroke=3, radius=height * 0.20)
    return VGroup(trunk, head)


def memory_piece(x, y, width=2.7, height=1.28, glyph="lines"):
    stock = rect(x, y, width, height, AMBER, AMBER_PAPER)
    if glyph == "dot":
        mark = Circle(radius=0.23, color=AMBER, stroke_width=3, fill_opacity=0.46).move_to(p(x, y))
    elif glyph == "diamond":
        mark = Square(side_length=0.37, color=AMBER, stroke_width=3,
                      fill_opacity=0.46).rotate(PI / 4).move_to(p(x, y))
    else:
        mark = VGroup(*[
            Line(p(x - width * 0.27, y + dy), p(x + width * reach, y + dy),
                 color=AMBER, stroke_width=3)
            for dy, reach in [(0.22, 0.27), (0, 0.18), (-0.22, 0.23)]
        ])
    return VGroup(stock, mark)


def split_strip(y=0.10, joined=False):
    a = memory_piece(-3.10, y, 2.4, 1.40)
    b = memory_piece(-0.40, y, 2.35, 1.40, "dot")
    c = memory_piece(3.47, y, 3.02, 1.40, "diamond")
    c[0].set_fill("#876536")
    if joined:
        c.next_to(b, RIGHT, buff=0.02)
    joint = Line(a.get_right(), b.get_left(), color=AMBER, stroke_width=6)
    return VGroup(VGroup(joint, a, b), c)


def proposal_path(start, end, dashed=True):
    path = (DashedLine(start, end, dash_length=0.17, dashed_ratio=0.58,
                       color=INK, stroke_width=3.6) if dashed else
            Line(start, end, color=INK, stroke_width=7.6))
    tip = ArrowTriangleFilledTip(length=0.23, width=0.24, color=INK)
    tip.rotate(path.get_angle()).shift(end - tip.tip_point)
    return VGroup(path, tip)


def reality_check(aligned=False):
    pane = rect(CENTER, 0.10, 10.1, 4.43, CYAN, CYAN_PAPER, stroke=2.8)
    icon = eye(CENTER, 1.53, 1.45)
    perception = VGroup(
        Circle(radius=0.32, color=CYAN, stroke_width=4),
        Dot(radius=0.11, color=CYAN),
    ).move_to(p(-0.45, -0.20 if aligned else 0.43))
    evidence = VGroup(
        Circle(radius=0.32, color=INK, stroke_width=4),
        Dot(radius=0.11, color=INK),
    ).move_to(p(1.25, -0.20 if aligned else -0.61))
    return pane, icon, perception, evidence


class S00Hook(SpokenScene):
    def construct(self):
        strip = split_strip(0.45)
        self.add(folio(), strip)
        left = proposal_path(p(-3.2, -1.85), p(1.05, -0.52), dashed=False)
        right = proposal_path(p(4.0, -1.85), p(1.71, -0.52), dashed=False)
        self.at("symptoms show")
        self.play(strip[1].animate.shift(RIGHT * 0.82 + DOWN * 0.31), run_time=2.30)
        self.at("can one pattern")
        self.play(LaggedStart(Create(left), Create(right), lag_ratio=0.30), run_time=2.50)

        pane, icon, perception, evidence = reality_check()
        self.at("in psychosis")
        self.play(FadeOut(VGroup(left, right, strip)), run_time=0.36)
        self.play(GrowFromPoint(pane, p(-5.48, 1.82)), FadeIn(icon), run_time=0.75)
        self.at("reality testing breaks")
        self.play(FadeIn(VGroup(perception, evidence)), run_time=0.52)
        self.play(perception.animate.shift(UP * 0.32), evidence.animate.shift(DOWN * 0.12), run_time=1.48)
        self.at("checking perceptions")
        reality = label("Reality testing", 2.72, color=CYAN, size=36)
        seen = label("Perception", -1.46, x=-2.52, color=CYAN)
        checked = label("External evidence", -1.46, x=3.27)
        self.play(FadeIn(reality), run_time=0.33)
        self.play(FadeIn(seen), perception.animate.shift(LEFT * 2.07), run_time=0.75)
        self.at("against shared reality")
        self.play(FadeIn(checked), evidence.animate.shift(RIGHT * 2.02), run_time=0.88)
        self.at("dissociation can disrupt")
        self.play(FadeOut(seen), FadeOut(checked), FadeOut(reality), run_time=0.24)
        self.play(FadeOut(VGroup(pane, icon, perception, evidence),
                          target_position=p(-5.48, 1.82)), run_time=0.42)
        strip = split_strip()
        self.play(GrowFromPoint(strip, p(-5.48, 0)), run_time=0.83)
        self.at("awareness memory identity")
        self.play(strip[1].animate.shift(LEFT * 0.76), run_time=1.64)
        self.at("perception fit together")
        self.play(strip[0].animate.shift(UP * 0.52),
                  strip[1].animate.shift(DOWN * 0.46 + RIGHT * 0.76), run_time=1.75)
        joined = split_strip(0.62, joined=True)
        self.at("joining together", lead=0.12)
        self.play(strip[1].animate.move_to(joined[1]),
                  FadeIn(label("Integration", 2.15, color=AMBER, size=44)), run_time=1.78)
        self.finish()


class S01Title(TitleCard):
    TITLE = "Dissociation and Personality Disorders"
    LESSON = "Schizophrenia-Spectrum, Dissociative and Personality Disorders"

    def construct(self):
        strip = split_strip(0.62, joined=True)
        heading = fit_text(self.TITLE, size=56, min_size=38, max_w=10.24,
                           font=TITLE_FONT).move_to(p(CENTER, 2.04))
        self.add(folio(), strip)
        self.play(strip.animate.move_to(p(strip.get_x(), -1.43)), FadeIn(heading), run_time=0.58)
        self.wait(0.80)
        self.play(FadeOut(heading), run_time=0.54)


def drive_route():
    route = VMobject(stroke_color=AMBER, stroke_width=51).set_points_as_corners([
        p(-4.63, -1.85), p(-2.70, -1.85), p(-2.70, 1.07),
        p(1.01, 1.07), p(1.01, -0.98), p(4.50, -0.98), p(4.50, 0.75),
    ]).set_stroke(AMBER, 51, opacity=0.54)
    route.joint_type = LineJointType.ROUND
    spine = route.copy().set_stroke(AMBER, 3.2, opacity=1)
    crossings = VGroup(*[
        Line(p(x - dx, y - dy), p(x + dx, y + dy), color=INK, stroke_width=8)
        for x, y, dx, dy in [
            (-2.70, -0.82, 0.41, 0), (-2.70, 0.34, 0.41, 0),
            (-1.22, 1.07, 0, 0.41), (0.00, 1.07, 0, 0.41), (1.01, 0.07, 0.41, 0),
            (2.44, -0.98, 0, 0.41), (3.59, -0.98, 0, 0.41),
        ]
    ])
    home = VGroup(
        rect(4.50, 1.51, 0.96, 0.73, AMBER, AMBER_PAPER, radius=0.08),
        Polygon(p(3.93, 1.88), p(4.50, 2.34), p(5.07, 1.88),
                stroke_color=AMBER, fill_color=AMBER_PAPER, fill_opacity=1),
        rect(4.50, 1.34, 0.23, 0.38, AMBER, PAPER, radius=0.03),
    )
    car = VGroup(
        rect(0, 0, 1.01, 0.64, INK, "#F0CC75", radius=0.15),
        rect(-0.01, 0, 0.33, 0.44, AMBER_PAPER, AMBER_PAPER, radius=0.09),
        Dot(p(0.40, 0.15), 0.047, color=INK),
        Dot(p(0.40, -0.15), 0.047, color=INK),
    ).move_to(route.get_start()).set_z_index(3)
    return VGroup(route, spine), spine, crossings, home, car


class S02Memory(SpokenScene):
    def construct(self):
        road, spine, crossings, home, car = drive_route()
        self.add(folio(), road, crossings, home, car)
        trip = ValueTracker(0)
        cross_at = (0.20, 0.27, 0.37, 0.45, 0.57, 0.73, 0.81)
        traveled = spine.copy().set_stroke(AMBER, 43, opacity=0.82).set_z_index(1)

        def trace_trip(path):
            path.pointwise_become_partial(spine, 0, trip.get_value())

        def travel(marker):
            a = trip.get_value()
            previous = spine.point_from_proportion(max(0, a - 0.008))
            following = spine.point_from_proportion(min(1, a + 0.008))
            dx, dy, _ = following - previous
            angle = np.arctan2(dy, dx)
            marker.rotate(angle - marker.heading).move_to(spine.point_from_proportion(a))
            marker.heading = angle

        def forget(marks):
            for mark, threshold in zip(marks, cross_at):
                progress = np.clip((trip.get_value() - threshold) / 0.13, 0, 1)
                mark.set_stroke(opacity=1 - 0.81 * progress)

        car.heading = 0
        car.add_updater(travel)
        crossings.set_z_index(2).add_updater(forget)
        traveled.add_updater(trace_trip, call_updater=True)
        self.add(traveled)
        self.at("you might get home")
        self.play(trip.animate.set_value(0.30), run_time=2.55, rate_func=linear)
        self.at("little memory")
        self.play(trip.animate.set_value(1), run_time=2.85, rate_func=linear)
        car.clear_updaters()
        crossings.clear_updaters()
        traveled.clear_updaters()
        self.at("mild everyday dissociation")
        mild = label("Everyday dissociation", 2.31, x=-0.85, color=AMBER, size=36)
        self.play(FadeIn(mild), run_time=0.68)

        self.at("dissociative disorders sit")
        page = rect(CENTER, -0.12, 10.2, 3.93, AMBER, AMBER_PAPER)
        self.play(FadeOut(mild), FadeOut(crossings), FadeOut(home), FadeOut(car), FadeOut(traveled),
                  Transform(road, page), run_time=1.46)
        record = VGroup(
            memory_piece(-2.87, -0.24, 2.73, 1.52),
            memory_piece(CENTER, -0.24, 2.73, 1.52, "diamond"),
            memory_piece(3.66, -0.24, 2.73, 1.52),
        )
        record[1][0].set_fill("#806035")
        self.play(LaggedStart(*[FadeIn(piece, shift=UP * 0.17) for piece in record],
                              lag_ratio=0.22), run_time=1.45)
        self.at("in dissociative amnesia")
        self.play(FadeIn(label("Dissociative amnesia", 2.49, color=AMBER, size=38)), run_time=0.73)
        self.at("can't recall")
        entry = record[1]
        entry.generate_target()
        entry.target.shift(DOWN * 1.33).set_opacity(0)
        empty = rect(CENTER, -0.24, 2.73, 1.52, AMBER_PAPER, BG, stroke=0)
        self.add(empty, entry)
        self.play(MoveToTarget(entry), run_time=2.02)
        self.remove(entry)
        self.at("far beyond ordinary forgetting")
        self.play(empty.animate.stretch_to_fit_width(3.08).stretch_to_fit_height(2.13), run_time=1.60)
        self.finish()


def identity_world():
    figure = person(CENTER, 0.95, height=1.72)
    strip = rect(CENTER, -0.55, 10.05, 1.38, AMBER, AMBER_PAPER)
    signs = VGroup(memory_piece(-1.37, -0.55, 1.57, 1.10, "dot"),
                   memory_piece(2.17, -0.55, 1.57, 1.10, "diamond"))
    for sign in signs:
        sign[0].set_fill("#71542C")
    gaps = VGroup(*[
        rect(x, -0.55, 0.84, 1.40, BG, BG, stroke=0, radius=0.015)
        for x in [-3.95, 0.40, 4.75]
    ])
    return figure, strip, signs, gaps


class S03DetachmentAndIdentity(SpokenScene):
    def construct(self):
        self.add(folio())
        room = rect(CENTER, -0.02, 8.96, 4.14, INK, WHITE_PAPER)
        room_lines = VGroup(
            trace([(-4.08, -2.09), (-2.44, -0.97), (3.24, -0.97), (4.88, -2.09)], "#929BAB"),
            Line(p(-2.44, -0.97), p(-2.44, 2.03), color="#929BAB", stroke_width=3),
            Line(p(3.24, -0.97), p(3.24, 2.03), color="#929BAB", stroke_width=3),
        )
        silhouette = person(-1.00, -0.05)
        contour = rect(-1.00, -0.05, 1.94, 3.21, AMBER, AMBER_PAPER, stroke=4)
        contour.set_fill(opacity=0.18)
        room_contour = rect(CENTER, -0.02, 9.16, 4.33, AMBER, AMBER_PAPER, stroke=4).set_fill(opacity=0)
        self.add(room, room_lines, silhouette)
        self.at("repeated or lasting")
        self.play(Create(contour), run_time=1.78)
        self.at("detachment from one's body")
        self.play(contour.animate.shift(RIGHT * 2.14), run_time=1.50)
        self.at("or surroundings")
        self.play(Create(room_contour), run_time=0.62)
        self.play(room_contour.animate.stretch_to_fit_width(9.85), run_time=0.90)
        name = label("Depersonalization/derealization disorder", 2.61, color=AMBER, size=36)
        self.at("depersonalization derealization")
        self.play(FadeIn(name), run_time=0.47)

        self.at("reality testing stays")
        self.play(FadeOut(VGroup(room, room_lines, silhouette, contour, room_contour, name)),
                  run_time=0.34)
        pane, icon, perception, evidence = reality_check(aligned=True)
        perception.shift(UP * 0.42)
        evidence.shift(DOWN * 0.35)
        self.play(GrowFromPoint(pane, p(-5.48, 1.82)), FadeIn(VGroup(icon, perception, evidence)),
                  run_time=0.53)
        reality = label("Reality testing stays intact", 2.62, color=CYAN, size=34)
        self.play(perception.animate.shift(DOWN * 0.42), evidence.animate.shift(UP * 0.35),
                  FadeIn(reality), run_time=0.91)

        self.at("dissociative identity disorder")
        self.play(FadeOut(reality), run_time=0.20)
        self.play(FadeOut(VGroup(pane, icon, perception, evidence), target_position=p(-5.48, 1.82)),
                  run_time=0.32)
        figure, strip, signs, gaps = identity_world()
        self.play(GrowFromPoint(strip, p(-5.48, 0)), FadeIn(figure), run_time=0.67)
        self.play(FadeIn(label("Dissociative identity disorder", 2.53, color=AMBER, size=36)), run_time=0.53)
        self.at("two or more distinct")
        self.play(LaggedStart(FadeIn(signs[0], shift=DOWN * 0.38),
                              FadeIn(signs[1], shift=DOWN * 0.38), lag_ratio=0.36), run_time=2.05)
        self.at("repeated gaps")
        self.play(LaggedStart(*[GrowFromCenter(gap) for gap in gaps], lag_ratio=0.40), run_time=2.18)
        self.finish()


class S04TwoModels(SpokenScene):
    def construct(self):
        figure, strip, signs, gaps = identity_world()
        diagram = VGroup(figure, strip, signs, gaps)
        self.add(folio(), diagram)
        self.at("how might this pattern develop")
        self.play(FadeOut(figure), VGroup(strip, signs, gaps).animate.shift(UP * 1.50), run_time=1.05)
        self.remove(diagram)
        self.add(strip, signs, gaps)
        left = proposal_path(p(-2.96, -0.71), p(-1.50, 0.05))
        right = proposal_path(p(3.76, -0.71), p(2.30, 0.05))
        title = label("Proposed explanations", 2.72, size=39)
        self.play(Create(left), Create(right), FadeIn(title), FadeIn(schematic()), run_time=1.27)

        self.at("post traumatic model")
        trauma = label("Severe early trauma", -1.91, x=-2.57, size=31, width=4.5)
        left_mark = label("Post-traumatic model", -2.55, x=-2.57, color=AMBER, size=28)
        self.play(FadeIn(left_mark), run_time=0.48)
        self.at("ongoing early childhood trauma")
        self.play(FadeIn(trauma), run_time=0.65)
        self.at("separates overwhelming memories")
        fragment = VGroup(signs[0].copy(),
                          memory_piece(0.40, 0.95, 1.57, 1.10))
        self.remove(signs[0])
        vacancy = rect(-0.49, 0.95, 3.35, 1.33, BG, BG, stroke=0, radius=0.02)
        self.add(vacancy, fragment)
        self.play(fragment.animate.shift(UP * 0.89), run_time=2.55)
        self.at("from everyday awareness")
        self.play(fragment.animate.shift(LEFT * 0.93), run_time=1.22)
        self.at("the socio cognitive model")
        self.play(FadeOut(VGroup(trauma, left_mark, left)), run_time=0.43)
        self.play(fragment.animate.shift(DOWN * 0.89 + RIGHT * 0.93), run_time=0.67)
        self.remove(fragment, vacancy)
        self.add(signs[0], gaps[1])
        right_mark = label("Sociocognitive model", -2.53, x=0.90, color=AMBER, size=28)
        self.play(FadeIn(right_mark), run_time=0.58)
        self.at("media portrayals")
        prompt = boxed_label("Media or leading\nquestions", INK, size=29, min_size=28,
                             box=(3.74, 1.04), fill_opacity=0.15).move_to(p(3.60, -1.58))
        self.play(FadeIn(prompt, shift=UP * 0.26), run_time=1.30)
        self.at("can shape how")
        distress = VGroup(
            Circle(radius=0.34, color=INK, stroke_width=2.5, fill_color="#6C7585",
                   fill_opacity=1).move_to(p(-1.54, -0.76)),
            trace([(-1.73, -0.70), (-1.64, -0.85), (-1.53, -0.63),
                   (-1.42, -0.83), (-1.34, -0.71)], INK, 2.3),
        ).scale(1.66).move_to(p(-0.87, -0.40))
        self.play(FadeIn(distress), run_time=0.64)
        self.play(prompt.animate.shift(LEFT * 1.27), distress.animate.shift(RIGHT * 1.99),
                  run_time=2.29)
        self.at("they may understand it")
        self.play(distress.animate.move_to(p(3.77, 0.23)),
                  signs[1][0].animate.set_fill("#98713D"), run_time=2.76)
        self.finish()


def report_mark(x, y, width=1.02, fill="#98713D", lines=INK):
    return VGroup(
        rect(x, y, width, 0.70, AMBER, fill, radius=0.12),
        trace([(x - width * 0.24, y + 0.11), (x + width * 0.24, y + 0.11)], lines, 2.6),
        trace([(x - width * 0.24, y - 0.09), (x + width * 0.12, y - 0.09)], lines, 2.6),
    )


def evidence_lanes():
    panels = TwoPanel("Team A", "Team B", colors=(INK, INK), top=1.97, bottom=-2.24,
                      gap=0.39, width=10.36, size=33).shift(RIGHT * CENTER)
    tracks, records, reports, unknowns = [], [], [], []
    for frame in (panels.left_frame, panels.right_frame):
        x = frame.get_x()
        tracks.append(rect(x, -0.39, 4.30, 0.79, AMBER, AMBER_PAPER))
        records.append(boxed_label("Early record", INK, size=29, min_size=28, box=(2.61, 0.66),
                                   fill_opacity=0.13).move_to(p(x - 0.27, 0.54)))
        reports.append(report_mark(x + 1.02, -0.39, width=2.02, fill="#DCAD60", lines=MAT))
        unknown = boxed_label("?", MAT, size=34, box=(2.20, 0.76))
        unknown.box.set_fill("#BFC8D3", opacity=1).set_stroke(INK)
        unknowns.append(unknown.move_to(p(x - 0.63, -1.55)))
    question = question_card("Who can study prompting?", y=2.58, color=INK, size=39)
    question.shift(RIGHT * (CENTER + 0.5))
    return panels, tracks, records, reports, unknowns, question


class S05PredictInterviews(SpokenScene):
    def construct(self):
        panels, tracks, records, reports, unknowns, question = evidence_lanes()
        self.add(folio(), panels, schematic())
        self.at("imagine two teams")
        self.play(*[GrowFromPoint(track, track.get_left()) for track in tracks], run_time=2.60)

        self.at("both have independent records")
        self.play(*[FadeIn(record, shift=DOWN * 0.60) for record in records], run_time=2.49)
        self.at("only one documents")
        self.play(*[FadeIn(chip, shift=LEFT * 0.68) for chip in unknowns], run_time=2.0)

        self.at("which team can also")
        self.play(FadeIn(question), run_time=0.89)
        self.at("what people report")
        self.play(*[FadeIn(report, shift=RIGHT * 1.88) for report in reports], run_time=2.16,
                  rate_func=rush_into)
        self.finish()


class S06PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        panels, tracks, records, reports, unknowns, question = evidence_lanes()
        self.add(folio(), panels, *tracks, *records, *reports, *unknowns, question, schematic())
        self.wait(4.5)


class S07FollowupReveal(SpokenScene):
    def construct(self):
        panels, tracks, records, reports, unknowns, _ = evidence_lanes()
        self.add(folio(), panels, *tracks, *records, *reports, *unknowns, schematic())
        x = panels.right_frame.get_x()
        notes = boxed_label("Interview notes", INK, size=29, min_size=28, box=(3.17, 0.67),
                            fill_opacity=0.15).move_to(unknowns[1])
        self.at("the team that documents")
        self.play(*[FadeOut(chip) for chip in unknowns],
                  panels.right_frame.animate.set_fill("#596572", opacity=1), run_time=0.40)
        self.play(FadeIn(notes), run_time=0.65)
        connector = DashedLine(p(x - 1.60, notes.get_top()[1] + 0.02),
                               p(x - 0.20, tracks[1].get_bottom()[1] - 0.02),
                               dash_length=0.16, dashed_ratio=0.67, color=INK, stroke_width=4.5)
        relation = label("Link to examine", -2.73, x=x - 1.10, size=30, width=3.6)
        self.at("can examine those links")
        self.play(Create(connector), FadeIn(relation), run_time=1.25)

        self.at("independent records let")
        self.play(FadeOut(connector), FadeOut(relation), run_time=0.32)
        self.play(FadeOut(panels), FadeOut(tracks[0]), FadeOut(tracks[1]),
                  FadeOut(records[0]), FadeOut(reports[0]), run_time=0.52)
        self.play(notes.animate.move_to(p(-2.67, -0.62)),
                  Transform(reports[1], report_mark(-0.31, -0.62, fill="#DCAD60", lines=MAT)),
                  run_time=0.75)
        self.at("early experiences separately")
        self.play(records[1].animate.move_to(p(x - 0.26, -1.64)), run_time=1.50)
        self.play(records[1].box.animate.set_stroke(INK, width=4), run_time=0.86)
        self.at("in any of these disorders")
        extended = rect(CENTER, -0.39, 10.18, 2.33, AMBER, "#524026")
        self.play(FadeOut(notes), FadeOut(records[1]), FadeOut(reports[1]), run_time=0.42)
        self.play(GrowFromPoint(extended, extended.get_left()), run_time=0.75)
        marker = person(-3.14, -0.76, height=1.40, color=INK, fill="#748092").set_z_index(2)
        pattern = label("Pattern", 0.36, x=-3.14, size=30, width=2.5)
        explanation = label("Explanation", 0.36, x=0.05, size=30, width=2.7)
        change = label("Change over time", 0.36, x=3.59, size=30, width=3.35)
        self.at("what pattern people experience")
        self.play(FadeIn(marker), FadeIn(pattern), run_time=0.62)
        self.at("what might explain it")
        self.play(FadeIn(report_mark(-3.14, -0.76)), marker.animate.move_to(p(0.05, -0.76)),
                  FadeIn(explanation), run_time=0.88)
        self.at("how it changes")
        self.play(FadeIn(report_mark(0.05, -0.76)), marker.animate.move_to(p(3.59, -0.76)),
                  FadeIn(change), run_time=1.33)
        self.wait(0.80)
        self.finish()


def cluster_cards():
    cards, labels = [], []
    for name, x, y in [("A", -2.95, 0.07), ("B", CENTER, 0.60), ("C", 3.75, 0.07)]:
        card = rect(x, y, 4.33, 3.16, VIOLET, VIOLET_PAPER, stroke=3)
        card.set_fill(opacity=0.54)
        cards.append(card)
        labels.append(label(f"Cluster {name}", y + 0.99, x=x, color=VIOLET, size=33, width=3.2))
    marker = person(-1.26, -0.20, height=1.35, fill="#748092")
    return cards, labels, marker


class S08Clusters(SpokenScene):
    def construct(self):
        self.add(folio())
        pattern = tile(CENTER, 0.02, 2.49).set_z_index(2)
        self.at("personality disorders involve")
        self.play(GrowFromPoint(pattern, p(-5.48, -1.82)), run_time=1.53)
        settings = [
            VGroup(rect(x, 0.28, 3.05, 2.85, VIOLET, VIOLET_PAPER),
                   label(name, -1.72, x=x, color=INK, size=32, width=2.7))
            for x, name in [(-3.07, "Work"), (CENTER, "Family"), (3.87, "Friends")]
        ]
        positions = [-3.07, CENTER, 3.87]
        tiles = [tile(x, 0.28, 1.71).set_z_index(2) for x in positions]
        self.at("across settings")
        self.play(Transform(pattern, tiles[0]), FadeIn(settings[0]), run_time=0.85)
        self.play(FadeIn(settings[1]), TransformFromCopy(pattern, tiles[1]), run_time=0.78)
        self.play(FadeIn(settings[2]), TransformFromCopy(tiles[1], tiles[2]), run_time=0.93)
        self.at("interfere with daily life")
        self.play(*[setting[0].animate.set_fill("#49395F") for setting in settings], run_time=1.55)

        self.at("the diagnostic manual")
        cards, names, marker = cluster_cards()
        self.play(FadeOut(VGroup(*settings, pattern, *tiles[1:])), run_time=0.56)
        self.play(LaggedStart(*[GrowFromPoint(card, p(CENTER, 0.28)) for card in cards],
                              lag_ratio=0.40), run_time=2.55)
        self.play(FadeIn(schematic()), FadeIn(names[0]), run_time=0.48)
        self.at("odd or eccentric")
        style_a = label("Odd or eccentric", -2.15, color=VIOLET, size=34)
        style_b = label("Dramatic, emotional, or erratic", -2.15, color=VIOLET, size=34)
        style_c = label("Anxious or fearful", -2.15, color=VIOLET, size=34)
        self.play(FadeIn(style_a), cards[0].animate.set_fill("#62507A", opacity=0.86), run_time=0.62)
        self.play(FadeIn(names[1]), run_time=0.37)
        self.at("dramatic emotional or erratic")
        self.play(swap(style_a, style_b, run_time=0.63),
                  cards[0].animate.set_fill(VIOLET_PAPER, opacity=0.54),
                  cards[1].animate.set_fill("#62507A", opacity=0.86), run_time=0.72)
        self.play(FadeIn(names[2]), run_time=0.39)
        self.at("anxious or fearful")
        self.play(swap(style_b, style_c, run_time=0.73),
                  cards[1].animate.set_fill(VIOLET_PAPER, opacity=0.54),
                  cards[2].animate.set_fill("#62507A", opacity=0.86), run_time=0.86)

        self.at("people can meet criteria")
        marker.shift(LEFT * 0.75)
        self.play(FadeOut(style_c), FadeIn(marker, shift=RIGHT * 0.55),
                  cards[2].animate.set_fill(VIOLET_PAPER, opacity=0.54), run_time=1.00)
        self.play(marker.animate.shift(RIGHT * 0.75), run_time=1.70)
        self.finish()


def followup(y=-0.20, marker_height=2.18, height=1.15):
    track = rect(CENTER, y, 10.12, height, VIOLET, VIOLET_PAPER, stroke=2.8)
    stops = VGroup(*[
        Circle(radius=0.105, color=VIOLET, stroke_width=2.25, fill_color=VIOLET_PAPER,
               fill_opacity=1).move_to(p(x, y)) for x in [-3.96, -1.78, CENTER, 2.58, 4.76]
    ])
    marker = person(4.76, y, height=marker_height, color=INK, fill="#748092").set_z_index(2)
    return track, stops, marker


class S09TraitsOverTime(SpokenScene):
    def construct(self):
        cards, names, marker = cluster_cards()
        tag = schematic()
        self.add(folio(), *cards, *names, marker, tag)
        trait = boxed_label("Impulsivity", VIOLET, size=31, min_size=28, box=(4.4, 0.60),
                            fill_opacity=0.17).move_to(p(-0.72, -2.12))
        trait.box.set_fill("#634E7D", opacity=1)
        trait.label.set_color(INK)
        self.at("twin studies link")
        self.play(FadeIn(trait.box, shift=RIGHT * 2.10), run_time=2.12)
        self.at("genetic risks for broad traits")
        self.play(trait.box.animate.stretch_to_fit_width(8.32).move_to(p(CENTER, -2.12)), run_time=1.86)
        self.at("like impulsivity")
        self.play(FadeIn(trait.label), run_time=0.83)

        track, stops, traveler = followup()
        self.at("time adds another way")
        self.play(FadeOut(trait), *[FadeOut(name) for name in names],
                  FadeOut(cards[0]), FadeOut(cards[2]), FadeOut(marker), run_time=0.55)
        self.play(Transform(cards[1], track), run_time=1.15)
        self.play(LaggedStart(*[FadeIn(stop) for stop in stops], lag_ratio=0.18), run_time=1.30)
        traveler.shift(LEFT * 8.72)
        self.at("borderline personality disorder")
        title = label("Borderline personality disorder", 2.03, color=VIOLET, size=38)
        self.play(FadeIn(traveler), run_time=0.42)
        self.play(FadeIn(title), run_time=0.59)
        traits = [boxed_label(word, INK, size=34, min_size=28, box=(6.30, 1.04),
                              fill_opacity=0.4).move_to(p(1.11, 1.00))
                  for word in ("Relationships", "Self-image", "Emotion", "Impulsivity")]
        for face, fill in zip(traits, ("#54446B", VIOLET_PAPER, "#54446B", VIOLET_PAPER)):
            face.box.set_fill(fill, opacity=1)
        self.at("instability in relationships")
        self.play(FadeIn(traits[0]), run_time=0.73)
        self.at("self image")
        self.play(swap(traits[0], traits[1], run_time=0.61),
                  Rotate(traveler, PI, axis=UP), run_time=0.64)
        self.at("and emotion")
        self.play(swap(traits[1], traits[2], run_time=0.62),
                  Rotate(traveler, PI, axis=UP), run_time=0.67)
        self.at("alongside impulsivity")
        self.play(swap(traits[2], traits[3], run_time=0.72),
                  Rotate(traveler, PI, axis=UP), run_time=0.80)
        self.at("researchers followed hospitalized adults")
        duration = label("16 years of follow-up", -1.55, size=34)
        self.play(FadeOut(traits[3]), run_time=0.54)
        self.play(traveler.animate.shift(RIGHT * 4.36), run_time=2.30, rate_func=linear)
        self.at("16 years")
        self.play(traveler.animate.move_to(p(4.76, -0.20)), FadeIn(duration), run_time=1.34)
        self.finish()


def results_surface():
    return rect(CENTER, -0.23, 10.12, 4.07, VIOLET, VIOLET_PAPER, stroke=2.8)


def proportion(y, value=0):
    left, width = -4.20, 9.2
    track = rect(left + width / 2, y, width, 0.75, VIOLET, PAPER, stroke=2.4)
    progress = ValueTracker(value)

    def fill():
        inset = 0.035
        w = max(0.001, (width - 2 * inset) * progress.get_value())
        return Rectangle(width=w, height=0.699, stroke_width=0, fill_color=VIOLET,
                         fill_opacity=1 if progress.get_value() else 0).move_to(p(left + inset + w / 2, y))

    return track, always_redraw(fill), progress


def results_labels():
    return (
        label("Hospitalized adults", 2.51, x=-2.57, size=35, width=4.2),
        label("Rates may differ elsewhere", 2.51, x=2.77, size=29, width=4.6),
        label("Remission: 99%", 1.35, x=-2.84, color=INK, size=32, width=3.64),
        label("Recovery: 60%", -0.38, x=-2.84, color=INK, size=32, width=3.64),
        label("At least two years", -2.67, size=32),
    )


class S10RemissionAndRecovery(SpokenScene):
    def construct(self):
        track, stops, marker = followup()
        old = VGroup(label("Borderline personality disorder", 2.03, color=VIOLET, size=38),
                     label("16 years of follow-up", -1.55, size=34), schematic())
        self.add(folio(), track, stops, marker, old)
        cohort, qualifier, remission, recovery, span = results_labels()
        bar_a, fill_a, value_a = proportion(0.51)
        bar_b, fill_b, value_b = proportion(-1.19)
        self.at("in that group")
        self.play(FadeOut(old), run_time=0.27)
        self.play(Transform(track, results_surface()), FadeIn(cohort),
                  FadeOut(VGroup(stops, marker)), run_time=0.55)
        self.play(FadeIn(bar_a), run_time=0.41)
        self.add(fill_a)
        self.at("99 had")
        self.play(value_a.animate.set_value(0.99), run_time=1.56, rate_func=linear)
        self.at("years of remission")
        self.play(FadeIn(remission), FadeIn(span), run_time=0.70)

        self.at("stopped meeting full diagnostic criteria")
        definition = boxed_label("Below full diagnostic criteria", INK, size=29, min_size=28,
                                 box=(5.52, 0.56), fill_opacity=0.25).move_to(p(2.31, 1.34))
        definition.box.set_fill("#54446B", opacity=1)
        self.play(FadeIn(definition), run_time=1.43)
        self.at("60 had", lead=0.53)
        self.play(FadeOut(definition), FadeIn(bar_b), run_time=0.30)
        self.add(fill_b)
        self.play(value_b.animate.set_value(0.60), run_time=1.43, rate_func=linear)
        self.at("years of recovery")
        self.play(FadeIn(recovery), run_time=0.83)

        self.at("recovery also required")
        functioning = boxed_label("Social and work functioning", INK, size=29, min_size=28,
                                  box=(5.52, 0.56), fill_opacity=0.25).move_to(p(2.31, -0.39))
        functioning.box.set_fill("#54446B", opacity=1)
        self.play(FadeIn(functioning), run_time=1.65)
        self.at("those percentages may differ")
        self.play(FadeOut(functioning), run_time=0.53)
        self.play(FadeIn(qualifier), run_time=1.04)
        self.finish()


def dimensional_track(y):
    base = rect(CENTER, y, 8.37, 0.61, VIOLET, VIOLET_PAPER)
    rail = Line(p(-3.48, y), p(4.28, y), color=VIOLET, stroke_width=3.6)
    knob = Circle(radius=0.265, color=INK, stroke_width=2.25,
                  fill_color=VIOLET, fill_opacity=1).move_to(p(-2.64, y))
    return VGroup(base, rail), knob


class S11ScalesAndReturn(SpokenScene):
    def construct(self):
        results = results_surface()
        labels = results_labels()
        bar_a, fill_a, _ = proportion(0.51, 0.99)
        bar_b, fill_b, _ = proportion(-1.19, 0.60)
        self.add(folio(), results, *labels, bar_a, fill_a, bar_b, fill_b)
        fill_a.clear_updaters()
        fill_b.clear_updaters()
        self.at("overlap and change")
        self.play(FadeOut(VGroup(*labels)), run_time=0.45)
        self.play(FadeOut(VGroup(bar_a, fill_a), shift=DOWN * 0.62),
                  FadeOut(VGroup(bar_b, fill_b), shift=UP * 0.72),
                  run_time=0.56)
        self.play(Transform(results, followup()[0]), run_time=0.54)
        self.remove(results)

        top, first = dimensional_track(1.00)
        bottom, second = dimensional_track(-0.46)
        self.at("a dimensional model")
        self.play(GrowFromPoint(top, p(CENTER, -0.20)), run_time=0.86)
        self.at("rates traits")
        traits = label("Traits", 1.68, x=-2.88, color=VIOLET, size=34)
        impairment = label("Impairment", 0.26, x=-2.36, color=VIOLET, size=34)
        self.play(FadeIn(traits), run_time=0.48)
        self.at("and impairment")
        self.play(GrowFromPoint(bottom, p(CENTER, -0.20)), run_time=0.80)
        self.play(FadeIn(impairment), FadeIn(schematic()), run_time=0.58)
        self.at("people can share traits")
        extent = Line(p(-3.48, 1.00), first.get_center(), color=VIOLET, stroke_width=25)
        self.play(FadeIn(extent), FadeIn(first), FadeIn(second), run_time=0.43)
        self.play(first.animate.shift(RIGHT * 5.71),
                  extent.animate.put_start_and_end_on(p(-3.48, 1.00), p(3.07, 1.00)),
                  run_time=3.00, rate_func=linear)

        self.at("following the same people")
        strip, stops, marker = followup(y=-1.64, marker_height=1.38, height=1.45)
        marker.shift(LEFT * 8.72)
        self.play(GrowFromPoint(strip, strip.get_left()), run_time=1.04)
        self.play(LaggedStart(*[FadeIn(stop) for stop in stops], lag_ratio=0.15),
                  FadeIn(marker), run_time=0.85)
        self.play(marker.animate.shift(RIGHT * 8.72), run_time=2.30)
        self.at("starting point for testing")
        question = boxed_label("?", INK, size=60, min_size=28, box=(2.07, 1.06),
                               fill_opacity=0.3).move_to(p(4.06, 2.07))
        question.box.set_fill(WHITE_PAPER, opacity=1)
        self.play(GrowFromCenter(question.box), run_time=0.72)
        self.play(FadeIn(question.label), run_time=0.78)
        self.finish()


class S12End(EndCard):
    LINE = "Describe the pattern, test explanations, and follow people over time."
