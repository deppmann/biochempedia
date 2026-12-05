"""How We Read People, staged with paper portraits on a single meeting table."""

from bp_parts import *
from bp_style import EndCard

# COLOR MAP: white — observed behavior; amber — trait or group label;
# blue — situation and policy; magenta — feeling; teal — treatment.
AMBER = GOLD
MAGENTA = "#F292C7"
TABLE = "#293A40"
EDGE = "#52666A"
CARD = "#CDD0C6"
CARD_EDGE = "#A3ADA7"
INK = "#193035"

LEFT_SEAT = (-4.22, -0.03, 0)
RIGHT_SEAT = (4.22, -0.03, 0)
LEFT_BADGE = (-4.22, -1.94, 0)
RIGHT_BADGE = (4.22, -1.94, 0)
LEFT_CATEGORY = (-4.22, -1.77, 0)
RIGHT_CATEGORY = (4.22, -1.77, 0)
REPLY_AT = (0.05, 0.22, 0)
LAUGH_AT = (0.03, 0.21, 0)
SIGN_AT = (-0.57, 2.15, 0)
CUP_AT = (-0.68, -1.92, 0)
REACTION_AT = (3.93, 0.20, 0)
HIDDEN_PHONE = (-5.38, 1.22, 0)
OPEN_PHONE = (0.80, 1.92, 0)
VIEW_SEAT = (-3.10, -0.01, 0)
VIEW_BADGE = (-3.10, -2.07, 0)
FOCUS_SEAT = (-4.02, 0.05, 0)
FOCUS_BADGE = (-4.02, -1.94, 0)
QUESTION = "How does it come across?"


def p(x, y):
    return np.array([x, y, 0.0])


def solid(w, h, color, radius=0.16, edge=None, stroke=2):
    """An opaque cut-paper shape with an optional printed edge."""
    return RoundedRectangle(
        width=w, height=h, corner_radius=radius, fill_color=color, fill_opacity=1,
        stroke_color=edge or color, stroke_width=stroke if edge else 0,
    )


def cutout(start, curves, color):
    shape = VMobject()
    shape.start_new_path(p(*start))
    for a, b, c in curves:
        shape.add_cubic_bezier_curve_to(p(*a), p(*b), p(*c))
    return shape.close_path().set_fill(color, 1).set_stroke(width=0)


def paper_polygon(coords, color):
    return Polygon(*(p(*xy) for xy in coords), fill_color=color, fill_opacity=1, stroke_width=0)


def tabletop():
    base = solid(13.18, 7.12, "#1C272D", 0.68).shift(DOWN * 0.10)
    top = solid(13.18, 6.98, TABLE, 0.68, EDGE, 1.6).shift(UP * 0.03)
    seam = Line(p(-5.83, -3.28), p(5.83, -3.28), color="#43585D", stroke_width=1.5)
    return VGroup(base, top, seam).set_z_index(-5)


def portrait(person, seat, scale=1, lowered=False, back=False):
    """The same paper portrait can turn, be seen from another seat, or show its back."""
    sheet = solid(3.48, 4.82, CARD, 0.23, CARD_EDGE)
    shadow = solid(3.51, 4.85, "#142026", 0.24).shift(DOWN * 0.085)
    if back:
        face = solid(3.04, 3.44, "#91A6A8", 0.15, "#687D83").shift(UP * 0.46)
        label = T("Anonymous\ncode", 36, INK, weight=BOLD, line_spacing=0.9).shift(UP * 0.52)
        return VGroup(shadow, sheet, face, label).scale(scale).move_to(seat)

    jacket, shirt, skin, shade, hair, plate = {
        "classmate": ("#2F5554", "#A7BFB0", "#E0A47F", "#B87761", "#2D2528", "#768D88"),
        "observer": ("#454461", "#B4AEC2", "#9D624B", "#754539", "#262732", "#838396"),
        "elder": ("#37555D", "#BFC5C3", "#B47C61", "#905C4B", "#58565C", "#859496"),
    }[person]
    field = solid(3.04, 3.44, plate, 0.15).move_to(p(0, 0.46))
    shoulders = cutout((-1.39, -1.22), [
        ((-1.43, -0.57), (-1.02, -0.24), (-0.46, -0.16)),
        ((-0.15, -0.08), (0.30, -0.09), (0.57, -0.19)),
        ((1.06, -0.30), (1.39, -0.57), (1.40, -1.22)),
        ((0.52, -1.22), (-0.52, -1.22), (-1.39, -1.22)),
    ], jacket)
    lapel = paper_polygon([(-0.54, -0.16), (0.47, -0.15), (0.22, -0.71), (-0.04, -0.96)], shirt)
    neck = solid(0.62, 0.68, shade, 0.11).move_to(p(0.0, 0.05))
    coiffure = cutout((-0.84, 0.57), [
        ((-1.03, 1.10), (-0.80, 1.73), (-0.27, 1.88)),
        ((0.33, 2.12), (0.91, 1.82), (0.90, 1.27)),
        ((1.06, 0.87), (0.78, 0.39), (0.49, 0.25)),
        ((0.16, 0.10), (-0.65, 0.08), (-0.84, 0.57)),
    ], hair)
    ear = Ellipse(width=0.34, height=0.41, fill_color=shade, fill_opacity=1, stroke_width=0).move_to(p(-0.62, 0.73))
    face = cutout((-0.62, 1.25), [
        ((-0.38, 1.36), (-0.10, 1.42), (0.15, 1.67)),
        ((0.49, 1.63), (0.62, 1.32), (0.66, 1.05)),
        ((0.72, 0.82), (0.89, 0.71), (0.74, 0.65)),
        ((0.64, 0.61), (0.64, 0.36), (0.45, 0.25)),
        ((0.10, 0.04), (-0.37, 0.23), (-0.55, 0.52)),
        ((-0.61, 0.68), (-0.65, 0.96), (-0.62, 1.25)),
    ], skin)
    if lowered:
        eyes = VGroup(
            Line(p(-0.18, 0.99), p(0.02, 0.93), color=hair, stroke_width=4),
            Line(p(0.45, 0.95), p(0.59, 0.89), color=hair, stroke_width=4),
        )
    else:
        eyes = VGroup(Dot(p(-0.07, 1.00), radius=0.053, color=hair),
                      Dot(p(0.51, 1.00), radius=0.047, color=hair))
    mouth = ArcBetweenPoints(p(0.15, 0.52), p(0.46, 0.50), angle=0.34, color=shade, stroke_width=3)
    art = VGroup(field, shoulders, lapel, neck, coiffure, ear, face, eyes, mouth)
    if person == "observer":
        art.flip(UP, about_point=ORIGIN)
    if lowered:
        features = VGroup(coiffure, ear, face, eyes, mouth)
        features.rotate(-0.15, about_point=p(0, 0.25))
    return VGroup(shadow, sheet, art).scale(scale).move_to(seat)


def badge(text, at, color=AMBER, size=34):
    tag = boxed_label(text, color, size=size, pad=0.27, min_size=28)
    backing = {AMBER: AMBER, MAGENTA: "#3A2536", TEAL: TEAL, TEXT: "#253638"}
    tag.box.set_fill(backing[color], opacity=1)
    if color in (AMBER, TEAL):
        tag.label.set_color("#2B2317" if color == AMBER else INK)
    return tag.move_to(at)


def card(text, at, color=BLUE, size=34):
    """A reusable card with a fixed shell, so changing a sign keeps its exact footprint."""
    shell_color = "#16333D" if color == BLUE else "#3B3120"
    shell = solid(3.24, 1.20, shell_color, 0.15, color, 2.6).move_to(at)
    label = fit_text(text, max_w=2.80, size=size, min_size=28, color=color, weight=BOLD,
                     max_lines=2).move_to(shell)
    return VGroup(shell, label)


def flip_sign(scene, sign, text, run_time=1.2):
    """Fold a venue or norm sign edge-on, then open its other face in place."""
    face, old = sign
    new = card(text, face.get_center())[1]
    full_width = face.width
    scene.play(Succession(FadeOut(old), face.animate.stretch_to_fit_width(0.14).build()),
               run_time=run_time / 2)
    scene.play(Succession(face.animate.stretch_to_fit_width(full_width).build(), FadeIn(new)),
               run_time=run_time / 2)
    return VGroup(face, new)


def phone(at, news=False):
    body = solid(2.52, 1.82, "#152932", 0.20, BLUE, 3).move_to(at)
    screen = solid(2.10, 1.45, "#204553", 0.12).move_to(body)
    button = Dot(body.get_center() + RIGHT * 1.15, radius=0.042, color=BLUE)
    result = VGroup(body, VGroup(screen, button))
    if news:
        result.add(phone_news(result))
    return result


def phone_news(handset):
    return T("Bad\nfamily\nnews", 28, TEXT, weight=BOLD, line_spacing=0.55).move_to(handset[1][0])


def reply(at=REPLY_AT):
    return paper_polygon([
        (-1.56, 0.02), (-0.96, 0.19), (-1.13, 0.62), (-0.43, 0.46),
        (-0.24, 0.84), (0.20, 0.48), (1.00, 0.69), (0.90, 0.29),
        (1.43, 0.05), (0.91, -0.24), (1.01, -0.56), (0.33, -0.44),
        (-0.03, -0.76), (-0.31, -0.43), (-0.97, -0.56), (-0.87, -0.19),
    ], TEXT).move_to(at)


def laugh():
    bubble = cutout((-1.40, -0.12), [
        ((-1.02, 0.00), (-0.96, 0.13), (-0.93, 0.33)),
        ((-0.86, 0.73), (-0.52, 0.90), (-0.20, 0.73)),
        ((0.22, 1.05), (0.64, 0.78), (0.69, 0.57)),
        ((1.15, 0.58), (1.43, 0.23), (1.33, -0.09)),
        ((1.21, -0.52), (0.84, -0.66), (0.56, -0.53)),
        ((0.19, -0.83), (-0.38, -0.79), (-0.57, -0.53)),
        ((-0.89, -0.51), (-1.03, -0.39), (-1.40, -0.12)),
    ], TEXT)
    sound = VGroup(*[
        ArcBetweenPoints(p(x, -0.18), p(x, 0.32), angle=0.8, color="#45565A", stroke_width=3.4)
        for x in (-0.43, -0.04, 0.35)
    ])
    return VGroup(bubble, sound).move_to(LAUGH_AT)


def cup():
    handle = Ellipse(width=0.85, height=0.46, color=TEXT, stroke_width=4).move_to(p(0.74, 0.0))
    saucer = Circle(radius=0.83, fill_color="#758782", fill_opacity=1, stroke_width=0)
    rim = Circle(radius=0.65, color=TEXT, fill_color="#D6DCD1", fill_opacity=1, stroke_width=3)
    coffee = Circle(radius=0.48, color="#A78266", fill_color="#695046", fill_opacity=1, stroke_width=2)
    return VGroup(saucer, handle, rim, coffee).move_to(CUP_AT)


def clock(at):
    face = Circle(radius=0.94, color=TEXT, fill_color="#203039", fill_opacity=1, stroke_width=4)
    tick = Line(UP * 0.71, UP * 0.82, stroke_width=3.4, color=TEXT)
    ticks = VGroup(*(tick.copy().rotate(i * TAU / 12, about_point=ORIGIN) for i in range(12)))
    hand = Line(ORIGIN, UP * 0.69, color=TEXT, stroke_width=5)
    hour = Line(ORIGIN, p(-0.39, -0.12), color=TEXT, stroke_width=5)
    hub = Dot(radius=0.063, color=TEXT)
    return VGroup(face, ticks, hour, hand, hub).move_to(at)


def question():
    prompt = question_card(QUESTION, color=INK, size=37, max_w=3.82).move_to(REACTION_AT)
    backing = solid(4.43, 1.78, "#DEE4D8", 0.21, "#A8B7AB").move_to(REACTION_AT)
    return VGroup(backing, prompt)


def meeting(opening_tag=False):
    handset = phone(ORIGIN).scale(0.72).rotate(-0.20).move_to(HIDDEN_PHONE)
    speaker = portrait("classmate", LEFT_SEAT)
    observer = portrait("observer", RIGHT_SEAT)
    speech = reply()
    rudely = badge("Rude?", (1.16, -1.48, 0), size=39)
    if opening_tag:
        rudely.move_to((-1.31, -1.72, 0)).rotate(0.10)
    return handset, speaker, observer, speech, rudely


def causes_world():
    handset = phone(OPEN_PHONE, news=True)
    speaker = portrait("classmate", LEFT_SEAT)
    speech = reply((0.05, -0.40, 0))
    trait = badge("Rude?", LEFT_BADGE, size=39)
    connector = Arrow(p(0.80, 0.92), p(0.50, 0.42), color=BLUE, buff=0,
                      stroke_width=3.8, max_tip_length_to_length_ratio=0.30)
    return handset, speaker, speech, trait, connector


def observer_view():
    handset = phone(ORIGIN).scale(0.78).rotate(-0.14).move_to(p(-4.62, 1.06))
    speaker = portrait("classmate", VIEW_SEAT, 1.10)
    speech = reply((1.05, -0.05, 0))
    trait = badge("Rude?", VIEW_BADGE, size=39)
    return handset, speaker, speech, trait


def venue_world(name):
    return portrait("classmate", LEFT_SEAT), cup(), card(name, SIGN_AT), laugh()


def judgment_world():
    speaker, _, sign, chuckle = venue_world("Hospital\nwaiting room")
    sign.shift(RIGHT * 0.72)
    trait = badge("Group label", (3.66, 0.02, 0))
    return speaker, sign, chuckle, trait


def culture_world():
    speaker = portrait("classmate", LEFT_SEAT)
    sign = card("Independence", SIGN_AT)
    trait = badge("Trait", (3.51, 0.02, 0))
    return speaker, sign, trait


def other_norm():
    return card("Independence", (3.40, 2.15, 0))


def range_cards():
    placements = ((0.35, 0.59, 0.36, AMBER), (1.51, 0.38, -0.18, BLUE),
                  (2.95, 0.39, 0.23, AMBER), (4.05, 0.57, -0.33, BLUE))
    return VGroup(*[
        solid(2.00, 1.33, "#3B3120" if color == AMBER else "#16333D",
              0.15, color, 2.9).rotate(tilt).move_to(p(x, y))
        for x, y, tilt, color in placements
    ])


def norm_world():
    speaker = portrait("classmate", LEFT_SEAT, lowered=True)
    elder = portrait("elder", RIGHT_SEAT, scale=1.08)
    name = badge("Elder", RIGHT_BADGE, TEXT)
    respect = card("Learned respect", (0.0, 0.31, 0))
    return speaker, elder, name, respect


def category_world(back=False):
    left = portrait("classmate", LEFT_SEAT, back=back)
    right = portrait("observer", RIGHT_SEAT, back=back)
    own = badge("Own group", LEFT_CATEGORY).set_z_index(1)
    other = badge("Other group", RIGHT_CATEGORY).set_z_index(1)
    return left, right, own, other


def blank_badge(at):
    return solid(1.84, 0.64, "#3B3120", 0.14, AMBER, 2.5).move_to(at)


def viewer_group():
    return badge("Own group", (0.0, -2.45, 0), size=32)


def points():
    return badge("Points", (-1.42, -1.36, 0), TEAL, 32)


def schematic():
    return scope_tag("Schematic", size=28, color=TEXT).shift(LEFT * 0.63 + UP * 0.31)


def belief_world():
    subject = portrait("classmate", FOCUS_SEAT, scale=1.08)
    observer = portrait("observer", RIGHT_SEAT)
    group = badge("Own group", FOCUS_BADGE).set_z_index(1)
    return subject, observer, group


def thought(observer):
    shell = solid(3.32, 1.31, AMBER, 0.34, AMBER, 2.7).move_to(p(0.02, -0.39))
    belief = T("Stereotype", 37, "#2B2317", weight=BOLD).move_to(shell)
    tip = observer[1].get_left() + UP * 0.57
    leader = Polygon(p(1.55, -0.29), tip, p(1.55, -0.66),
                     fill_color=AMBER, fill_opacity=1, stroke_width=0)
    return VGroup(shell, belief), leader, tip


def expression():
    panel = Circle(radius=1.03, color=MAGENTA, fill_color="#3A2536", fill_opacity=1,
                   stroke_width=3.4).move_to(p(4.22, 0.91))
    features = VGroup(
        Line(p(3.63, 1.28), p(3.97, 1.14), color=MAGENTA, stroke_width=5),
        Line(p(4.46, 1.14), p(4.81, 1.28), color=MAGENTA, stroke_width=5),
        Dot(p(3.89, 1.00), radius=0.068, color=MAGENTA),
        Dot(p(4.54, 1.00), radius=0.068, color=MAGENTA),
        ArcBetweenPoints(p(3.88, 0.50), p(4.55, 0.50), angle=-0.83, color=MAGENTA, stroke_width=5),
    )
    return panel, features


def seal():
    pos = p(-4.02, -1.78)
    shell = RegularPolygon(n=12, radius=0.64, color=AMBER, stroke_width=3,
                           fill_color="#3B3120", fill_opacity=1).stretch(1.49, 0).move_to(pos)
    creases = VGroup(
        Line(pos + p(-0.43, 0.39), pos + p(-0.22, 0.48), color=AMBER, stroke_width=2),
        Line(pos + p(0.26, -0.48), pos + p(0.45, -0.34), color=AMBER, stroke_width=2),
    )
    return VGroup(shell, creases)


def gate(observer):
    arm = solid(3.24, 1.14, "#245759", 0.14, TEAL, 3).move_to(p(-0.08, -0.78))
    portrait_edge = observer[1].get_left()
    treatment = Arrow(arm.get_right() + RIGHT * 0.12, p(portrait_edge[0], arm.get_y()),
                      buff=0, color=TEAL, stroke_width=4)
    return arm, treatment


def gate_label(text, arm):
    return fit_text(text, size=34, min_size=28, max_w=2.86, color=TEXT,
                    max_lines=2, weight=BOLD).move_to(arm)


def policy_path(observer):
    policy = card("Policy", (-0.08, 1.68, 0))
    end = observer[1].get_left() + UP * 0.74
    arrow = Arrow(policy.get_right() + p(0.12, -0.04), end,
                  buff=0, color=BLUE, stroke_width=4)
    return policy, arrow


class S00Hook(SpokenScene):
    def construct(self):
        handset, speaker, observer, speech, trait = meeting()
        target = meeting(opening_tag=True)[-1]
        self.add(tabletop(), handset, speaker, observer)
        self.at("why call")
        self.play(GrowFromPoint(speech, p(-2.32, 0.22)), run_time=1.18)
        self.at("classmate rude", lead=0.02)
        self.play(FadeIn(trait, shift=LEFT * 0.40), run_time=0.66)
        self.at("one sharp reply", lead=0.27)
        self.play(ApplyMethod(speech.scale, 1.23, rate_func=there_and_back),
                  trait.animate.move_to(p(-0.52, -1.58)).rotate(0.13), run_time=1.10)
        self.at("word comes to mind", lead=0.31)
        self.play(Transform(trait, target, path_arc=-0.18), run_time=1.37)
        self.at("what happened earlier")
        self.play(handset.animate.shift(LEFT * 0.13), run_time=0.9)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Social Cognition, Attribution, Stereotypes and Prejudice"
    TITLE = "How We Read People"

    def construct(self):
        handset, speaker, observer, speech, trait = meeting(opening_tag=True)
        handset.shift(LEFT * 0.13)
        title = T(self.TITLE, size=47, font=TITLE_FONT).move_to(p(-0.22, 2.97))
        self.add(tabletop(), handset, speaker, observer, speech, trait)
        self.play(ShrinkToCenter(speech), FadeIn(title, shift=UP * 0.16), run_time=0.63)
        self.play(ApplyMethod(trait.scale, 1.11, rate_func=there_and_back), run_time=0.47)
        self.play(FadeOut(title, shift=UP * 0.22), trait.animate.rotate(-0.10), run_time=0.87)


class S02Causes(SpokenScene):
    def construct(self):
        handset, speaker, observer, speech, trait = meeting(opening_tag=True)
        handset.shift(LEFT * 0.13)
        trait.rotate(-0.10)
        target_phone, _, target_reply, _, connector = causes_world()
        attribution = T("Attribution", 42, TEXT).move_to(p(0.03, 2.87))
        dispositional = T("Dispositional attribution", 37, AMBER).move_to(p(0.44, 2.87))
        situational = T("Situational attribution", 37, BLUE).move_to(p(3.82, -1.59))
        self.add(tabletop(), handset, speaker, observer, trait)
        self.at("that quick guess")
        self.play(GrowFromPoint(speech, p(-2.36, 0.22)), run_time=0.90)
        self.at("is an attribution")
        self.play(FadeIn(attribution), run_time=0.64)
        self.at("a dispositional attribution", lead=0.50)
        self.play(trait.animate.move_to(LEFT_BADGE), run_time=0.75)
        self.play(swap(attribution, dispositional, run_time=0.7))
        self.at("something about the person")
        self.play(FadeOut(observer, shift=RIGHT * 0.31), Transform(speech, target_reply), run_time=1.38)
        self.at("a situational attribution", lead=0.45)
        self.play(FadeOut(dispositional), run_time=0.40)
        handset.set_z_index(1)
        self.play(Transform(handset, VGroup(*target_phone[:2]).set_z_index(1)), run_time=1.25)
        self.play(FadeIn(situational, shift=UP * 0.10), run_time=0.62)
        self.at("like the bad family", lead=0.40)
        news = phone_news(handset).set_z_index(2)
        self.play(FadeIn(news), run_time=0.74)
        self.at("classmate's phone")
        self.play(GrowArrow(connector), run_time=0.98)
        self.finish()


class S03Sightline(NarratedScene):
    def construct(self):
        handset, speaker, speech, trait, connector = causes_world()
        target_phone, target_speaker, target_reply, target_trait = observer_view()
        situational = T("Situational attribution", 37, BLUE).move_to(p(3.82, -1.59))
        shell = VGroup(*handset[:2])
        self.add(tabletop(), speaker, shell, handset[2], speech, trait, connector, situational)
        self.play(FadeOut(situational), FadeOut(connector), FadeOut(handset[2]), run_time=0.80)
        self.bring_to_back(shell)
        self.play(Transform(shell, target_phone, path_arc=-0.38),
                  Transform(speaker, target_speaker, path_arc=-0.16),
                  trait.animate.move_to(target_trait), Transform(speech, target_reply), run_time=2.42)
        line = Line(p(-1.10, -0.05), p(-0.62, -0.05), color=TEXT, stroke_width=3.5)
        self.play(Create(line), run_time=0.76)
        self.play(FadeOut(line), run_time=0.47)
        self.finish()


class S04AttributionError(SpokenScene):
    def construct(self):
        handset, speaker, speech, trait = observer_view()
        name = fit_text("Fundamental\nattribution error", max_w=4.35, size=39,
                        min_size=29, color=AMBER, weight=BOLD, line_spacing=0.9).move_to(p(2.58, 0.32))
        self.add(tabletop(), handset, speaker, speech, trait)
        self.at("hear the reply")
        self.play(speech.animate.scale(1.21), run_time=1.29)
        self.at("news stays out")
        self.play(handset.animate.shift(RIGHT * 0.29), run_time=1.22)
        self.at("that imbalance")
        self.play(FadeOut(speech, target_position=p(-1.90, -1.03), scale=0.12),
                  trait.animate.scale(1.40).move_to(p(-2.97, -1.87)), run_time=2.48)
        self.at("someone else's behavior")
        self.play(trait.animate.move_to(p(1.73, -0.42)), run_time=1.53)
        self.at("the fundamental attribution", lead=0.37)
        self.play(swap(trait, name, run_time=0.92))
        self.at("attribution error", lead=0)
        self.play(Transform(speaker, portrait("classmate", LEFT_SEAT)),
                  FadeOut(handset), run_time=1.42)
        self.finish()


class S05Self(SpokenScene):
    def construct(self):
        speaker = portrait("classmate", LEFT_SEAT)
        observer = portrait("observer", RIGHT_SEAT)
        former = T("Fundamental\nattribution error", 39, AMBER,
                   weight=BOLD, line_spacing=0.9).move_to(p(2.58, 0.32))
        punctual = badge("Punctual", RIGHT_BADGE, size=38)
        schema = badge("Self-schema", (0.30, -1.68, 0), size=36).set_z_index(1)
        timepiece = clock(p(-0.83, 0.87))
        self.add(tabletop(), speaker, former)
        self.at("what you notice")
        self.play(FadeOut(former), speaker.animate.stretch(0.23, 1).shift(DOWN * 1.99),
                  FadeIn(observer, shift=LEFT * 0.26), run_time=1.68)
        self.at("matters to you")
        self.play(FadeOut(speaker), GrowFromCenter(timepiece), run_time=1.16)
        self.at("if punctuality matters")
        self.play(FadeIn(punctual, shift=LEFT * 0.54), run_time=1.24)
        self.at("even a short delay", lead=0.40)
        self.play(Rotate(timepiece[3], angle=-0.51, about_point=timepiece[0].get_center()), run_time=1.37)
        self.at("delay stands out", lead=0.03)
        self.play(timepiece.animate.move_to(p(0.95, 0.65)), run_time=1.27)
        self.at("your self", lead=0.52)
        self.play(swap(punctual, schema, run_time=0.92))
        self.at("traits central to you")
        self.play(schema.animate.move_to(RIGHT_BADGE), run_time=1.24)
        self.finish()


class S06ChangeSetting(NarratedScene):
    def construct(self):
        speaker, drink, sign, chuckle = venue_world("Café")
        observer = portrait("observer", RIGHT_SEAT)
        schema = badge("Self-schema", RIGHT_BADGE, size=36)
        timepiece = clock(p(0.95, 0.65))
        timepiece[3].rotate(-0.51, about_point=timepiece[0].get_center())
        self.add(tabletop(), timepiece, observer, schema)
        self.play(ReplacementTransform(timepiece, drink), FadeOut(schema), run_time=1.47)
        self.play(FadeOut(observer, shift=RIGHT * 0.3), FadeIn(speaker, shift=UP * 0.37), run_time=1.10)
        self.play(GrowFromEdge(sign, DOWN), run_time=1.11)
        self.play(GrowFromPoint(chuckle, p(-2.35, 0.25)), run_time=1.24)
        self.finish()


class S07Predict(SpokenScene):
    def construct(self):
        speaker, drink, sign, chuckle = venue_world("Café")
        self.add(tabletop(), speaker, drink, sign, chuckle)
        self.at("picture a loud laugh")
        self.play(ApplyMethod(chuckle.scale, 1.12, rate_func=there_and_back), run_time=1.39)
        self.at("now imagine the same", lead=0.71)
        self.play(FadeOut(drink, shift=DOWN * 0.17), run_time=0.27)
        sign = flip_sign(self, sign, "Hospital\nwaiting room", run_time=1.12)
        self.at("same laugh in", lead=0.16)
        self.play(ApplyMethod(chuckle.scale, 1.12, rate_func=there_and_back), run_time=1.39)
        self.at("how might it come", lead=0.14)
        prompt = question().shift(DOWN * 1.22)
        self.play(FadeIn(prompt), run_time=0.57)
        self.play(prompt.animate(rate_func=linear).shift(UP * 1.22), run_time=1.85)
        self.finish()


class S08PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        speaker, _, sign, chuckle = venue_world("Hospital\nwaiting room")
        self.add(tabletop(), speaker, sign, chuckle, question())
        self.wait(float(os.environ["KX_DURATION"]))


class S09Reveal(SpokenScene):
    def construct(self):
        speaker, drink, sign, chuckle = venue_world("Hospital\nwaiting room")
        prompt = question()
        warm = badge("May feel warm", REACTION_AT, MAGENTA, 34)
        insensitive = badge("May seem\ninsensitive", REACTION_AT, MAGENTA, 34)
        trait = badge("Group label", (3.66, 0.02, 0))
        self.add(tabletop(), speaker, sign, chuckle, prompt)
        self.at("at the cafe")
        self.play(FadeOut(prompt, shift=DOWN * 0.55), FadeIn(drink), run_time=0.36)
        sign = flip_sign(self, sign, "Café", run_time=0.82)
        self.at("may feel warm", lead=0.27)
        self.play(FadeIn(warm, shift=RIGHT * 0.53), run_time=0.80)
        self.at("in the waiting room", lead=0.38)
        self.play(FadeOut(warm), FadeOut(drink, shift=DOWN * 0.19), run_time=0.34)
        sign = flip_sign(self, sign, "Hospital\nwaiting room", run_time=1.17)
        self.at("may seem insensitive", lead=0.22)
        self.play(FadeIn(insensitive, shift=RIGHT * 0.53), run_time=0.80)
        self.at("what you notice")
        self.play(FadeOut(insensitive), run_time=0.72)
        self.at("their situations")
        self.play(sign.animate.shift(RIGHT * 0.72), run_time=1.04)
        self.at("their group labels")
        self.play(FadeIn(trait, shift=LEFT * 0.39), run_time=1.03)
        self.at("how you judge")
        self.play(ApplyMethod(trait[0].scale, 1.06, rate_func=there_and_back), run_time=1.07)
        self.finish()


class S09bSettingToNorm(NarratedScene):
    def construct(self):
        speaker, sign, chuckle, trait = judgment_world()
        next_trait = culture_world()[-1]
        self.add(tabletop(), speaker, sign, chuckle, trait)
        self.play(FadeOut(chuckle, shift=DOWN * 0.22), run_time=1.12)
        self.play(sign.animate.move_to(SIGN_AT), run_time=1.17)
        self.play(swap(trait, next_trait, run_time=1.05))
        flip_sign(self, sign, "Independence", run_time=1.73)
        self.finish()


class S10Culture(SpokenScene):
    def construct(self):
        speaker, sign, carried_trait = culture_world()
        trait = card("Trait", (0.05, -0.13, 0), AMBER, size=36)
        situation = card("Situation", (3.94, -0.13, 0), size=36)
        emphasized, secondary = 1.50, 0.80
        average = T("On average", 32, TEXT).move_to(p(3.40, 2.24))
        fan = range_cards()
        self.add(tabletop(), speaker, sign, carried_trait)
        self.at("culture also shapes")
        self.play(ReplacementTransform(carried_trait, trait), run_time=0.89)
        self.play(FadeIn(situation, shift=UP * 0.24), run_time=0.55)
        self.at("studies find more")
        self.play(trait.animate.scale(emphasized), situation.animate.scale(secondary),
                  FadeIn(average), run_time=1.75)
        self.at("where group duties", lead=0.68)
        sign = flip_sign(self, sign, "Group duties", run_time=1.42)
        self.at("people weigh situations", lead=0.26)
        self.play(trait.animate.scale(secondary / emphasized),
                  situation.animate.scale(emphasized / secondary), run_time=1.58)
        self.at("individuals vary widely")
        self.play(FadeOut(VGroup(trait, situation, average)), run_time=0.59)
        self.play(LaggedStart(*(FadeIn(piece, shift=RIGHT * 0.62) for piece in fan), lag_ratio=0.22),
                  run_time=1.73)
        self.at("both kinds of cultures")
        self.play(FadeIn(other_norm(), shift=LEFT * 0.28), FadeIn(schematic()), run_time=0.76)
        self.finish()


class S10bReadTheNorm(SpokenScene):
    def construct(self):
        speaker = portrait("classmate", LEFT_SEAT)
        sign = card("Group duties", SIGN_AT)
        fan = range_cards()
        scope = schematic()
        independence = other_norm()
        target, elder, name, respect = norm_world()
        cold = badge("Cold?", (0.61, 0.31, 0), size=39)
        ethnocentrism = T("Ethnocentrism", 37, AMBER, weight=BOLD).move_to(p(0.31, 1.58))
        relativism = T("Cultural relativism", 37, BLUE, weight=BOLD).move_to(p(-0.08, 1.58))
        self.add(tabletop(), speaker, sign, fan, scope, independence)
        self.at("the same gesture")
        self.play(FadeOut(VGroup(sign, fan, scope, independence)), run_time=0.62)
        self.play(Transform(speaker, target), FadeIn(elder, shift=LEFT * 0.3), run_time=1.46)
        self.at("different things across")
        self.play(FadeIn(name), run_time=0.78)
        self.at("judging a custom")
        self.play(FadeIn(cold, shift=LEFT * 1.16), run_time=1.62)
        self.at("norms is ethnocentrism")
        self.play(FadeIn(ethnocentrism), run_time=1.17)
        self.at("reading it in", lead=0.45)
        self.play(FadeOut(VGroup(cold, ethnocentrism), shift=RIGHT * 0.20), run_time=0.47)
        self.play(GrowFromEdge(respect, LEFT), run_time=1.07)
        self.at("is cultural relativism")
        self.play(FadeIn(relativism), run_time=1.21)
        self.finish()


class S11Sort(NarratedScene):
    def construct(self):
        speaker, elder, name, respect = norm_world()
        left, right, _, _ = category_world()
        relativism = T("Cultural relativism", 37, BLUE, weight=BOLD).move_to(p(-0.08, 1.58))
        left_badge = blank_badge(LEFT_CATEGORY)
        right_badge = blank_badge(RIGHT_CATEGORY)
        stack = VGroup(blank_badge(p(0.08, -0.06)), blank_badge(p(0.0, 0.06)))
        self.add(tabletop(), speaker, elder, name, respect, relativism)
        self.play(FadeOut(relativism), FadeOut(name), FadeOut(respect, shift=DOWN * 0.14), run_time=0.89)
        self.play(Transform(speaker, left), Transform(elder, right), FadeIn(stack), run_time=1.10)
        self.play(ReplacementTransform(stack[1], left_badge), run_time=1.10)
        self.play(ReplacementTransform(stack[0], right_badge), run_time=1.19)
        self.finish()


class S12Groups(SpokenScene):
    def construct(self):
        left, right, own, other = category_world()
        backs = category_world(back=True)
        a = blank_badge(LEFT_CATEGORY)
        b = blank_badge(RIGHT_CATEGORY)
        viewer = viewer_group()
        heading = T("In-group bias", 41, AMBER, weight=BOLD).move_to(p(0, 2.70))
        scope = schematic()
        token = points()
        self.add(tabletop(), left, right, a, b)
        self.at("a category can")
        self.play(swap(a, own, run_time=0.97))
        self.at("who counts as")
        self.play(swap(b, other, run_time=1.15))
        self.at("in group bias", lead=0.35)
        self.play(FadeIn(heading), run_time=0.86)
        self.at("even with arbitrary")
        self.play(FadeOut(heading), run_time=0.67)
        self.at("arbitrary categories")
        self.play(ApplyMethod(own[0].scale, 1.09, rate_func=there_and_back),
                  ApplyMethod(other[0].scale, 1.09, rate_func=there_and_back), run_time=1.34)
        self.at("schoolboys randomly assigned", lead=0.42)
        self.play(FadeOut(own), FadeOut(other), left.animate.stretch(0.10, 0),
                  right.animate.stretch(0.10, 0), run_time=0.57)
        self.remove(left, right)
        left_back, right_back = backs[:2]
        self.play(FadeIn(left_back), FadeIn(right_back), run_time=0.72)
        self.play(FadeIn(own), FadeIn(other), FadeIn(scope), run_time=0.66)
        self.at("when awarding points", lead=0.30)
        self.play(FadeIn(viewer), FadeIn(token.move_to(p(0.0, -1.15)), shift=UP * 0.16), run_time=0.65)
        self.play(token.animate.move_to(points()), run_time=1.73)
        self.finish()


class S12bBadgeToGuess(NarratedScene):
    def construct(self):
        left, right, own, other = category_world(back=True)
        viewer = viewer_group()
        token = points()
        scope = schematic()
        subject, observer, group = belief_world()
        self.add(tabletop(), left, right, own, other, viewer, token, scope)
        self.play(FadeOut(token, shift=LEFT * 0.62), FadeOut(VGroup(viewer, scope, other)), run_time=1.34)
        self.play(FadeOut(right), FadeOut(left), run_time=0.57)
        self.play(FadeIn(subject), FadeIn(observer), own.animate.move_to(group), run_time=2.62)
        self.finish()


class S13Belief(SpokenScene):
    def construct(self):
        subject, observer, group = belief_world()
        bubble, leader, tip = thought(observer)
        panel, features = expression()
        feeling = badge("Prejudice", (4.22, -0.80, 0), MAGENTA, 37)
        self.add(tabletop(), subject, observer, group)
        self.at("a guess about")
        self.play(FadeOut(group), GrowFromPoint(leader, tip), run_time=1.54)
        self.at("an overgeneralized belief", lead=0.48)
        self.play(GrowFromEdge(bubble, RIGHT), run_time=3.23, rate_func=rate_functions.ease_out_cubic)
        self.at("label carries feelings")
        self.play(Create(panel), run_time=1.23)
        self.at("fear or unease")
        self.play(LaggedStart(*(Create(part) for part in features), lag_ratio=0.15),
                  FadeIn(feeling), run_time=1.38)
        self.finish()


class S14MarkAndAction(SpokenScene):
    def construct(self):
        subject, observer, _ = belief_world()
        bubble, leader, _ = thought(observer)
        panel, features = expression()
        feeling = badge("Prejudice", (4.22, -0.80, 0), MAGENTA, 37)
        mark = seal()
        stigma = T("Stigma", 29, AMBER, weight=BOLD).move_to(mark[0])
        flap = solid(2.01, 1.40, CARD, 0.11, CARD_EDGE).move_to(mark[0])
        arm, treatment = gate(observer)
        interpersonal = gate_label("Interpersonal discrimination", arm)
        institutional = gate_label("Institutional discrimination", arm)
        policy, policy_arrow = policy_path(observer)
        open_gate = DOWN * 1.22
        self.add(tabletop(), subject, observer, leader, bubble, panel, features, feeling)
        self.at("stigma is")
        self.play(FadeOut(VGroup(bubble, leader, panel, features, feeling)), run_time=0.61)
        self.play(GrowFromCenter(mark), run_time=0.93)
        self.at("that lowers someone's")
        self.play(FadeIn(stigma), subject.animate.shift(DOWN * 0.17), run_time=0.97)
        self.at("some marks can")
        self.play(FadeOut(stigma), run_time=0.39)
        self.play(GrowFromEdge(flap, UP), FadeOut(mark), run_time=1.14)
        self.at("treating someone unfairly", lead=0.33)
        self.play(ShrinkToCenter(flap), FadeIn(mark), run_time=0.60)
        self.play(FadeIn(stigma), run_time=0.52)
        self.at("because of group")
        self.play(FadeIn(arm, shift=-open_gate), GrowArrow(treatment), subject.animate.shift(RIGHT * 0.25),
                  mark.animate.shift(RIGHT * 0.25), stigma.animate.shift(RIGHT * 0.25), run_time=1.57)
        self.at("interpersonal discrimination", lead=0.30)
        self.play(FadeIn(interpersonal), run_time=0.87)
        self.at("unfair treatment built", lead=0.26)
        self.play(FadeOut(interpersonal), FadeOut(treatment), run_time=0.29)
        self.play(arm.animate.shift(open_gate), run_time=0.40)
        self.at("built into policies", lead=0.10)
        self.play(FadeIn(policy), GrowArrow(policy_arrow), run_time=0.88)
        self.at("is institutional", lead=0.19)
        self.play(arm.animate.shift(-open_gate), GrowArrow(treatment), run_time=0.81)
        self.play(FadeIn(institutional), run_time=0.68)
        self.finish()


class S14bBackToMeeting(NarratedScene):
    def construct(self):
        subject, observer, _ = belief_world()
        subject.shift(DOWN * 0.17 + RIGHT * 0.25)
        mark = seal().shift(RIGHT * 0.25)
        stigma = T("Stigma", 29, AMBER, weight=BOLD).move_to(mark[0])
        arm, treatment = gate(observer)
        institutional = gate_label("Institutional discrimination", arm)
        policy, policy_arrow = policy_path(observer)
        handset, classmate, other, speech, trait = meeting(opening_tag=True)
        self.add(tabletop(), subject, observer, mark, stigma, arm, institutional, treatment, policy, policy_arrow)
        self.play(FadeOut(VGroup(institutional, treatment, policy, policy_arrow)), run_time=0.62)
        self.play(arm.animate.stretch(0.16, 1).shift(DOWN * 1.80), run_time=0.70)
        self.play(FadeOut(arm), FadeOut(stigma), run_time=0.51)
        self.play(Transform(subject, classmate), Transform(observer, other),
                  FadeOut(mark), run_time=1.04)
        self.play(FadeIn(trait, shift=RIGHT * 0.35), GrowFromPoint(speech, p(-2.31, 0.22)), run_time=1.34)
        self.add(handset)
        self.bring_to_back(handset)
        self.finish()


class S15Return(SpokenScene):
    def construct(self):
        handset, speaker, observer, speech, trait = meeting(opening_tag=True)
        target = phone((0.18, 1.99, 0))
        self.add(tabletop(), handset, speaker, observer, speech, trait)
        self.at("the reply was real")
        self.play(Indicate(speech, color=TEXT, scale_factor=1.12), run_time=1.28)
        self.at("the word rude")
        self.play(trait.animate.move_to(p(-1.42, -1.72)).rotate(-0.10), run_time=1.32)
        self.at("scene hidden", lead=0.03)
        self.play(Transform(handset, target, path_arc=-0.45), run_time=1.56)
        self.at("seeing what the label")
        news = phone_news(handset)
        self.play(FadeIn(news), run_time=0.74)
        self.at("can change your")
        self.play(trait.animate.move_to(p(0.22, -1.82)).rotate(0.10), run_time=1.42)
        self.at("how you respond")
        self.play(ApplyMethod(handset[0].scale, 1.07, rate_func=there_and_back), run_time=1.20)
        self.finish()


class S16End(EndCard):
    LINE = "Check the situation before letting labels guide how you treat people."
