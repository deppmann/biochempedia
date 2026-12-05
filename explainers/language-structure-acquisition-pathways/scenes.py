"""How Children Build New Sentences, on one dark work surface.

Colour map: TEAL incoming language, GOLD meaning and attention, CORAL
arrangement and speech output, TEXT labels and people, GREY apparatus.
All icons and the listening demonstration are schematic.
"""
from bp_parts import *

CORAL = "#FC8074"
SURFACE = "#27364B"
TEAL_FILL = "#205159"
CORAL_FILL = "#653D42"
GOLD_FILL = "#68532C"
SLOT = "#3D3040"
Y_RAIL = -1.37
RAIL_X = (-3.8, 0, 3.8)
OUTER = (0, 2)
HOOK_WORDS = ("The", "girl", "read", "the", "book")
ORIGINAL = ("The girl", "read", "the book")
REVERSED = ("The book", "read", "the girl")
PREDICT = "Who does the reading?"
PREDICT_STYLE = {"y": 3.12, "size": 47}


def plate(w, h, fill, radius=0.18, border=None):
    return RoundedRectangle(
        width=w, height=h, corner_radius=radius, fill_color=fill, fill_opacity=1,
        stroke_color=border or fill, stroke_width=2.6 if border else 0,
    )


def surface():
    return plate(12.6, 5.48, SURFACE, radius=0.27).set_z_index(-5)


def tile(word, w, h, face=CORAL_FILL, size=49):
    group = boxed_label(word, TEXT, size, box=(w, h), pad=0.19, min_size=28,
                        stroke=0, fill_opacity=1, corner_radius=0.13)
    group.box.set_fill(face).set_z_index(0)
    group.label.set_z_index(2)
    return group


def heading(label, color=TEXT, size=45):
    return fit_text(label, max_w=11.2, size=size, min_size=28, color=color).move_to(UP * 3.12)


def schematic():
    return scope_tag(size=28, color=TEXT)


def polygon(points, color, fill=None, stroke=4):
    return Polygon(*[(x, y, 0) for x, y in points], color=color, stroke_width=stroke,
                   fill_color=fill or color, fill_opacity=1 if fill else 0)


def person(height, center, child=False, facing=1):
    """Side-facing speaker/listener pictogram with an independently movable pupil."""
    body = RoundedRectangle(width=1.75, height=1.32, corner_radius=0.53,
                            stroke_width=0, fill_color=CORAL_FILL if child else TEAL_FILL,
                            fill_opacity=1).move_to(DOWN * 0.60)
    shoulders = ArcBetweenPoints([-0.82, -0.38, 0], [0.82, -0.38, 0], angle=-1.17,
                                 color=CORAL if child else TEAL, stroke_width=5)
    head = Circle(radius=0.62, stroke_width=3.5, color=TEXT, fill_color=SURFACE,
                  fill_opacity=1).move_to(UP * 0.65)
    ear = Circle(radius=0.13, stroke_width=3, color=TEXT, fill_color=SURFACE,
                 fill_opacity=1).move_to([-0.52, 0.58, 0])
    hair = Arc(radius=0.50, start_angle=0.54, angle=2.02, arc_center=[-0.055, 0.72, 0],
               color=TEXT, stroke_width=7)
    eye = Ellipse(width=0.24, height=0.15, color=TEXT, stroke_width=0,
                  fill_opacity=1).move_to([0.27, 0.73, 0])
    pupil = Dot([0.29, 0.73, 0], radius=0.047, color=BG)
    mouth = Line([0.29, 0.39, 0], [0.46, 0.42, 0], stroke_width=4, color=CORAL if child else TEAL)
    figure = VGroup(body, shoulders, head, ear, hair, eye, pupil, mouth)
    if facing < 0:
        figure.flip(UP)
    figure.set_height(height).move_to(center)
    figure.pupil = pupil
    return figure


def speakers():
    return (person(3.05, [-3.9, 1.07, 0]),
            person(2.65, [3.9, .87, 0], child=True, facing=-1))


def grammar_readiness(child):
    slot = plate(.37, .34, TEAL_FILL, radius=.06, border=TEAL).set_fill(TEAL_FILL, opacity=.85)
    slot.move_to(child[2].get_center() + RIGHT * .135 + DOWN * .11)
    label = T("Grammar readiness", 33, color=TEAL).next_to(child, UP, buff=.11).shift(LEFT * .14)
    return slot, label


def book_icon(height, center, opened=False):
    """Gold book or open pages, used for meaning and for the reader's role."""
    if opened:
        pages = VGroup(
            polygon([(-1.1, .68), (-.14, .51), (-.14, -.63), (-1.1, -.44)], GOLD, GOLD_FILL),
            polygon([(.14, .51), (1.1, .68), (1.1, -.44), (.14, -.63)], GOLD, GOLD_FILL),
        )
    else:
        cover = plate(1.65, 2.14, GOLD_FILL, border=GOLD)
        spine = Line([-0.51, -.84, 0], [-0.51, .84, 0], color=GOLD, stroke_width=4)
        lines = VGroup(*[
            Line([-.29, y, 0], [.51, y, 0], color=GOLD, stroke_width=3)
            for y in (.32, .06, -.20)
        ])
        pages = VGroup(cover, spine, lines)
    return pages.set_height(height).move_to(center)


def cat_icon():
    head = polygon([(-1.10, -.32), (-1.00, 1.3), (-.44, .79), (.44, .79),
                    (1.00, 1.3), (1.10, -.32), (.73, -.98), (0, -1.15),
                    (-.73, -.98)], GOLD, GOLD_FILL)
    eyes = VGroup(Dot([-.40, .115, 0], radius=.105, color=GOLD),
                  Dot([.40, .115, 0], radius=.105, color=GOLD))
    nose = polygon([(-.14, -.25), (.14, -.25), (0, -.43)], GOLD, GOLD, stroke=0)
    whiskers = VGroup(*[
        Line([side * .51, y, 0], [side * 1.27, y + dy, 0], color=GOLD, stroke_width=3)
        for side in (-1, 1) for y, dy in ((-.30, .11), (-.54, -.10))
    ])
    return VGroup(head, eyes, nose, whiskers).set_height(2.75).move_to([2.97, .67, 0])


def hat_icon():
    crown = polygon([(-.87, -.42), (-.67, 1.04), (.55, 1.04), (.85, -.42)], GOLD, GOLD_FILL)
    band = Line([-.76, .03, 0], [.73, .03, 0], color=GOLD, stroke_width=5)
    brim = Ellipse(width=3.08, height=.68, stroke_width=4, color=GOLD,
                   fill_color=GOLD_FILL, fill_opacity=1).move_to(DOWN * .42)
    return VGroup(crown, band, brim).set_height(2.60).move_to([2.97, .67, 0])


def hook_tiles(spread):
    words = VGroup(*[tile(word, w, 1.05, size=53)
                     for word, w in zip(HOOK_WORDS, (1.63, 1.59, 1.82, 1.54, 2.12))])
    return words.arrange(RIGHT, buff=.38 if spread else .025).set_y(Y_RAIL)


def hook_child():
    return person(3.18, [-3.77, .98, 0], child=True)


def sentence_rail():
    bed = plate(11.80, 1.66, SLOT, radius=0.25).move_to(UP * Y_RAIL)
    slots = [plate(w, 1.22, "#51343E").move_to([x, Y_RAIL, 0])
             for w, x in zip((3.32, 2.58, 3.32), RAIL_X)]
    return VGroup(bed, *slots)


def phrase_tiles(words):
    return VGroup(*[tile(word, w, 1.18, size=53).move_to([x, Y_RAIL, 0])
                    for word, w, x in zip(words, (3.26, 2.52, 3.26), RAIL_X)])


def hover_tiles():
    return VGroup(*[
        plate(3.26, 1.18, "#4D3A48", border=CORAL).move_to([x, 1.17, 0])
        for x in (-2.77, 2.77)
    ])


def predict_board():
    words = phrase_tiles(ORIGINAL)
    for word in words:
        word.box.set_fill("#A05453")
    return VGroup(surface(), sentence_rail(), words, hover_tiles())


def predict_question():
    return question_card(PREDICT, **PREDICT_STYLE)


def sound_word(word):
    first = T(word[0], 110, color=TEAL, weight=BOLD)
    rest = T("at", 110, color=TEXT, weight=BOLD)
    rest.move_to([-2.59, .09, 0], aligned_edge=DOWN)
    first.next_to(rest, LEFT, buff=.09, aligned_edge=DOWN)
    card = plate(4.8, 2.85, TEAL_FILL).move_to([-3.17, .61, 0])
    return VGroup(card, first, rest)


def sound_marker(letter):
    return tile(letter, 1.22, .85, TEAL_FILL, 43).move_to([-4.00, -1.53, 0])


def phoneme_comparison():
    """The same ending in each word, with the opening phoneme and meaning changing."""
    cards = VGroup()
    for x, word, marker, picture in [(-2.92, "cat", "/k/", cat_icon()),
                                     (2.92, "hat", "/h/", hat_icon())]:
        card = plate(4.95, 4.50, TEAL_FILL).move_to([x, -.04, 0])
        picture.set_height(2.19).move_to([x, .79, 0])
        label = T(word, 69, weight=BOLD, t2c={word[0]: TEAL}).move_to([x, -.88, 0])
        sound = T(marker, 39, color=TEAL).move_to([x, -1.79, 0])
        cards.add(VGroup(card, picture, label, sound))
    return cards


def morpheme_tiles():
    root = tile("book", 3.43, 1.26, TEAL_FILL, 70).move_to([-.67, Y_RAIL, 0])
    # The printed s joins the root, while the tab keeps the grammatical ending distinct.
    root.label.align_to(root.box.get_right() + LEFT * .10, RIGHT)
    tab = tile("s", 1.02, 1.26, GOLD_FILL, 65).next_to(root, RIGHT, buff=0)
    tab.label.align_to(tab.box.get_left() + RIGHT * .07, LEFT)
    return root, tab


def plural_books():
    first = book_icon(2.96, [-1.17, .83, 0])
    second = book_icon(2.96, [1.57, .83, 0])
    second.set_z_index(-1)
    return VGroup(first, second)


def window_icon(opened=False):
    frame = plate(3.64, 3.46, "#354962", border=TEXT)
    glass = polygon([(-1.46, -1.35), (-1.46, 1.35), (1.46, 1.35), (1.46, -1.35)],
                    TEAL, TEAL_FILL)
    offset = .64 if opened else 0
    glass_right = polygon([(0, -1.35), (0, 1.35), (1.46-offset, 1.35-offset/2),
                           (1.46-offset, -1.35+offset/2)], TEXT, "#315B68")
    latch = Line([1.06-offset, -.10, 0], [1.28-offset, -.10, 0], color=GOLD, stroke_width=5)
    return VGroup(frame, glass, glass_right, latch).move_to([-3.46, .02, 0])


def sign_cue(kind):
    if kind == "hand":
        return polygon([(-.61, -.62), (-.75, -.07), (-.60, .15), (-.32, -.06),
                        (-.32, .64), (-.08, .74), (.05, .35), (.22, .67),
                        (.46, .57), (.54, .12), (.59, -.26), (.33, -.62)], TEAL, TEAL_FILL)
    if kind == "location":
        return VGroup(Circle(radius=.50, color=TEAL, stroke_width=3),
                      Dot(radius=.19, color=TEAL))
    return Arrow(LEFT * .61, RIGHT * .61, buff=0, color=TEAL, stroke_width=7)


def sign_tile(kind, center):
    face = plate(2.12, 1.08, TEAL_FILL)
    kinds = ("hand", "location", "motion") if kind == "combined" else (kind,)
    marks = VGroup(*[sign_cue(cue).set_width(.46 if kind == "combined" else .87)
                     for cue in kinds]).arrange(RIGHT, buff=.13).move_to(face)
    marks.set_z_index(1)
    return VGroup(face, marks).move_to(center)


def sign_rail():
    return VGroup(*[sign_tile(kind, [x, Y_RAIL, 0])
                    for kind, x in zip(("location", "combined", "motion"), RAIL_X)])


def syllable_strip(start=-.65, y=.15):
    return VGroup(*[tile(word, 2.16, 1.72, TEAL_FILL, 64)
                    for word in ("pre", "ty", "ba", "by")]).arrange(RIGHT, buff=0).move_to([start, y, 0])


def syllable_probabilities(strip):
    pre, ty, ba = [unit.get_bottom() + DOWN * .09 for unit in strip[:3]]
    likely = CubicBezier(pre, pre + DOWN * .79, ty + DOWN * .79, ty,
                         color=TEXT, stroke_width=11)
    less_likely = CubicBezier(ty, ty + RIGHT * .65 + DOWN * .09, ba + LEFT * .65 + DOWN * .09, ba,
                              color=TEXT, stroke_width=2.5)
    candidates, branches = VGroup(), VGroup()
    for x, syllable in zip((.32, 2.20, 4.08), ("good", "sure", "well")):
        option = tile(syllable, 1.57, .68, "#344C5A", 34).move_to([x, -1.98, 0])
        option.label.set_color("#C1D2D9")
        candidates.add(option)
        branches.add(Line(ty, option.get_top() + UP * .09, color="#A3BDC6", stroke_width=2.5))
    return likely, less_likely, branches, candidates


def experiment():
    adult = person(3.5, [-3.89, .14, 0])
    infant = person(1.78, [-2.65, -.85, 0], child=True)
    box = plate(2.18, 3.16, "#39485A", border=GREY).move_to([3.66, .02, 0])
    cones = VGroup(*[
        VGroup(Circle(radius=r, color=GREY, stroke_width=3, fill_color=BG, fill_opacity=1),
               Dot(radius=r * .39, color=TEAL)).move_to([3.66, y, 0])
        for r, y in ((.49, -.56), (.34, .78))
    ])
    speaker = VGroup(box, cones)
    lamp = Circle(radius=.28, color=GOLD, stroke_width=3, fill_color=GOLD_FILL,
                  fill_opacity=1).move_to([2.12, .68, 0])
    return adult, infant, speaker, lamp


def abstract_ribbon(y, center=0, beats=(0, 1, 2, 0, 2, 1)):
    tiles = VGroup()
    for kind in beats:
        base = plate(.74, .94, "#2B6971", radius=.12)
        mark = (Dot(radius=.11, color=TEXT) if kind == 0 else
                Line(LEFT * .15, RIGHT * .15, color=TEXT, stroke_width=5) if kind == 1 else
                Triangle(color=TEXT, stroke_width=3).set_height(.28))
        tiles.add(VGroup(base, mark))
    return tiles.arrange(RIGHT, buff=0).move_to([center, y, 0])


class S00Hook(SpokenScene):
    def construct(self):
        child = hook_child()
        question = question_card("Who taught her that?", y=1.18, size=54).shift(RIGHT * 2.52)
        joined, spread = hook_tiles(False), hook_tiles(True)
        self.add(surface(), child, question)
        self.at("who taught her")
        self.play(LaggedStart(*[
            FadeIn(word, shift=LEFT * .62 + UP * .38) for word in joined
        ], lag_ratio=.34), run_time=2.62)
        self.at("a child can say")
        self.play(FadeOut(question), run_time=.47)
        self.at("a grammatical sentence", lead=.31)
        self.play(LaggedStart(*[word.box.animate.set_fill("#8D4C4C") for word in joined],
                              lag_ratio=.46, rate_func=there_and_back), run_time=2.12)
        tag = schematic()
        self.at("the words can be")
        self.play(FadeIn(tag), LaggedStart(*[
            word.animate.shift(UP * .31) for word in joined
        ], lag_ratio=.25), run_time=1.30)
        self.at("even when the sentence")
        self.play(LaggedStart(*[word.animate.set_y(Y_RAIL) for word in joined],
                              lag_ratio=.25), run_time=1.43)
        self.at("watch what happens")
        self.play(*[Transform(word, dest) for word, dest in zip(joined, spread)],
                  FadeOut(tag), run_time=2.29)
        self.at("and build it again")
        self.play(joined[2].box.animate.set_fill("#8D4C4C"), run_time=.66, rate_func=there_and_back)
        self.finish()


class S00Title(TitleCard):
    LESSON = "Language Structure and Acquisition"
    TITLE = "How Children Build New Sentences"

    def construct(self):
        spread, joined = hook_tiles(True), hook_tiles(False)
        child = hook_child()
        title = fit_text(self.TITLE, max_w=11.05, size=58, min_size=32, font=TITLE_FONT)
        title.move_to(UP * .67)
        lesson = fit_text(self.LESSON, max_w=11, size=29, min_size=28).move_to(UP * 1.68)
        self.add(surface(), child, spread)
        self.play(FadeOut(child), run_time=.4)
        self.play(FadeIn(title), FadeIn(lesson),
                  *[word.animate.move_to(dest) for word, dest in zip(spread, joined)], run_time=.93)
        self.wait(.67)


class S01SoundContrasts(SpokenScene):
    def construct(self):
        sentence = hook_tiles(False)
        word = sound_word("cat")
        cat, hat = cat_icon(), hat_icon()
        h_word = sound_word("hat")
        self.add(surface(), sentence)
        self.at("start smaller than")
        self.play(FadeIn(word[0], scale=.74), run_time=1.07)
        self.at("listen to cat", lead=1.10)
        self.play(FadeOut(sentence, shift=DOWN * .30), FadeIn(word[1], word[2]),
                  FadeIn(cat, scale=.86), run_time=.82)
        preview = VGroup(hat.copy().set_height(.72), T("hat", 41)).arrange(RIGHT, buff=.32)
        preview.move_to([2.97, -1.70, 0])
        self.at("and hat", lead=.27)
        self.play(FadeIn(preview), run_time=.31)
        k, h = sound_marker("/k/"), sound_marker("/h/")
        self.at("hat", lead=-.45)
        self.play(FadeIn(k, shift=UP * .18), run_time=.40)
        self.at("just the opening", lead=.04)
        self.play(FadeOut(k, shift=UP * .49), FadeOut(word[1], shift=UP * .25),
                  FadeOut(preview), FadeOut(cat, scale=.85), run_time=.39)
        self.play(FadeIn(h, shift=RIGHT * .48), FadeIn(h_word[1], shift=RIGHT * .28),
                  FadeIn(hat, scale=.90), run_time=.71)
        self.at("a sound category")
        compare = phoneme_comparison()
        self.remove(word[0], word[2], h_word[1], hat, h)
        self.add(compare[1])
        self.play(FadeIn(compare[0], shift=RIGHT * .39), run_time=1.18)
        self.at("is a phoneme", lead=.36)
        concept = heading("Phoneme", TEAL)
        self.play(FadeIn(concept), run_time=.45)
        self.at("opening sounds distinguish")
        self.play(compare[0][3].animate.scale(1.37).set_color(TEXT),
                  compare[0][0].animate.set_fill("#306473"), run_time=.73)
        self.play(compare[1][3].animate.scale(1.37).set_color(TEXT),
                  compare[1][0].animate.set_fill("#306473"), run_time=.73)
        self.play(FadeOut(concept), run_time=.45)
        self.finish()


class S02MeaningfulPieces(SpokenScene):
    def construct(self):
        comparison = phoneme_comparison()
        for card in comparison:
            card[0].set_fill("#306473")
            card[3].scale(1.37).set_color(TEXT)
        root, tab = morpheme_tiles()
        icon = book_icon(2.96, [2.66, .83, 0])
        self.add(surface(), comparison)
        self.at("a sound can distinguish")
        self.play(comparison[0][0].animate.set_fill(TEAL_FILL), run_time=.66)
        self.at("now look for", lead=.86)
        self.remove(comparison)
        self.add(icon)
        self.play(FadeIn(root, shift=UP * .34), run_time=1.02)
        self.at("smallest piece with")
        self.play(icon.animate.shift(LEFT * .62), root.box.animate.set_fill("#28616B"), run_time=1.43)
        self.at("that's a morpheme")
        concept = heading("Morpheme", GOLD)
        self.play(FadeIn(concept), run_time=.53)
        self.at("book names the object")
        self.play(icon.animate.move_to(plural_books()[0]), root.box.animate.set_fill(TEAL_FILL),
                  run_time=1.34)
        self.at("the ending that makes")
        suffix = T("−s", 40, color=GOLD).move_to([2.47, -.62, 0])
        self.play(FadeIn(suffix, shift=LEFT * .3), run_time=.45)
        self.play(FadeOut(suffix, shift=LEFT * .34), FadeIn(tab, shift=LEFT * .26), run_time=.52)
        self.at("more than one")
        extra = plural_books()[1]
        self.play(FadeIn(extra, target_position=icon.get_center()), run_time=1.49)
        self.at("it's attached")
        self.play(tab.box.animate.set_fill("#846634"), FadeOut(concept), run_time=.88)
        self.finish()


class S03PredictWordOrder(SpokenScene):
    def construct(self):
        root, tab = morpheme_tiles()
        tab.box.set_fill("#846634")
        books = plural_books()
        rail, words = sentence_rail(), phrase_tiles(ORIGINAL)
        self.add(surface(), books, root, tab)
        self.at("move up from pieces")
        self.play(FadeOut(books, root, tab, shift=UP * .35), run_time=.88)
        self.play(FadeIn(rail), run_time=1.40)
        self.at("the rules for putting")
        self.play(LaggedStart(*[FadeIn(slot, shift=UP * .27) for slot in words],
                              lag_ratio=.6), run_time=2.10)
        self.at("called syntax", lead=.10)
        syntax = heading("Syntax", CORAL)
        self.play(FadeIn(syntax), run_time=.48)
        self.at("start with this sentence")
        self.play(FadeOut(syntax),
                  LaggedStart(*[w.box.animate.set_fill("#79454A") for w in words], lag_ratio=.55),
                  run_time=1.02)
        self.at("the girl read the book", lead=.32)
        self.play(LaggedStart(*[w.box.animate.set_fill("#A05453") for w in words],
                              lag_ratio=.68, rate_func=there_and_back), run_time=1.85)
        self.at("suppose the book")
        hovers = hover_tiles()
        starts = [np.array([RAIL_X[i], -.41, 0]) for i in OUTER]
        destinations = [shape.get_center().copy() for shape in hovers]
        for shape, start in zip(hovers, starts):
            shape.move_to(start + UP * .50)
        self.play(*[FadeIn(shape, target_position=start) for shape, start in zip(hovers, starts)],
                  run_time=1.61)
        self.at("who would be doing")
        self.play(FadeIn(predict_question()), run_time=.62)
        self.at("reading now", lead=.0)
        self.play(*[shape.animate.move_to(dest) for shape, dest in zip(hovers, destinations)],
                  run_time=1.44, rate_func=linear)
        self.finish()


class S04PredictHold(PredictPause):
    QUESTION = PREDICT
    CARD = PREDICT_STYLE

    def construct(self):
        # This prediction calls for an exact still frame, without the component's timer.
        self.add(predict_board(), predict_question())
        self.wait(self.narration_s)


class S05RulesAndMeaning(SpokenScene):
    def construct(self):
        board, question = predict_board(), predict_question()
        surface_layer, rail, words, hovers = board
        girl, verb, book = words
        destinations = phrase_tiles(REVERSED)
        self.add(surface_layer, rail, girl, verb, book, hovers, question)
        self.at("now the book")
        self.play(FadeOut(question), FadeOut(hovers), run_time=.22)
        self.play(girl.animate.move_to([-3.8, 1.72, 0]),
                  book.animate.move_to([3.8, .02, 0]), run_time=.30)
        self.play(girl.animate.set_x(3.8), book.animate.set_x(-3.8), run_time=.54)
        self.play(FadeOut(girl), FadeOut(book), run_time=.17)
        self.play(FadeIn(destinations[0], shift=UP * 1.25),
                  FadeIn(destinations[2], shift=UP * 1.25), run_time=.43)
        reader = book_icon(1.68, [-3.8, .84, 0], opened=True)
        self.at("the same words describe", lead=.55)
        reader.set_x(3.8)
        self.play(FadeIn(reader), run_time=.43)
        self.play(reader.animate.set_x(-3.8), run_time=1.32)
        self.at("a different event")
        self.play(destinations[0].box.animate.set_fill("#915054"), run_time=1.35)
        self.at("what the sentence means")
        self.play(reader.animate.set_height(2.12).move_to([-3.8, .75, 0]), run_time=1.06)
        self.at("its semantics")
        meaning = heading("Semantics", GOLD)
        self.play(FadeIn(meaning), run_time=.51)
        self.at("children learn patterns")
        self.play(FadeOut(meaning), FadeOut(reader), run_time=.44)
        self.play(destinations[0].animate.shift(UP * 1.49),
                  destinations[2].animate.shift(UP * 1.49), run_time=1.12)
        self.at("combining familiar pieces")
        self.play(destinations[0].animate.shift(DOWN * 1.49), run_time=1.31)
        self.at("they can build sentences")
        self.play(destinations[2].animate.shift(DOWN * 1.49), run_time=1.38)
        self.finish()


class S06ContextAndSign(SpokenScene):
    def construct(self):
        rail, words = sentence_rail(), phrase_tiles(REVERSED)
        words[0].box.set_fill("#915054")
        closed, opened = window_icon(), window_icon(True)
        ask = fit_text("Can you open it?", max_w=5.0, size=49, min_size=34).move_to([2.69, .82, 0])
        self.add(surface(), rail, words)
        self.at("the situation can also")
        self.play(VGroup(words, rail).animate.shift(DOWN * .43), run_time=.53)
        self.remove(words, rail)
        self.add(closed.scale(.69).shift(LEFT * .34))
        self.play(closed.animate.scale(1 / .69).shift(RIGHT * .34), run_time=1.36)
        self.at("a question about opening")
        self.play(FadeIn(ask, shift=UP * .24), run_time=.72)
        self.at("opening a window")
        self.play(Transform(closed, opened), run_time=1.06)
        self.at("can be a request")
        request = place_label(tile("request", 2.42, .94, GOLD_FILL, 41), ask,
                              dirs=(DOWN,), buff=.44)
        self.play(FadeIn(request, shift=DOWN * .43), run_time=.82)
        self.at("use of context")
        context = heading("Pragmatics", GOLD)
        self.play(FadeIn(context), run_time=.59)
        self.at("sign languages combine", lead=.87)
        self.play(FadeOut(closed, context, ask, request), run_time=.63)
        marks = [sign_cue(kind).set_width(1.65).move_to([x, .62, 0])
                 for kind, x in zip(("hand", "location", "motion"), (-3.8, 0, 3.8))]
        self.at("hand shapes", lead=.85)
        self.play(FadeIn(schematic()), FadeIn(rail),
                  FadeIn(marks[0], scale=.82), run_time=.67)
        self.at("locations")
        self.play(FadeIn(marks[1], scale=.68), run_time=.62)
        self.at("and movements")
        self.play(GrowArrow(marks[2]), run_time=.48)
        signs = sign_rail()
        self.at("into signs", lead=.04)
        first_sign = signs[1].copy().set_y(.27)
        self.play(FadeOut(*marks, target_position=first_sign.get_center()), FadeIn(first_sign), run_time=.67)
        self.at("signs into sentences")
        self.play(first_sign.animate.set_y(Y_RAIL), FadeIn(signs[0], shift=RIGHT * .35),
                  FadeIn(signs[2], shift=LEFT * .35), run_time=1.18)
        self.finish()


class S07LearningAccounts(SpokenScene):
    def construct(self):
        rail, signs, tag = sentence_rail(), sign_rail(), schematic()
        adult, child = speakers()
        self.add(surface(), rail, signs, tag)
        self.at("how do children learn")
        self.play(FadeOut(signs, shift=LEFT * .66), FadeOut(tag), run_time=.92)
        self.play(FadeIn(child, shift=LEFT * .25), run_time=1.24)
        self.at("skinner proposed", lead=.38)
        account = heading("Skinner’s proposal", TEAL)
        self.play(FadeIn(adult, shift=RIGHT * .28), FadeIn(account), run_time=.87)
        prompt = tile("the book", 2.44, .92, TEAL_FILL, 40).move_to([-1.37, 1.91, 0])
        echo = tile("the book", 2.44, .92, CORAL_FILL, 40).move_to([.70, .16, 0])
        self.at("children copy caregivers")
        self.play(FadeIn(prompt, shift=RIGHT * .14), run_time=.45)
        self.play(prompt.animate.set_x(1.22), run_time=1.11)
        self.at("that rewards shape")
        self.play(FadeIn(echo, shift=LEFT * .32), run_time=.73)
        praise = T("Encouragement", 32).next_to(echo, UP, buff=.20)
        self.at("what they say")
        self.play(FadeIn(praise), run_time=.42)
        self.at("chomsky argued", lead=.63)
        self.play(FadeOut(prompt, echo, praise, account), run_time=.37)
        chomsky = heading("Chomsky")
        self.play(FadeIn(chomsky), run_time=.30)
        groups = phrase_tiles(REVERSED)
        self.at("copying and rewards")
        self.play(GrowFromCenter(groups[1]), run_time=.94)
        self.at("the new sentences")
        self.play(FadeIn(groups[0], shift=RIGHT * .54), run_time=1.03)
        self.play(FadeIn(groups[2], shift=LEFT * .54), run_time=.98)
        self.at("nativists proposed", lead=.45)
        nativist = heading("Nativist proposal", CORAL)
        self.play(swap(chomsky, nativist, run_time=.65))
        slot, readiness = grammar_readiness(child)
        self.at("biological readiness")
        self.play(FadeOut(groups), FadeIn(slot), FadeIn(readiness), run_time=.83)
        self.at("pick up grammar")
        self.play(slot.animate.set_fill(TEAL, opacity=1), run_time=.61)
        self.finish()


class S08HearingPatterns(SpokenScene):
    def construct(self):
        rail = sentence_rail()
        adult, child = speakers()
        slot, readiness = grammar_readiness(child)
        slot.set_fill(TEAL, opacity=1)
        nativist = heading("Nativist proposal", CORAL)
        self.add(surface(), adult, child, rail, slot, readiness, nativist)
        self.at("modern accounts of language")
        prompt = tile("language input", 3.28, 1.06, TEAL_FILL, 36).move_to([-1.10, 1.24, 0])
        self.at("accounts of language", lead=.04)
        self.play(FadeOut(readiness, nativist), FadeIn(prompt, shift=RIGHT * .16), run_time=1.26)
        self.at("biological readiness")
        self.play(prompt.animate.set_x(1.06), slot.animate.set_stroke(TEXT, width=3.5), run_time=1.35)
        self.at("with pattern learning")
        unit = sign_tile("location", [2.50, -.07, 0])
        self.play(FadeIn(unit, shift=LEFT * .46), run_time=.46)
        self.play(unit.animate.move_to([3.8, Y_RAIL, 0]), run_time=.83)
        self.at("responsive caregivers")
        reply = tile("response", 2.48, .82, CORAL_FILL, 38).move_to([1.23, -.29, 0])
        self.play(FadeIn(reply), run_time=.46)
        self.play(reply.animate.set_x(-1.10), run_time=1.35)
        self.at("are called interactionist")
        account = heading("Interactionist accounts", TEAL)
        self.play(FadeIn(account), run_time=.65)
        strip = syllable_strip(-.65, y=.45)
        self.at("one pattern is")
        self.remove(prompt, reply, account, rail, adult, child, unit, slot)
        self.add(strip.shift(LEFT * .64), schematic())
        self.play(strip.animate.shift(RIGHT * .64), run_time=1.75)
        self.at("follow another")
        self.play(strip.animate.shift(RIGHT * .75), run_time=1.12, rate_func=linear)
        self.at("transitional probability")
        title = heading("Transitional probability", TEAL)
        self.play(FadeIn(title), run_time=.63)
        self.play(strip[0].animate.shift(UP * .67), run_time=1.18)
        self.at("pretty pre")
        self.play(strip[1].animate.shift(UP * .67), run_time=.78)
        self.at("leads to tie", lead=.24)
        self.play(strip[0].animate.shift(DOWN * .67), strip[1].animate.shift(DOWN * .67),
                  run_time=.70)
        likely, less_likely, branches, candidates = syllable_probabilities(strip)
        self.play(Create(likely), run_time=.68)
        self.at("many words can follow", lead=.32)
        self.play(AnimationGroup(Create(less_likely, run_time=.51), Create(branches, run_time=.67),
                                 LaggedStart(*[FadeIn(option, shift=DOWN * .18) for option in candidates],
                                             lag_ratio=.14, run_time=.73)))
        self.at("odds drop")
        self.play(strip[2].box.animate.set_fill("#315B68"), run_time=.64)
        self.finish()


def gaze_path(infant, speaker):
    return DashedLine(infant.get_right() + RIGHT * .22 + UP * .31,
                      speaker.get_left() + LEFT * .34 + UP * .65, color=GOLD,
                      stroke_width=7, dash_length=.18)


def looking_times():
    labels, tracks, bars = VGroup(), VGroup(), VGroup()
    for word, y, width in (("Familiar", -1.87, 1.41), ("Never-heard", -2.40, 3.44)):
        labels.add(T(word, 34).move_to([1.08, y, 0], aligned_edge=RIGHT))
        tracks.add(plate(3.85, .23, "#39485A", radius=.10).move_to([1.42, y, 0], aligned_edge=LEFT))
        bars.add(plate(width, .23, GOLD, radius=.10).move_to([1.42, y, 0], aligned_edge=LEFT))
    return VGroup(heading("Looking time", GOLD), labels, tracks), bars


class S09InfantListening(SpokenScene):
    def construct(self):
        previous = syllable_strip(.10, y=.45)
        previous[2].box.set_fill("#315B68")
        probabilities = syllable_probabilities(previous)
        probability_title = heading("Transitional probability", TEAL)
        adult, infant, speaker, lamp = experiment()
        self.add(surface(), previous, *probabilities, probability_title, schematic())
        self.at("researchers played")
        self.remove(previous, *probabilities, probability_title)
        self.add(adult, infant)
        self.play(FadeIn(speaker, shift=LEFT * .43), run_time=1.23)
        ribbon = abstract_ribbon(.52, 1.15)
        self.at("two minutes of made")
        self.play(FadeIn(ribbon, shift=LEFT * .51), run_time=.53)
        self.play(ribbon.animate.shift(LEFT * .95), run_time=1.35, rate_func=linear)
        self.at("in an unbroken stream")
        self.play(FadeOut(ribbon, shift=LEFT * 1.25), run_time=1.82, rate_func=linear)
        self.at("then a blinking light")
        self.play(FadeIn(lamp), run_time=.18)
        self.play(lamp.animate.set_fill(GOLD).scale(1.30), run_time=.40)
        self.play(lamp.animate.set_fill(GOLD_FILL).scale(1 / 1.30), run_time=.30)
        pupil = infant.pupil
        forward = pupil.get_center().copy()
        pupil.shift(LEFT * .035)
        gaze = gaze_path(infant, speaker)
        self.at("their gaze toward")
        self.play(pupil.animate.move_to(forward + RIGHT * .06), Create(gaze), run_time=1.04)
        familiar = heading("Familiar words")
        unheard = heading("Never-heard orders")
        self.at("playing familiar words")
        known_order = abstract_ribbon(1.08, .77, beats=(0, 1, 2))
        new_order = abstract_ribbon(1.08, .77, beats=(2, 0, 1))
        self.play(FadeIn(familiar), FadeIn(known_order, shift=LEFT * .60), run_time=.48)
        self.wait(.49)
        self.play(FadeOut(gaze, known_order), pupil.animate.move_to(forward), run_time=.32)
        self.at("never heard syllable orders")
        self.play(swap(familiar, unheard, run_time=.65),
                  FadeIn(new_order, shift=LEFT * .65), run_time=.79)
        self.play(new_order.animate.shift(LEFT * .78), run_time=1.22)
        comparison, bars = looking_times()
        self.at("babies looked longer", lead=.56)
        self.play(FadeOut(unheard, new_order), run_time=.28)
        self.play(FadeIn(comparison), pupil.animate.move_to(forward + RIGHT * .06), Create(gaze),
                  run_time=.34)
        self.at("looked longer", lead=.24)
        self.play(AnimationGroup(GrowFromEdge(bars[0], LEFT, run_time=.57),
                                 GrowFromEdge(bars[1], LEFT, run_time=1.39)))
        self.at("showing they could tell")
        self.play(FadeOut(gaze), run_time=.60)
        self.finish()


class S10TimingAndReturn(SpokenScene):
    def construct(self):
        adult, infant, speaker, lamp = experiment()
        infant.pupil.shift(RIGHT * .06)
        comparison, bars = looking_times()
        old = VGroup(comparison, bars, schematic(), lamp)
        rail = sentence_rail()
        caregiver = person(2.02, [-4.38, .64, 0])
        child = person(1.82, [4.38, .54, 0], child=True, facing=-1)
        self.add(surface(), adult, infant, speaker, old)
        self.at("timing matters too")
        self.play(FadeOut(old), FadeOut(speaker, shift=RIGHT * .55), FadeOut(infant),
                  Transform(adult, caregiver), run_time=.96)
        self.play(FadeIn(rail), FadeIn(child), run_time=.91)
        lane_y = 2.20
        speech = abstract_ribbon(lane_y, -2.93).scale(.78)
        self.at("early exposure", lead=.16)
        self.play(FadeIn(speech, shift=RIGHT * .54), run_time=.65)
        signs = VGroup(*[sign_tile(kind, ORIGIN).scale(.76) for kind in ("location", "hand", "motion")])
        signs.arrange(RIGHT, buff=.13).move_to([2.24, lane_y, 0])
        self.at("or signs", lead=.42)
        self.play(FadeIn(signs, shift=RIGHT * .49), run_time=.53)

        axis_y = -1.35
        axis = Arrow([-5.35, axis_y, 0], [5.35, axis_y, 0], buff=0,
                     color=GREY, stroke_width=4, tip_length=.20)
        ages = VGroup(*[T(word, 34).move_to([x, -2.06, 0])
                        for word, x in (("Childhood", -3.55), ("Adulthood", 3.55))])
        tag = schematic()
        outcome = heading("Adult grammar", size=42)
        early, late = (tile(name, 3.08, .82, TEAL_FILL, 40).move_to([x, -.28, 0])
                       for name, x in (("Early exposure", -3.55), ("Adult start", 3.55)))
        early_dot, late_dot = (Dot([x, axis_y, 0], radius=.105, color=TEAL) for x in (-3.55, 3.55))
        stronger = T("Stronger", 44, color=GOLD).next_to(early, UP, buff=.43)
        less_strong = T("Less strong", 44, color=GOLD).next_to(late, UP, buff=.43)
        self.at("leads to stronger", lead=.04)
        self.remove(adult, child, rail, speech, signs)
        self.add(axis, ages, tag, early_dot, early)
        self.play(FadeIn(outcome), FadeIn(stronger), run_time=.60)
        self.at("grammar than starting", lead=.02)
        self.play(FadeIn(late_dot), FadeIn(late), run_time=.43)
        self.at("starting in adulthood", lead=.32)
        self.play(FadeIn(less_strong), run_time=.54)

        window = plate(4.14, .71, GOLD_FILL, radius=.32).move_to([-3.05, axis_y, 0])
        window.set_z_index(-1).set_fill(GOLD_FILL, opacity=.55)
        left, right = -5.12, -.98
        bracket = VGroup(
            Line([left, -.71, 0], [right, -.71, 0], color=GOLD, stroke_width=4),
            *[DashedLine([x, -.71, 0], [x, -1.08, 0], color=GOLD, stroke_width=4,
                         dash_length=.105) for x in (left, right)],
        )
        period = heading("Sensitive period", GOLD)
        self.at("a window when experience", lead=.44)
        self.play(FadeOut(outcome, early, late, stronger, less_strong, early_dot, late_dot), run_time=.25)
        self.play(AnimationGroup(FadeIn(period, run_time=.34), Create(bracket, run_time=.77),
                                 FadeIn(window, run_time=.77)))
        stem = Line([-3.55, -.61, 0], [-3.55, .56, 0], color=GOLD, stroke_width=4)
        effects = Arrow([-3.55, .56, 0], [3.55, .56, 0], buff=0,
                        color=GOLD, stroke_width=5, tip_length=.23)
        lasting = T("Lasting effects", 37, color=GOLD).next_to(effects, UP, buff=.22)
        self.at("especially lasting effects")
        self.play(Create(stem), window.animate.set_fill(GOLD, opacity=.31), run_time=.35)
        self.play(GrowArrow(effects), FadeIn(lasting), run_time=1.02)
        debated = T("Timing and shape debated", 36).move_to(UP * 2.16)
        self.at("its timing and shape")
        self.play(FadeIn(debated), run_time=.66)
        self.at("children use language")
        self.remove(axis, ages, window, bracket, stem, effects, lasting, period, debated, tag)
        sign_start = sign_rail()
        self.add(rail, sign_start)
        self.play(FadeIn(child), run_time=.55)
        self.at("build new combinations")
        first, _, last = sign_start
        self.play(FadeOut(child), run_time=.17)
        self.play(first.animate.shift(UP * 1.43), last.animate.shift(UP * 2.75), run_time=.43)
        self.play(first.animate.set_x(3.8), last.animate.set_x(-3.8), run_time=.56)
        self.play(first.animate.set_y(Y_RAIL), last.animate.set_y(Y_RAIL), FadeIn(child), run_time=.44)
        self.finish()


class S11End(EndCard):
    LINE = "A learned pattern can turn familiar pieces into a new sentence."
