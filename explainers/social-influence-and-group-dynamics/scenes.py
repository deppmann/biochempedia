"""Social influence, staged as an overhead tabletop demonstration."""

from bp_parts import *

# COLOR MAP: teal = participant, gold = other people/shared answer,
# purple = social cue, white = physical props and text.
PURPLE = "#C6A3F5"
PAPER = "#ECE8DF"
PAPER_EDGE = "#A9AAA9"
INK = "#253043"
SURFACE = "#242D3B"


def xy(x, y):
    return np.array([x, y, 0.0])


STUDENT = xy(-5.38, -0.52)
PEERS = (xy(1.90, 2.65), xy(4.12, 2.65))
AUTHORITY = PEERS[1]
LOOSE_ANSWER = xy(-2.75, -1.22)
MATCH = xy(0.16, -0.19)
WRONG = xy(0.16, 0.94)
SHARED_WRONG = xy(4.03, 0.94)
SHARED_LOOSE = xy(4.03, 1.94)
SHARED_BESIDE = xy(-0.98, WRONG[1])
TRAY_CARDS = (xy(-1.88, 0.38), xy(1.88, 0.38))
PILE = xy(0.15, -0.93)
NAMED_WORK = (xy(-1.58, -0.65), xy(1.88, -0.65))
PANEL_STUDENT = xy(-4.79, -0.56)
CONTRIBUTORS = (STUDENT, xy(5.30, -0.52))
SWITCHES = tuple(xy(x, -0.44) for x in (-2.72, -1.57, -0.42, 0.73, 1.88, 3.03))
SWITCH_TRACK_CENTER = xy(0.15, -0.44)


def plate(width, height, center, fill=PAPER, edge=PAPER_EDGE, corner=0.19):
    return RoundedRectangle(
        width=width, height=height, corner_radius=corner,
        stroke_color=edge, stroke_width=2, fill_color=fill, fill_opacity=1,
    ).move_to(center)


def tabletop():
    face = plate(13.34, 7.32, ORIGIN, SURFACE, "#3D4859", 0.34)
    lip = plate(13.34, 7.32, DOWN * 0.10, "#151B26", "#313A49", 0.34)
    return VGroup(lip, face).set_z_index(-10)


def tabletop_tag(words):
    return scope_tag(words, size=28, color=TEXT).shift(LEFT * 0.48)


def pawn(color, center, angle=0, anonymous=False, strong_outline=False):
    """A head and shoulders seen from above; rotate to show whom the pawn faces."""
    rim = "#1A2633"
    rim_width = 5 if strong_outline or anonymous else 2.5
    shoulders = Ellipse(width=1.24, height=0.68, color=rim, stroke_width=rim_width,
                        fill_color=color, fill_opacity=1).move_to(DOWN * 0.14)
    head = Circle(radius=0.32, color=rim, stroke_width=rim_width,
                  fill_color="#A9B2BF" if anonymous else color,
                  fill_opacity=1).move_to(UP * 0.22)
    glint = Arc(radius=0.22, start_angle=0.26 * PI, angle=0.47 * PI,
                color=TEXT, stroke_width=2).move_arc_center_to(head.get_center())
    glint.set_opacity(0 if anonymous else 0.60)
    g = VGroup(shoulders, head, glint).move_to(center)
    return g.rotate(angle, about_point=center).set_z_index(3)


def answer(color, center):
    fill = {TEAL: "#0F6973", GOLD: "#845B14"}.get(color, TEXT)
    tile = plate(0.87, 0.66, ORIGIN, fill, color if color != PAPER else INK, 0.11)
    dash = Line(LEFT * 0.21, RIGHT * 0.21,
                color=INK if color == PAPER else TEXT, stroke_width=4)
    return VGroup(tile, dash).move_to(center).set_z_index(4)


def line_card(ambiguous=False):
    prop = plate(8.42, 3.79, xy(0.30, -0.20))
    divider = Line(xy(-0.76, -1.79), xy(-0.76, 1.38),
                   color=PAPER_EDGE, stroke_width=2)
    sample = Line(xy(-3.40, MATCH[1]), xy(-1.79, MATCH[1]), color=INK, stroke_width=8)
    lengths = (1.80, 1.61, 1.46) if ambiguous else (2.53, 1.61, 0.92)
    options = VGroup(*[
        Line(xy(0.91, y), xy(0.91 + length, y), color=INK, stroke_width=8)
        for y, length in zip((0.94, -0.19, -1.32), lengths)
    ])
    sample.set_z_index(2)
    options.set_z_index(2)
    return VGroup(prop, divider, sample, options), sample, options


def line_focus(line):
    return plate(line.width + 0.32, 0.65, line.get_center(), TEAL, TEAL, 0.15).set_z_index(1)


def asch_table():
    board, sample, options = line_card()
    student = pawn(TEAL, STUDENT, -PI / 2)
    peers = VGroup(*(pawn(GOLD, p, PI) for p in PEERS))
    return board, sample, options, student, peers


def practice_card():
    # Actual cut-out in the paper, open at the right edge.
    outline = [
        xy(-3.91, -2.00), xy(4.51, -2.00), xy(4.51, -0.67), xy(-2.29, -0.67),
        xy(-2.29, 0.35), xy(4.51, 0.35), xy(4.51, 1.60), xy(-3.91, 1.60),
    ]
    return Polygon(*outline, color=PAPER_EDGE, stroke_width=2,
                   fill_color=PAPER, fill_opacity=1)


def practice_tokens():
    tile = plate(1.10, 0.73, xy(3.56, 0.98), "#6BDAE0", INK, 0.12)
    mark = Line(LEFT * 0.29, RIGHT * 0.29, color=INK, stroke_width=4).move_to(tile)
    return (pawn(TEAL, STUDENT, -PI / 2),
            VGroup(*(pawn(GOLD, p, PI) for p in PEERS)),
            VGroup(tile, mark).set_z_index(4))


def tray():
    shell = plate(8.42, 3.56, xy(0.30, -0.75))
    well = plate(7.88, 3.24, xy(0.30, -0.69), "#4E5E72", "#929DAD", 0.14)
    base = plate(7.55, 3.02, xy(0.30, -0.61), "#6E8097", "#7B8CA1", 0.12)
    return VGroup(shell, well, base)


def contribution(center):
    return plate(1.68, 0.90, center, "#FCF8ED", "#778392", 0.10).set_z_index(4)


def name_tag(name, center):
    return T(name, 29, INK, weight=BOLD).move_to(center).set_z_index(5)


def prediction():
    cards = VGroup(*(contribution(p) for p in TRAY_CARDS))
    question = question_card("When is slacking easier?", y=2.97, color=TEXT, size=42).question
    question.set_x(0)
    names = boxed_label("Names", TEXT, size=30).move_to(xy(TRAY_CARDS[0][0], 1.78))
    blanks = boxed_label("Blank cards", TEXT, size=30).move_to(xy(TRAY_CARDS[1][0], 1.78))
    return cards, question, names, blanks


def shared_base(emphasized=False):
    board = plate(9.02, 2.73, xy(0.30, -0.39), "#AB8332", GOLD)
    fill = "#E1B95D" if emphasized else "#8D682B"
    trim = plate(8.63, 2.33, xy(0.30, -0.39), fill, "#DAB457", 0.14)
    return VGroup(board, trim)


def cue_card(words, point):
    return boxed_label(words, PURPLE, size=32, pad=0.24,
                       fill_opacity=0.22).move_to(point).set_z_index(5)


def switch_track():
    track = plate(7.72, 1.91, SWITCH_TRACK_CENTER, "#BCC5CF", "#929EAE", 0.24)
    sockets = VGroup(*(
        plate(1.03, 1.56, p, "#394454", "#293648", 0.12) for p in SWITCHES
    ))
    return VGroup(track, sockets)


def switch_panel():
    board = plate(8.42, 3.56, xy(0.30, -0.29))
    return VGroup(board, switch_track())


def switch_marker(index):
    cap = plate(0.98, 1.41, ORIGIN, "#6BDAE0", "#2A7780", 0.12)
    dash = Line(LEFT * 0.23, RIGHT * 0.23, color=INK, stroke_width=5)
    return VGroup(cap, dash).move_to(SWITCHES[index]).set_z_index(4)


def participant_and_authority():
    return pawn(TEAL, STUDENT, -PI / 2), pawn(GOLD, AUTHORITY, 0.82 * PI)


def learner_cards():
    learner = boxed_label("Learner", TEXT, size=31, pad=0.22).move_to(xy(-2.26, -2.92))
    zero = T("Zero real shocks", 32, TEXT, weight=BOLD).move_to(xy(2.19, -2.92))
    return learner, zero


def folded_slate():
    slate = plate(8.42, 2.10, xy(0.30, -1.04))
    fold = Line(xy(-3.52, -1.69), xy(4.12, -1.69), color=PAPER_EDGE, stroke_width=2)
    return VGroup(slate, fold)


def comparison_track(center):
    scale = 0.68
    track = switch_track().scale(scale).move_to(center)
    positions = tuple(center + scale * (point - SWITCH_TRACK_CENTER) for point in SWITCHES)
    return track, positions, switch_marker(0).scale(scale).move_to(positions[0])


class S00Hook(SpokenScene):
    def construct(self):
        board, sample, options, student, peers = asch_table()
        shared = answer(GOLD, SHARED_LOOSE)
        held = answer(TEAL, LOOSE_ANSWER)
        schematic = tabletop_tag("Schematic")
        self.add(tabletop(), board, student, peers, schematic)
        self.at("why agree", lead=0)
        self.play(FadeIn(shared, shift=DOWN * 0.26), FadeIn(held, shift=RIGHT * 0.24), run_time=0.48)
        self.play(shared.animate.move_to(SHARED_WRONG), run_time=1.43)
        self.at("on this card")
        focus_sample, focus_match = line_focus(sample), line_focus(options[1])
        self.play(FadeOut(schematic), FadeIn(focus_sample), run_time=1.23)
        self.at("plainly matches", lead=0.4)
        self.play(FadeIn(focus_match), run_time=1.12)
        self.at("yet in solomon", lead=0.52)
        self.play(FadeOut(focus_sample), FadeOut(focus_match), run_time=1.05)
        self.at("some students said", lead=0.67)
        self.play(held.animate.move_to(WRONG), run_time=2.7, rate_func=linear)
        self.at("hearing others")
        self.play(Indicate(shared, color=GOLD, scale_factor=1.16), run_time=1.33)
        self.at("the student had")
        self.play(held.animate.move_to(LOOSE_ANSWER + DOWN * 0.25), run_time=0.82)
        self.at("answer aloud")
        arcs = VGroup(*[
            Arc(radius=r, start_angle=-0.20 * PI, angle=0.47 * PI,
                arc_center=STUDENT, color=PURPLE, stroke_width=4)
            for r in (0.92, 1.22)
        ]).set_z_index(4)
        self.play(Create(arcs), *(p.animate.rotate(-0.40) for p in peers), run_time=0.93)
        self.at("everyone could hear")
        self.play(FadeOut(arcs), run_time=0.65)
        self.finish()


class S01Title(TitleCard):
    TITLE = "How Social Cues Shape Behavior"
    LESSON = "Social Influence, Conformity, Obedience and Group Dynamics"

    def construct(self):
        board, _, _, student, peers = asch_table()
        for peer in peers:
            peer.rotate(-0.40)
        held = answer(TEAL, LOOSE_ANSWER + DOWN * 0.25)
        shared = answer(GOLD, SHARED_WRONG)
        title = fit_text(self.TITLE, max_w=11.5, size=48, min_size=36, font=TITLE_FONT)
        title.move_to(xy(0, -2.89))
        self.add(tabletop(), board, student, peers, held, shared)
        self.play(FadeOut(held), FadeOut(shared), FadeIn(title, shift=UP * 0.12), run_time=0.52)
        self.play(student.animate.rotate(-0.16), run_time=0.46)
        self.wait(0.50)
        self.play(FadeOut(title), student.animate.rotate(0.16),
                  *(p.animate.rotate(0.40) for p in peers), run_time=0.52)


class S02AschTest(SpokenScene):
    def construct(self):
        board, sample, options, student, peers = asch_table()
        shared = answer(GOLD, SHARED_LOOSE)
        bridge = Line(peers[0].get_center(), peers[1].get_center(),
                      color=GOLD, stroke_width=7).set_z_index(2)
        self.add(tabletop(), board, student, peers)
        self.at("had actors", lead=0.95)
        self.play(Create(bridge), FadeIn(shared), run_time=0.80)
        self.at("the same wrong answer", lead=0.72)
        self.play(shared.animate.move_to(SHARED_WRONG), run_time=1.56)
        self.at("students judging", lead=0.92)
        self.play(FadeOut(peers, shift=UP * 0.78), FadeOut(shared, shift=UP * 0.75),
                  FadeOut(bridge, shift=UP * 0.78), run_time=1.37)
        self.at("in writing", lead=0.45)
        slip = answer(PAPER, LOOSE_ANSWER)
        self.play(FadeIn(slip, shift=RIGHT * 0.35), run_time=0.38)
        self.play(slip.animate.move_to(MATCH), run_time=1.65)
        self.at("after hearing", lead=0.45)
        held = answer(TEAL, MATCH)
        self.play(ReplacementTransform(slip, held), FadeIn(peers, shift=UP * 0.58),
                  FadeIn(bridge, shift=UP * 0.58), FadeIn(shared, shift=UP * 0.58), run_time=1.55)
        self.at("students made more errors", lead=0.43)
        self.play(held.animate.move_to(WRONG), run_time=2.22)
        self.at("most answers", lead=0.55)
        self.play(held.animate.move_to(MATCH), run_time=1.35, rate_func=linear)
        focus = line_focus(options[1])
        self.play(FadeIn(focus), run_time=0.65)
        self.play(FadeOut(focus), run_time=0.72)
        self.finish()


class S03ConformityMotives(SpokenScene):
    def construct(self):
        board, _, _, student, peers = asch_table()
        bridge = Line(peers[0].get_center(), peers[1].get_center(),
                      color=GOLD, stroke_width=7).set_z_index(2)
        held = answer(TEAL, MATCH)
        shared = answer(GOLD, SHARED_WRONG)
        self.add(tabletop(), board, student, peers, bridge, held, shared)
        self.at("matching a group", lead=0)
        route = CubicBezier(SHARED_WRONG, xy(4.08, 3.17), xy(-0.83, 3.17), SHARED_BESIDE)
        self.play(FadeOut(peers, shift=UP * 0.74), FadeOut(bridge, shift=UP * 0.74),
                  MoveAlongPath(shared, route), run_time=2.65)
        self.at("go along to fit in", lead=1.12)
        self.play(held.animate.move_to(WRONG), run_time=1.63)
        self.at("normative social influence", lead=0.52)
        normative = caption("Normative social influence", 35, TEXT, y=-2.91).set_x(0)
        self.play(FadeIn(normative, shift=UP * 0.14), run_time=0.75)
        self.at("take agreement as evidence", lead=0.78)
        reset = CubicBezier(WRONG, xy(0.16, -0.51), xy(-1.56, -1.46), LOOSE_ANSWER)
        self.play(MoveAlongPath(held, reset), FadeOut(normative), run_time=1.72)
        self.at("especially when the match", lead=1.10)
        close_board, _, _ = line_card(ambiguous=True)
        self.play(FadeOut(board, shift=DOWN * 0.42), run_time=0.69)
        self.play(FadeIn(close_board, shift=DOWN * 0.46),
                  student.animate.rotate(-0.24), run_time=1.23)
        self.at("informational social influence", lead=0.75)
        informational = caption("Informational social influence", 35, TEXT, y=-2.91).set_x(0)
        self.play(Indicate(shared, color=GOLD, scale_factor=1.13),
                  FadeIn(informational, shift=UP * 0.14), run_time=1.42)
        self.finish()


class S04Audience(SpokenScene):
    def construct(self):
        board, _, _ = line_card(ambiguous=True)
        student, peers, tile = practice_tokens()
        student.rotate(-0.24)
        informational = caption("Informational social influence", 35, TEXT, y=-2.91).set_x(0)
        shared, held = answer(GOLD, SHARED_BESIDE), answer(TEAL, LOOSE_ANSWER)
        self.add(tabletop(), board, student, informational, shared, held)
        self.at("quiet observers", lead=0.60)
        self.play(FadeOut(informational), FadeOut(shared), FadeOut(held),
                  FadeIn(peers, shift=DOWN * 0.68), student.animate.rotate(0.24), run_time=1.15)
        practice = practice_card()
        self.play(Succession(board.animate.rotate(PI / 12).scale(0.82),
                             ReplacementTransform(board, practice)), run_time=1.70)
        ready = xy(3.56, -0.16)
        tile.move_to(xy(5.35, -0.16))
        self.at("social facilitation", lead=0.75)
        facilitation = caption("Social facilitation", 35, TEXT, y=-2.91).set_x(0)
        self.play(FadeIn(tile), FadeIn(facilitation), run_time=0.70)
        self.play(tile.animate.move_to(ready), run_time=1.10)
        self.at("in one model")
        scheme = tabletop_tag("In this model")
        self.play(FadeOut(facilitation), FadeIn(scheme), run_time=0.75)
        self.at("raises arousal", lead=0.18)
        ring = Circle(radius=0.74, color=PURPLE, stroke_width=13,
                      fill_color=PURPLE, fill_opacity=0.54).move_to(STUDENT)
        self.play(FadeIn(ring), run_time=0.35)
        self.play(ring.animate.scale(1.72), run_time=1.50, rate_func=linear)
        self.play(FadeOut(ring), run_time=0.73)
        self.at("that strengthens", lead=0.35)
        self.play(tile.animate.move_to(xy(-1.82, -0.16)), run_time=3.15, rate_func=linear)
        self.at("a correct move", lead=0.67)
        self.play(FadeOut(tile), run_time=0.43)
        tile.move_to(xy(5.14, 1.18))
        self.play(FadeIn(tile), run_time=0.40)
        self.at("or a mistake", lead=0.42)
        self.play(tile.animate.move_to(xy(3.56, 0.98)), run_time=1.36, rate_func=rush_into)
        self.play(FadeOut(scheme), run_time=0.37)
        self.finish()


class S05PredictEffort(SpokenScene):
    def construct(self):
        practice = practice_card()
        student, peers, old_tile = practice_tokens()
        collection = tray()
        cards, question, names, blanks = prediction()
        self.add(tabletop(), practice, student, peers, old_tile)
        self.at("people respond", lead=0.42)
        self.play(FadeOut(old_tile), FadeOut(peers[0], shift=UP * 0.60),
                  peers[1].animate.move_to(CONTRIBUTORS[1]).rotate(-PI / 2), run_time=1.85)
        self.at("the situation gives", lead=0.80)
        self.play(practice.animate.stretch(0.42, 1), run_time=0.98)
        self.play(FadeOut(practice), GrowFromCenter(collection), run_time=1.50)
        self.at("everyone at this table")
        for card, x in zip(cards, (-3.07, 3.07)):
            card.move_to(xy(x, 1.82))
        self.play(FadeIn(cards, shift=DOWN * 0.28), run_time=0.78)
        self.at("feeds cards", lead=0.50)
        self.play(*(card.animate.move_to(target + DOWN * 0.50)
                    for card, target in zip(cards, TRAY_CARDS)), run_time=2.24)
        self.at("when would slacking", lead=0.47)
        self.play(FadeIn(question, shift=DOWN * 0.12), run_time=1.16)
        self.at("each card carried", lead=0.35)
        self.play(FadeIn(names, shift=DOWN * 0.11),
                  cards[0].animate.shift(UP * 0.15), run_time=0.85)
        self.at("if the cards were blank", lead=0.17)
        self.play(FadeIn(blanks, shift=DOWN * 0.11), run_time=0.54)
        self.play(FadeOut(student, shift=LEFT * 0.65), FadeOut(peers[1], shift=RIGHT * 0.50),
                  *(card.animate.move_to(p) for card, p in zip(cards, TRAY_CARDS)),
                  run_time=1.48, rate_func=linear)
        self.finish()


class S06PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        cards, question, names, blanks = prediction()
        self.add(tabletop(), tray(), cards, question, names, blanks)
        self.wait(4.5)


class S07Loafing(SpokenScene):
    def construct(self):
        cards, question, names, blanks = prediction()
        contributors = VGroup(pawn(TEAL, CONTRIBUTORS[0], -PI / 2),
                              pawn(GOLD, CONTRIBUTORS[1], PI / 2))
        self.add(tabletop(), tray(), cards, question, names, blanks)
        self.at("blank cards make", lead=0)
        self.remove(question, names, blanks)
        self.add(contributors)
        self.play(cards[0].animate.move_to(PILE + LEFT * 0.04 + DOWN * 0.12),
                  cards[1].animate.move_to(PILE + RIGHT * 0.04), run_time=2.90, rate_func=linear)
        new = contribution(xy(-4.04, -0.56))
        self.at("people tend to put", lead=0.28)
        self.play(FadeIn(new, shift=RIGHT * 0.24), run_time=0.56)
        self.play(new.animate.move_to(xy(-2.47, -0.55)), run_time=1.40)
        self.at("their work disappears", lead=0.38)
        self.play(new.animate.move_to(xy(-4.19, -0.55)), run_time=2.23)
        self.at("social loafing", lead=0.45)
        label = caption("Social loafing", 37, TEXT, y=-2.96).set_x(0)
        self.play(FadeIn(label, shift=UP * 0.12), run_time=0.95)
        self.at("it tends to shrink", lead=0.17)
        tagged_ari, tagged_sam = NAMED_WORK
        self.play(FadeOut(label), FadeOut(cards[0]), cards[1].animate.move_to(tagged_sam),
                  new.animate.move_to(xy(-2.44, tagged_ari[1])), run_time=1.07)
        ari, sam = name_tag("Ari", new.get_center()), name_tag("Sam", tagged_sam)
        self.at("identify each person's work", lead=0.67)
        self.play(FadeIn(ari), FadeIn(sam), run_time=0.45)
        self.play(VGroup(new, ari).animate.move_to(tagged_ari), run_time=1.48)
        self.finish()


class S08GroupIdentity(SpokenScene):
    def construct(self):
        collection = tray()
        student = pawn(TEAL, CONTRIBUTORS[0], -PI / 2)
        peer = pawn(GOLD, CONTRIBUTORS[1], PI / 2)
        papers = VGroup(*(contribution(p) for p in NAMED_WORK))
        names = VGroup(*(name_tag(n, p) for n, p in zip(("Ari", "Sam"), NAMED_WORK)))
        self.add(tabletop(), collection, student, peer, papers, names)
        self.at("anonymity can also", lead=0)
        self.play(FadeOut(names), run_time=0.50)
        base = shared_base()
        self.at("a shared identity", lead=1.23)
        shared_student = pawn(TEAL, xy(-1.05, -0.25), -PI / 2, strong_outline=True)
        shared_peer = pawn(GOLD, xy(1.65, -0.25), PI / 2, strong_outline=True)
        self.play(ReplacementTransform(collection, base), FadeOut(papers, shift=DOWN * 0.65),
                  Transform(student, shared_student), Transform(peer, shared_peer), run_time=2.62)
        self.at("shared expectations", lead=0.24)
        make_room = cue_card("Make room", xy(0.30, 2.24))
        self.play(FadeIn(make_room), run_time=0.68)
        self.at("called social norms", lead=0.32)
        norms = caption("Social norms", 35, TEXT, y=-2.93).set_x(0)
        self.play(FadeIn(norms, shift=UP * 0.13), run_time=0.70)
        self.at("how anonymity changes", lead=0.58)
        deindividuation = caption("Deindividuation", 38, TEXT, y=-2.93).set_x(0)
        self.play(swap(norms, deindividuation, run_time=0.78), FadeOut(make_room, run_time=0.45))
        self.at("changes people in groups", lead=0.18)
        student_angle, peer_angle = -PI / 2 - 0.73, PI / 2 + 0.73
        self.play(student.animate.rotate(-0.73), peer.animate.rotate(0.73), run_time=1.18)
        self.at("one account says", lead=0.37)
        model = tabletop_tag("One account")
        self.play(FadeOut(deindividuation), FadeIn(model), run_time=0.78)
        self.at("anonymity shifts attention", lead=0.36)
        anonymous_student = pawn(TEAL, student.get_center(), student_angle, anonymous=True)
        anonymous_peer = pawn(GOLD, peer.get_center(), peer_angle, anonymous=True)
        anonymity = caption("Anonymity", 35, TEXT, y=-2.93).set_x(0)
        self.play(Transform(student, anonymous_student), Transform(peer, anonymous_peer),
                  FadeIn(anonymity), run_time=0.70)
        self.at("the group and its norms", lead=0.45)
        self.play(base[1].animate.set_fill("#E1B95D"), student.animate.shift(RIGHT * 0.25),
                  peer.animate.shift(LEFT * 0.25), run_time=1.45)
        self.at("cooperation can follow", lead=1.10)
        self.play(FadeOut(anonymity), run_time=0.43)
        self.at("cooperation can follow", lead=0.50)
        arrival = pawn(GOLD, xy(0.30, -2.92), anonymous=True)
        self.play(student.animate.move_to(xy(-2.08, -0.25)),
                  peer.animate.move_to(xy(2.68, -0.25)), FadeIn(arrival), run_time=1.35)
        self.at("norms call for helping", lead=0.48)
        self.play(arrival.animate.move_to(xy(0.30, -0.25)), run_time=1.87)
        self.finish()


class S09Authority(SpokenScene):
    def construct(self):
        student = pawn(TEAL, xy(-2.08, -0.25), -PI / 2 - 0.73, anonymous=True)
        experimenter = pawn(GOLD, xy(2.68, -0.25), PI / 2 + 0.73, anonymous=True)
        arrival = pawn(GOLD, xy(0.30, -0.25), anonymous=True)
        solo_student, authority = participant_and_authority()
        base = shared_base(emphasized=True)
        model = tabletop_tag("One account")
        command = cue_card("Next switch", xy(0.75, 2.55))
        self.add(tabletop(), base, student, experimenter, arrival, model)
        self.at("an authority figure", lead=0)
        folded = folded_slate()
        self.play(FadeOut(base, shift=DOWN * 0.50), FadeOut(arrival, shift=DOWN * 0.62),
                  FadeIn(folded, shift=UP * 0.53), FadeOut(model),
                  Transform(student, solo_student), Transform(experimenter, authority),
                  run_time=1.72)
        self.at("a direct command", lead=0.58)
        self.play(FadeIn(command, shift=LEFT * 0.68), run_time=1.05)
        self.at("following a command", lead=1.06)
        panel = switch_panel()
        self.play(ReplacementTransform(folded, panel), run_time=1.03)
        self.at("command from someone", lead=0.28)
        obedience = caption("Obedience", 36, TEXT, y=-2.91).set_x(0)
        self.play(FadeIn(obedience), run_time=0.42)
        self.at("is obedience", lead=0.36)
        marker = switch_marker(0)
        self.play(FadeIn(marker), student.animate.move_to(PANEL_STUDENT), run_time=0.88)
        self.at("in stanley", lead=0.28)
        schematic = tabletop_tag("Schematic")
        self.play(swap(obedience, schematic, run_time=1.05))
        self.at("told to increase", lead=0.5)
        self.play(marker.animate.move_to(SWITCHES[1]), run_time=1.5, rate_func=linear)
        self.at("after wrong answers", lead=0.30)
        self.play(marker.animate.move_to(SWITCHES[2]), run_time=1.77, rate_func=linear)
        self.at("the learner", lead=0.45)
        learner, zero = learner_cards()
        self.play(FadeOut(schematic), FadeIn(learner, shift=RIGHT * 0.60), run_time=1.10)
        self.at("zero shocks", lead=0.40)
        self.play(FadeIn(zero, shift=UP * 0.10), run_time=0.83)
        self.finish()


class S10AuthorityEvidence(SpokenScene):
    def construct(self):
        student, experimenter = participant_and_authority()
        student.move_to(PANEL_STUDENT)
        panel, marker = switch_panel(), switch_marker(2)
        schematic = tabletop_tag("Schematic")
        self.add(tabletop(), student, experimenter, panel, marker, schematic)
        self.at("most of those men", lead=0)
        for index in (3, 4, 5):
            self.play(marker.animate.move_to(SWITCHES[index]), run_time=0.49)

        goals_track, goals_switches, goals_cap = comparison_track(xy(-3.00, -0.42))
        order_track, order_switches, order_cap = comparison_track(xy(3.00, -0.42))
        below = DOWN * 1.46
        other = pawn(TEAL, order_switches[0] + below)
        self.at("others stopped", lead=0.17)
        self.play(ReplacementTransform(panel, goals_track), FadeIn(order_track), FadeOut(marker),
                  FadeIn(goals_cap), FadeIn(order_cap), FadeIn(other),
                  Transform(student, pawn(TEAL, goals_switches[0] + below)), run_time=0.49)
        self.play(goals_cap.animate.move_to(goals_switches[1]),
                  order_cap.animate.move_to(order_switches[2]),
                  student.animate.move_to(goals_switches[1] + below),
                  other.animate.move_to(order_switches[2] + below), run_time=0.81)
        self.play(student.animate.rotate(PI / 4), other.animate.rotate(-PI / 4), run_time=0.42)

        self.at("later tests compared", lead=0)
        self.play(FadeOut(student), FadeOut(other), FadeOut(goals_cap), FadeOut(order_cap), run_time=0.65)
        self.at("the experimenter's prompts", lead=0.25)
        science = cue_card("Scientific goals", xy(-3.00, 1.00))
        bare = cue_card("Bare order", xy(3.00, 1.00))
        self.play(FadeIn(science), FadeIn(bare), run_time=0.76)
        goals_cap.move_to(goals_switches[0])
        order_cap.move_to(order_switches[0])
        self.at("appeals to scientific goals", lead=0.34)
        self.play(FadeIn(goals_cap), FadeIn(order_cap), run_time=0.55)
        self.at("predicted continuation", lead=0.18)
        self.play(goals_cap.animate.move_to(goals_switches[1]),
                  order_cap.animate.move_to(order_switches[1]), run_time=0.53)
        for index in (2, 3, 4):
            self.play(goals_cap.animate.move_to(goals_switches[index]), run_time=0.46)
        self.at("than bare orders", lead=0.10)
        self.play(Indicate(bare, color=PURPLE, scale_factor=1.05), run_time=0.75)
        self.at("the same authority", lead=0.15)
        sources = VGroup(
            Arrow(xy(3.42, 2.55), science.get_top() + UP * 0.20, color=PURPLE,
                  buff=0, stroke_width=4, tip_length=0.15),
            Arrow(xy(3.67, 2.20), bare.get_top() + UP * 0.20, color=PURPLE,
                  buff=0, stroke_width=4, tip_length=0.15),
        )
        self.play(Create(sources), run_time=1.14)
        self.at("different reasons to carry on", lead=0)
        slate = folded_slate()
        self.play(ReplacementTransform(VGroup(goals_track, order_track), slate),
                  FadeOut(goals_cap), FadeOut(order_cap), FadeOut(science), FadeOut(bare),
                  FadeOut(sources), FadeOut(schematic),
                  FadeIn(pawn(TEAL, STUDENT, -PI / 2)), run_time=1.30)
        self.finish()


class S11Return(SpokenScene):
    def construct(self):
        student, experimenter = participant_and_authority()
        slate = folded_slate()
        archive = plate(8.42, 3.65, xy(0.30, -0.25))
        heading = T("Stanford mock prison", 40, INK, weight=BOLD).move_to(xy(0.30, 0.45))
        rule = Line(xy(-2.88, -0.02), xy(3.48, -0.02), color=PAPER_EDGE, stroke_width=2)
        lines = VGroup(*[
            Line(xy(-2.88, y), xy(end, y), color="#A7ADB3", stroke_width=3)
            for y, end in ((-0.48, 3.14), (-0.84, 2.77), (-1.20, 1.64))
        ])
        self.add(tabletop(), student, experimenter, slate)
        self.at("records from", lead=0)
        self.play(ReplacementTransform(slate, archive), run_time=0.97)
        self.play(FadeIn(heading), Create(rule), Create(lines), run_time=0.85)
        self.at("staff urging guards", lead=0.38)
        instruction = cue_card("Create a tough atmosphere", xy(0.43, 2.53))
        self.play(FadeIn(instruction, shift=LEFT * 0.30), run_time=0.68)
        self.play(instruction.animate.move_to(xy(-2.10, 2.53)), run_time=2.25)
        self.at("at ash's table", lead=0.77)
        board, _, _, _, peers = asch_table()
        self.play(FadeOut(VGroup(archive, heading, rule, lines), shift=DOWN * 0.80),
                  FadeOut(instruction, shift=UP * 0.30), FadeOut(experimenter), run_time=0.77)
        self.play(FadeIn(board, shift=UP * 0.46), FadeIn(peers, shift=DOWN * 0.41), run_time=1.24)
        self.at("hearing everyone agree", lead=0.71)
        shared = answer(GOLD, SHARED_LOOSE)
        held = answer(TEAL, LOOSE_ANSWER)
        self.play(FadeIn(shared), FadeIn(held), run_time=0.56)
        self.play(shared.animate.move_to(SHARED_WRONG), run_time=1.57)
        self.at("getting along", lead=0.22)
        self.play(held.animate.move_to(WRONG), run_time=2.85, rate_func=linear)
        self.finish()


class S12End(EndCard):
    LINE = "Different social cues can pull behavior in different directions."
