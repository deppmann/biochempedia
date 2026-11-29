"""When the Weather Decides — carried habitats and data, chapter 2.

Palette: ../CHAPTERS.md (authoritative). Plot's affine coordinate helper is
adapted from ap-chi-square/scenes.py. No molecular drawings or LaTeX.
Daily cycles: mean + 3 sin(2 pi day). Experimental curves: monotone PCHIP
interpolation of the six published percentages, NOT a fitted mechanistic model.
Calendar dates are deliberately schematic; only reported durations are numeric.
Selection uses the lesson's invented grass response lines, A=12+24e, B=22+4e:
selection changes which inherited line is common, never an individual's line.
"""
from bp_style import *
from scipy.interpolate import PchipInterpolator

ORANGE = "#F29E4C"
PINK = "#E87CA4"
WHITE = "#FFFFFF"
SAND = "#A07B53"
BROWN = "#956B47"
DAYS = np.array([0, 5, 9, 12, 15, 20], dtype=float)
FEMALE = {"LA": [0, 24, 77, 90, 95, 100],
          "SC": [0, 21, 57, 71, 92, 100],
          "IL": [0, 5, 64, 71, 95, 100]}


def label(s, x, y, size=28, color=TEXT, mono=False):
    return (M(s, size, color) if mono else T(s, size, color)).move_to([x, y, 0])


def stamp(s, x, y, color=TEXT, size=28):
    t = label(s, x, y, size, color)
    r = RoundedRectangle(width=t.width + .42, height=t.height + .3,
                         corner_radius=.12, stroke_color=color, stroke_width=2,
                         fill_color=BG, fill_opacity=1).move_to(t)
    return VGroup(r, t)


class Plot:
    """House-style axes with an explicit data-to-scene transformation."""
    def __init__(self, box, xr, yr, xticks=(), yticks=()):
        self.x0, self.x1, self.y0, self.y1 = box
        self.xr, self.yr = xr, yr
        self.parts = VGroup(
            Line(self.pt(xr[0], yr[0]), self.pt(xr[1], yr[0]), color=TEXT, stroke_width=2),
            Line(self.pt(xr[0], yr[0]), self.pt(xr[0], yr[1]), color=TEXT, stroke_width=2))
        for v, s in xticks:
            p = self.pt(v, yr[0])
            self.parts.add(Line(p, p + DOWN*.09, color=TEXT),
                           T(s, 24).next_to(p, DOWN, buff=.15))
        for v, s in yticks:
            p = self.pt(xr[0], v)
            self.parts.add(Line(p, p + LEFT*.09, color=TEXT),
                           T(s, 24).next_to(p, LEFT, buff=.15))

    def pt(self, x, y):
        return np.array([self.x0 + (x-self.xr[0])/(self.xr[1]-self.xr[0])*(self.x1-self.x0),
                         self.y0 + (y-self.yr[0])/(self.yr[1]-self.yr[0])*(self.y1-self.y0), 0.])

    def curve(self, fn, a, b, color=TEAL, width=4):
        # Straight segments at dense computed samples; no hand-shaped Beziers.
        return VMobject(color=color, stroke_width=width).set_points_as_corners(
            [self.pt(x, float(fn(x))) for x in np.linspace(a, b, 181)])


def egg(x=0, y=0, size=.58):
    return Ellipse(width=size*.78, height=size, stroke_color=WHITE,
                   stroke_width=2, fill_color=WHITE, fill_opacity=.85).move_to([x, y, 0])


def hare(coat=WHITE):
    # One schematic silhouette, deliberately no anatomy/mechanism detail.
    body = Ellipse(width=1.65, height=1.12, color=coat, fill_opacity=1).shift(LEFT*.15)
    head = Circle(.36, color=coat, fill_opacity=1).shift(RIGHT*.67+UP*.42)
    ears = VGroup(*[Ellipse(width=.22, height=.93, color=coat, fill_opacity=1)
                    .rotate(a).move_to([x, 1.02, 0]) for a, x in [(-.18, .5), (.12, .84)]])
    foot = Ellipse(width=.9, height=.24, color=coat, fill_opacity=1).shift(RIGHT*.24+DOWN*.55)
    tail = Circle(.23, color=coat, fill_opacity=1).shift(LEFT*.99+DOWN*.08)
    eye = Dot([.83, .51, 0], radius=.045, color=BG)
    g = VGroup(body, head, ears, foot, tail, eye)
    g.coat = VGroup(body, head, ears, foot, tail)
    return g


def habitat(kind="nest", warmth=ORANGE, snow=True, coat=WHITE, animate=True):
    """Same left-third stage in every scene; schematic habitat, never data."""
    panel = RoundedRectangle(width=3.6, height=5.7, corner_radius=.25,
                             color=TEXT, stroke_width=1.2,
                             fill_color="#19232D", fill_opacity=1).move_to([-4.75, 0, 0])
    ground = Rectangle(width=3.48, height=3.55, stroke_width=0,
                       fill_color=SAND if kind != "forest" else BROWN,
                       fill_opacity=.32).move_to([-4.75, -.97, 0])
    # Intentional scenery inside the habitat panel, not label boxes.
    ground.layout_ok = {"outside"}
    surface = Line([-6.47, .8, 0], [-3.03, .8, 0], color=SAND, stroke_width=4)
    props = VGroup(panel, ground, surface)
    name = {"nest": "Slider turtle nest", "beach": "Great Barrier Reef", "forest": "Montana forest floor"}[kind]
    props.add(label(name, -4.75, 2.59, 26), label("schematic", -4.75, -2.48, 24))
    if kind == "nest":
        bowl = Arc(start_angle=PI, angle=PI, radius=1.3, color=SAND, stroke_width=7)
        bowl.stretch(.7, 1).move_to([-4.75, -1.14, 0])
        eggs = VGroup(*[egg(-5.57+(i%3)*.8, -.67-(i//3)*.73, .78) for i in range(6)])
        props.add(bowl, eggs)
        props.eggs = eggs
    elif kind == "beach":
        cool = Rectangle(width=3.38, height=1.22, stroke_width=0,
                         fill_color=BLUE, fill_opacity=.25).move_to([-4.75, -.05, 0])
        hot = Rectangle(width=3.38, height=1.22, stroke_width=0,
                        fill_color=ORANGE, fill_opacity=.28).move_to([-4.75, -1.36, 0])
        props.add(cool, hot, label("south · cooler", -4.75, -.05, 28, BLUE),
                  label("north · hotter", -4.75, -1.36, 28, ORANGE))
    else:
        surface.set_color(BROWN)
        if snow:
            snowline = Line([-6.42, .83, 0], [-3.08, .83, 0], color=BLUE, stroke_width=17)
            props.add(snowline)
            props.snow = snowline
        h = hare(coat).move_to([-4.75, 1.02, 0])
        # Drawing fills the stage; habitat label remains above the ears.
        h.scale(.83).move_to([-4.75, 1.05, 0])
        props.add(h)
        props.hare = h
        collar = Arc(radius=.29, start_angle=PI*.75, angle=PI*1.25,
                     color=TEAL, stroke_width=5).move_to([-4.22, 1.05, 0])
        props.collar = collar
        # Sparse forest-floor texture is confined below the subject.
        for x, y in [(-5.9,-.4),(-4.6,-.8),(-3.7,-.6),(-5.5,-1.0)]:
            props.add(Line([x-.15,y,0],[x+.15,y+.13,0],color=BROWN,stroke_width=3))
    if kind != "forest":
        phase = ValueTracker(0)
        def ripple(m):
            points = [[x, 1.26+.12*np.sin(3*(x+6.4)-phase.get_value()), 0]
                      for x in np.linspace(-6.35,-3.15,75)]
            m.set_points_as_corners(points)
        wave = VMobject(color=warmth, stroke_width=4)
        ripple(wave)
        if animate:
            def moving_ripple(m, dt):
                phase.increment_value(dt*.65)
                ripple(m)
            wave.add_updater(moving_ripple)
        props.add(wave)
        props.wave = wave
    return props


def thermal_plot():
    p = Plot((-1.15, 6.05, -1.65, 1.8), (0, 2), (23, 34),
             [(0,"0"),(1,"1"),(2,"2")], [(24,"24"),(28,"28"),(32,"32")])
    base = VGroup(p.parts, label("Temperature (°C)",2.4,2.33,32),
                  label("time (days)",2.4,-2.33,28),
                  label("computed daily cycles",2.4,3.38,24))
    pivot = DashedLine(p.pt(0,28.5),p.pt(2,28.5), color=GOLD, stroke_width=2)
    pivot_label = label("constant-temp pivotal ~28.5 °C",2.45,-2.8,26,GOLD)
    cool = p.curve(lambda x: 27+3*np.sin(2*PI*x),0,2,BLUE)
    hot = p.curve(lambda x: 29.5+3*np.sin(2*PI*x),0,2,ORANGE)
    return p, base, pivot, pivot_label, cool, hot


def cycle_strip(warm=False):
    # The five-day example starts on incubation day 20 and returns to cool.
    p = Plot((-1.1, 6.05, 2.65, 3.04), (17,28), (23,34))
    g = VGroup()
    pieces = [(17,20,27,BLUE),(20,25,29.5 if warm else 27,ORANGE if warm else BLUE),(25,28,27,BLUE)]
    for a,b,mean,c in pieces:
        g.add(p.curve(lambda x, mean=mean: mean+3*np.sin(2*PI*x),a,b,c,2.5))
    return g


def heat_plot():
    p = Plot((-1.1, 6.05, -1.62, 1.68), (0,20), (0,100),
             [(v,str(v)) for v in range(0,21,5)], [(v,str(v)) for v in range(0,101,20)])
    ref = DashedLine(p.pt(0,50),p.pt(20,50),color=GOLD,stroke_width=2,dash_length=.1)
    # 50% label has an opaque background, above rather than on the reference.
    threshold = label("50%",5.7,.27,24,GOLD)
    base = VGroup(p.parts, ref, threshold,
                  label("Female hatchlings (%)",2.0,2.2,32),
                  label("heat-wave duration (days)",2.4,-2.27,28),
                  label("computed · Carter et al., 2018",2.4,3.48,24))
    return p, base


def heat_point(p, i, number=True):
    x, y = DAYS[i], FEMALE["LA"][i]
    dot = Dot(p.pt(x,y),radius=.075,color=ORANGE)
    # Keep 0, 95 and 100 labels away from axes and from each other.
    # Review fix: 90/95/100 labels sit ABOVE the LA curve, clear of the SC/IL curves below it.
    dx = [.48,-.45,-.7,.1,.75,-.05][i]
    dy = [.55,.5,.45,.33,.33,.32][i]
    if number:
        return VGroup(dot,label(f"{y}%",p.pt(x,y)[0]+dx,p.pt(x,y)[1]+dy,26,ORANGE))
    return dot


def initial_heat():
    p, base = heat_plot()
    return p, VGroup(base,cycle_strip(True),heat_point(p,0),heat_point(p,1))


def prediction():
    world = habitat(warmth=BLUE,animate=False)
    p, data = initial_heat()
    qx = p.pt(9,0)[0]
    outline = Rectangle(width=.5,height=2.8,color=ORANGE,stroke_width=3).move_to([qx,-.22,0])
    # Review fix: '?' sits low in the bar so the surge arrow tip no longer covers it.
    query = label("?",qx,-.75,40,ORANGE)
    future = VGroup(*[DashedLine(p.pt(x,0),p.pt(x,85),color=ORANGE,stroke_opacity=.35)
                      for x in [12,15,20]])
    # Competing predictions, not claimed measurements or fitted response lines.
    steady = DashedLine(p.pt(5,24),p.pt(9,24*9/5),color=TEXT,stroke_width=2)
    surge = Arrow(p.pt(6.5,28),p.pt(9,78),color=TEAL,buff=.05,stroke_width=4)
    question = label("Predict: at 9 warm days,\nsteady climb or surge?",2.4,-3.12,30)
    unknown = VGroup(outline,query,future,steady,surge)
    return world,p,data,unknown,question


def calendar(pins=False, mismatch=False):
    # Schematic month positions; do not imply measured onset dates.
    months = ["Oct","Nov","Dec","Jan","Feb","Mar","Apr","May","Jun"]
    x0,x1 = -1.3,6.1
    x = lambda m: x0 + m/8*(x1-x0)
    g = VGroup(label("Snow & coat calendar",2.4,3.18,34),
               label("schematic · Mills et al., 2013",2.4,2.58,24))
    for i,m in enumerate(months):
        g.add(label(m,x(i),2.1,24))
    bars = VGroup()
    for y,end,title in [(1.0,6.7,"snowy year"),(-.9,5.3,"early snowmelt")]:
        bars.add(label(title,2.4,y+.48,28),
                 Line([x(0),y,0],[x(8),y,0],color=BROWN,stroke_width=14),
                 Line([x(.8),y,0],[x(end),y,0],color=BLUE,stroke_width=14))
    g.add(bars)
    pins_g = VGroup()
    for y in [1.0,-.9]:
        for m in [.6,5.0]:
            pins_g.add(Line([x(m),y+.2,0],[x(m),y-.36,0],color=GOLD,stroke_width=4),
                       Dot([x(m),y+.2,0],radius=.07,color=GOLD))
        # White bars represent the white-coat period, separate from blue snow bars.
        pins_g.add(Line([x(1.9),y-.32,0],[x(6.6 if y>0 else 6.1),y-.32,0],color=WHITE,stroke_width=9))
    # Review fix: legend so the blue (snow) and white (white coat) bars are named.
    pins_g.add(label("blue: snow",.6,-1.66,26,BLUE),label("white: white coat",4.0,-1.66,26,WHITE))
    if pins:
        g.add(pins_g)
    window = VGroup(Rectangle(width=x(6.1)-x(5.3),height=.66,stroke_width=0,
                              fill_color=RED,fill_opacity=.35).move_to([(x(6.1)+x(5.3))/2,-1.07,0]),
                    label("white hare on bare ground",2.4,-2.3,28,RED))
    if mismatch:
        g.add(window)
    return g,pins_g,window


def response_plot():
    p = Plot((-1.15,6.05,-1.7,1.85),(0,1),(0,42))
    base = VGroup(p.parts,label("Environmental cue",2.4,-2.32,30),
                  label("Phenotype",2.4,2.3,32),
                  label("schematic · inherited response lines",2.4,3.23,24))
    a = p.curve(lambda e:12+24*e,0,1,TEAL,6)
    b = p.curve(lambda e:22+4*e,0,1,WHITE,3)
    return p,base,a,b


class S00Title(TitleCard):
    TITLE = "When the Weather Decides"
    LESSON = "Same Genes, Different Bodies: Environment and Phenotype"

    def construct(self):
        self.add(habitat())
        title = label("When the\nWeather Decides",2.35,.35,48)
        lesson = label("Same Genes, Different Bodies:\nEnvironment and Phenotype",2.35,2.1,26)
        rule = Line([.8,-1.18,0],[3.9,-1.18,0],color=GOLD,stroke_width=4)
        self.play(FadeIn(lesson),FadeIn(title),Create(rule),run_time=.65)
        self.wait(max(.1,self.narration_s-self.elapsed()))


class S01Question(SpokenScene):
    def construct(self):
        world = habitat()
        closeup = egg(2.4,.0,4.7).set_fill(WHITE,opacity=.055)
        # Review fix: name the close-up so the opening frame is not an empty oval.
        egg_name = label("red-eared\nslider egg",2.4,.0,34)
        self.add(world,closeup,egg_name)
        badge = stamp("no sex\nchromosomes",-4.75,1.86,WHITE,28)
        self.at("no sex chromosomes")
        self.play(FadeIn(badge),run_time=.6)
        self.at("Sibling eggs")
        family = Ellipse(width=3.05,height=2.16,color=WHITE,stroke_width=2).move_to([-4.75,-1.02,0])
        siblings = VGroup(*[egg(x,.0,2.65).set_fill(WHITE,opacity=.12) for x in [-.3,2.4,5.1]])
        kin = label("siblings: same parents",2.4,-2.05,30,WHITE)
        self.play(FadeOut(egg_name),run_time=.2)
        self.play(Create(family),ReplacementTransform(closeup,siblings),run_time=.7)
        self.play(FadeIn(kin),run_time=.4)
        self.at("So what decides")
        q = label("No sex chromosomes.\nWhat decides?",2.35,.5,44)
        self.play(FadeOut(siblings),FadeOut(kin),run_time=.2)
        self.play(FadeIn(q,shift=UP*.12),run_time=.7)
        self.finish()


class S02Tsd(SpokenScene):
    def construct(self):
        world = habitat(warmth=BLUE)
        p,base,pivot,pivot_label,cool,hot = thermal_plot()
        self.add(world,base,pivot,pivot_label)
        self.at("Nest temperature")
        self.play(Create(cool),run_time=.9)
        self.play(Create(hot),run_time=.9)
        values = VGroup(label("27.0 ± 3 °C",.0,2.9,28,BLUE),
                        label("29.5 ± 3 °C",4.35,2.9,28,ORANGE))
        self.at("During a sensitive window")
        self.play(FadeIn(values),run_time=.5)
        self.at("warmth shifts gene expression")
        gene = stamp("alters embryonic gene expression",2.4,-3.43,TEAL,28)
        self.play(FadeIn(gene),world.wave.animate.set_color(ORANGE),run_time=.6)
        self.at("Cooler nests produce males")
        male = label("cooler → males",.2,-2.25,28,BLUE)
        self.play(FadeOut(base[2]),run_time=.2)
        self.play(FadeIn(male),run_time=.3)
        self.at("while warmer nests")
        female = label("warmer → females",4.4,-2.25,28,ORANGE)
        self.play(FadeIn(female),run_time=.45)
        self.at("That is temperature")
        title = label("Temperature-dependent\nsex determination",2.4,2.53,30,TEAL)
        self.play(FadeOut(values),FadeOut(base[1]),run_time=.25)
        self.play(FadeIn(title),run_time=.5)
        self.finish()


class S03SplitClutch(SpokenScene):
    def construct(self):
        world = habitat()
        self.add(world)
        self.at("Biologists tested")
        source = label("LA, SC, IL · Carter et al., 2018",2.4,3.15,26)
        title = label("Heat-wave days",2.4,2.5,32)
        bins = VGroup()
        centers = []
        for i,d in enumerate(DAYS):
            x = -1.15+i*1.42
            r = RoundedRectangle(width=1.1,height=3.1,corner_radius=.12,color=ORANGE,
                                 fill_color=ORANGE,fill_opacity=.06).move_to([x,-.1,0])
            bins.add(VGroup(r,label(str(int(d)),x,-2.04,28,ORANGE)))
            centers.append([x,-.1,0])
        self.play(FadeIn(source),FadeIn(title),LaggedStart(*[FadeIn(b) for b in bins],lag_ratio=.12),run_time=1.0)
        ring = Ellipse(width=3.05,height=2.15,color=WHITE).move_to([-4.75,-1.0,0])
        self.play(Create(ring),run_time=.5)
        family = label("one clutch:\nshared parents",-4.75,1.85,28,WHITE)
        self.at("They did not put")
        self.play(FadeIn(family),run_time=.4)
        whole = VGroup(*[egg(-1.32+(i%2)*.3,-.2-(i//2)*.35,.3) for i in range(6)])
        self.play(TransformFromCopy(world.eggs,whole),run_time=.7)
        cross = Cross(whole,stroke_color=RED,stroke_width=5)
        cross.layout_ok = "covered"
        self.play(Create(cross),run_time=.4)
        bad = label("confounded",2.4,1.96,28,RED)
        self.play(FadeIn(bad),run_time=.4)
        self.at("Instead")
        self.play(FadeOut(whole),FadeOut(cross),FadeOut(bad),run_time=.4)
        self.at("they spread each")
        # A fixed random permutation: all bins get one egg from the SAME family.
        distributed = VGroup(*[egg(*centers[j][:2],size=.62) for j in [3,0,5,1,4,2]])
        self.play(LaggedStart(*[TransformFromCopy(world.eggs[i],e) for i,e in enumerate(distributed)],lag_ratio=.12),run_time=1.5)
        self.at("controls for genetic differences")
        final = label("Split-clutch design controls\nfor family genetic differences",2.4,-2.75,30,WHITE)
        self.play(FadeIn(final),run_time=.6)
        self.finish()


class S04HeatwaveStart(SpokenScene):
    def construct(self):
        world = habitat(warmth=BLUE)
        p,base = heat_plot()
        strip = cycle_strip(False)
        self.add(world,base,strip,heat_point(p,0,number=False))
        self.at("Every group started")
        note = label("Louisiana · 19–22 eggs/group",2.4,-3.15,26)
        self.play(FadeIn(note),run_time=.5)
        self.at("Near the start")
        day = label("warm spell\nstarts day 20",-4.75,1.83,26,ORANGE)
        self.play(FadeOut(strip),run_time=.2)
        strip = cycle_strip(True)
        self.play(Create(strip),FadeIn(day),world.wave.animate.set_color(ORANGE),run_time=.7)
        self.at("then cooled again")
        self.play(world.wave.animate.set_color(BLUE),run_time=.6)
        self.at("With no heat wave")
        self.play(FadeIn(heat_point(p,0)),run_time=.6)
        self.at("After a short warm spell")
        self.play(FadeIn(heat_point(p,1)),run_time=.7)
        self.finish()


class S05HeatwaveQuestion(SpokenScene):
    def construct(self):
        world,p,data,unknown,question = prediction()
        self.add(world,data)
        self.at("Now stretch")
        self.play(FadeIn(unknown[:3]),run_time=.7)
        self.at("Will the female share")
        self.play(FadeIn(question),run_time=.6)
        self.at("crawl up")
        self.play(Create(unknown[3]),run_time=.45)
        self.at("surge past half")
        self.play(GrowArrow(unknown[4]),run_time=.6)
        self.finish()


class S06Predict(Scene):
    def construct(self):
        self.camera.background_color = BG
        world,p,data,unknown,question = prediction()
        self.add(world,data,unknown,question)
        # The direct task requests an exactly still five-second question frame.
        self.wait(5)


class S07HeatwaveReveal(SpokenScene):
    def construct(self):
        world,p,data,unknown,question = prediction()
        self.add(world,data,unknown,question)
        self.at("It surges past half")
        self.play(FadeOut(unknown[1:]),FadeOut(question),run_time=.3)
        height = p.pt(9,77)[1]-p.y0
        reveal_bar = Rectangle(width=.5,height=height,color=ORANGE,
                               fill_color=ORANGE,fill_opacity=.65).move_to([p.pt(9,0)[0],p.y0+height/2,0])
        self.play(ReplacementTransform(unknown[0],reveal_bar),FadeIn(heat_point(p,2)),run_time=.65)
        self.at("A moderate warm spell")
        delta = label("24% → 77%\n+53 percentage points\n+220.8% change",2.4,-3.08,26,ORANGE)
        self.play(FadeIn(delta),run_time=.5)
        self.at("With a longer heat wave")
        self.play(FadeOut(delta),LaggedStart(*[FadeIn(heat_point(p,i)) for i in [3,4,5]],lag_ratio=.4),run_time=1.3)
        curve = p.curve(PchipInterpolator(DAYS,FEMALE["LA"]),0,20,TEAL,5)
        self.play(Create(curve),FadeOut(reveal_bar),run_time=.8)
        self.at("South Carolina and Illinois")
        comparisons = VGroup(*[p.curve(PchipInterpolator(DAYS,FEMALE[state]),0,20,TEAL,2).set_stroke(opacity=.55)
                               for state in ["SC","IL"]])
        self.play(LaggedStart(*[Create(c) for c in comparisons],lag_ratio=.25),run_time=1.2)
        names = label("LA · SC · IL\ncomputed monotone interpolation",2.4,-3.1,26,TEAL)
        self.play(FadeIn(names),run_time=.5)
        self.at("Overall")
        self.play(FadeOut(names),run_time=.25)
        conclusion = VGroup(label("No significant population difference",2.4,-2.85,28),
                            label("pooled early eggs: 50% at 7.9 days",2.4,-3.42,26,GOLD))
        self.play(FadeIn(conclusion),run_time=.5)
        self.finish()


class S08GuidingIdea(SpokenScene):
    def construct(self):
        world = habitat()
        self.add(world)
        flow = VGroup(stamp("environmental\ncue",-.4,.6,ORANGE,28),
                      stamp("plastic\nresponse",2.5,.6,TEAL,28),
                      stamp("phenotype",5.3,.6,TEXT,28))
        arrows = VGroup(*[Arrow(flow[i].get_right()+RIGHT*.08,
                               flow[i+1].get_left()+LEFT*.08,buff=0,color=TEXT,
                               max_tip_length_to_length_ratio=.35) for i in range(2)])
        self.at("Here is the catch")
        self.play(FadeIn(flow[0]),run_time=.5)
        self.at("Plastic responses follow environmental cues")
        self.play(GrowArrow(arrows[0]),FadeIn(flow[1]),run_time=.6)
        self.play(GrowArrow(arrows[1]),FadeIn(flow[2]),run_time=.6)
        heading = label("Cues, rather than need",2.4,2.45,36)
        self.play(FadeIn(heading),run_time=.5)
        self.at("When climate shifts faster")
        rail = Line([-.5,1.7,0],[5.7,1.7,0],color=TEXT,stroke_width=2)
        climate = Dot([.3,1.7,0],radius=.12,color=ORANGE)
        climate_name = label("climate",.3,2.0,28,ORANGE)
        self.play(FadeOut(heading),Create(rail),FadeIn(climate),FadeIn(climate_name),run_time=.5)
        self.play(climate.animate.move_to([5.3,1.7,0]),climate_name.animate.move_to([5.3,2.05,0]),run_time=.9)
        self.at("can misfire")
        error = label("misfire",3.8,-.75,40,RED)
        self.play(FadeIn(error),arrows[1].animate.set_color(RED),run_time=.5)
        self.at("The underlying")
        dna = stamp("DNA sequence unchanged",2.4,-2.3,WHITE,30)
        self.play(FadeIn(dna),run_time=.5)
        self.play(FadeOut(world),run_time=.25)
        self.play(FadeIn(habitat("beach")),run_time=.4)
        self.finish()


class S09Reef(SpokenScene):
    def construct(self):
        self.add(habitat("beach"))
        p = Plot((-.95,6.05,-1.95,1.85),(0,100),(0,1),[(v,str(v)) for v in [0,50,100]])
        self.add(label("Green turtles · % female",2.4,3.15,34),
                 label("computed · published Reef data",2.4,2.55,24),p.parts,
                 label("female (%)",2.4,-2.6,28))
        def row(name,value,y,color,text=None):
            length = p.pt(value,0)[0]-p.x0
            r = Rectangle(width=length,height=.27,stroke_width=0,fill_color=color,fill_opacity=.9).move_to([p.x0+length/2,y,0])
            return VGroup(r,label(name,-.95,y+.4,26).align_to(r,LEFT).shift(RIGHT*.08),
                          label(text or f"{value}%",5.35,y+.4,28,color))
        south = row("southern-origin",67,1.45,BLUE,"65–69%")
        # A 65–69% interval, rather than an invented precise southern estimate.
        interval = Line([p.pt(65,0)[0],1.45,0],[p.pt(69,0)[0],1.45,0],color=WHITE,stroke_width=7)
        self.at("Wild beaches")
        self.play(GrowFromEdge(south[0],LEFT),Create(interval),run_time=.8)
        self.at("cooler southern beaches")
        self.play(FadeIn(south[1:]),run_time=.5)
        self.at("From hotter northern beaches")
        north = [row("northern juveniles",99.1,.35,ORANGE),
                 row("northern subadults",99.8,-.65,ORANGE),
                 row("northern adult-sized",86.8,-1.65,ORANGE)]
        for r in north:
            self.play(GrowFromEdge(r[0],LEFT),FadeIn(r[1:]),run_time=.65)
        self.at("Hotter sand")
        self.play(FadeIn(label("consistent with existing plasticity",2.4,-3.28,28,WHITE)),run_time=.5)
        self.at("No genetic change")
        self.play(Indicate(south[0],color=BLUE,scale_factor=1.01),run_time=.6)
        self.finish()


class S10Hares(SpokenScene):
    def construct(self):
        world = habitat("beach")
        self.add(world)
        self.at("Snowshoe hares")
        forest = habitat("forest")
        self.play(FadeOut(world),run_time=.25)
        # Review fix: the data side was empty for the first ~4 s of speech.
        heading = label("Snowshoe hares:\na different cue trap",2.4,.7,40)
        self.play(FadeIn(forest),FadeIn(heading),run_time=.4)
        cal,_,_ = calendar()
        self.at("One genome")
        dna = stamp("one genome",2.4,-2.75,WHITE,30)
        self.play(FadeIn(dna),run_time=.5)
        self.at("white winter coat")
        winter = label("white winter coat",2.4,.7,36,WHITE)
        self.play(FadeOut(heading),run_time=.2)
        self.play(FadeIn(winter),run_time=.5)
        self.at("brown summer coat")
        self.play(FadeOut(winter),forest.hare.coat.animate.set_color(BROWN),
                  FadeOut(forest.snow),run_time=.6)
        summer = label("brown summer coat",2.4,.7,36,BROWN)
        self.play(FadeIn(summer),run_time=.4)
        self.at("In western Montana")
        self.play(FadeOut(summer),FadeOut(dna),FadeIn(cal),run_time=.6)
        self.at("radio collars")
        self.play(Create(forest.collar),run_time=.5)
        radio = label("radio telemetry",-4.75,-1.58,28,TEAL)
        self.play(FadeIn(radio),run_time=.5)
        self.finish()


class S11Mismatch(SpokenScene):
    def construct(self):
        world = habitat("forest",snow=False,coat=BROWN)
        world.add(world.collar)
        cal,pins,window = calendar()
        self.add(world,cal,label("radio telemetry",-4.75,-1.58,28,TEAL))
        self.at("Each year")
        self.play(Create(pins),run_time=.8)
        tag = label("moult start fixed · autumn ~40 days",2.4,-2.22,28,GOLD)
        self.at("nearly the same calendar dates")
        self.play(FadeIn(tag),run_time=.5)
        self.at("Start dates appeared timed")
        hedge = label("consistent with day length;\nnot tested directly",2.4,-3.07,28)
        self.play(FadeIn(hedge),run_time=.5)
        self.at("Only the spring rate")
        self.play(FadeOut(hedge),run_time=.25)
        finish = label("spring finish: 16 days later\nin snowier 2011",2.4,-3.07,28)
        self.play(FadeIn(finish),run_time=.5)
        self.at("Early snowmelt")
        self.play(FadeOut(tag),run_time=.25)
        self.play(FadeIn(window),world.hare.coat.animate.set_color(WHITE),run_time=.5)
        self.finish()


class S12Survival(SpokenScene):
    def construct(self):
        world = habitat("forest",snow=False)
        world.add(world.collar)
        self.add(world,label("Weekly survival (%)",2.4,3.35,34),
                 label("computed · Zimova et al., 2016\nrounded model estimates",2.4,2.65,24))
        # Carry the prior scene's snow/coat mismatch to the top of the data panel.
        mini = VGroup(label("snow",-.55,2.13,26,BLUE),label("coat",-.55,1.74,26,WHITE),
                      Line([.2,2.13,0],[4.0,2.13,0],color=BLUE,stroke_width=9),
                      Line([.2,1.74,0],[5.1,1.74,0],color=WHITE,stroke_width=9),
                      Line([4.0,1.74,0],[5.1,1.74,0],color=RED,stroke_width=12),
                      Line([2.7,1.75,0],[2.7,2.3,0],color=GOLD,stroke_width=3))
        self.add(mini)
        # Full zero baseline: avoid exaggerating the seven-point difference.
        # Review fix: plot top lowered so the 96% label clears the mini coat strip.
        p = Plot((-.65,6.05,-1.9,1.1),(0,3),(0,100),yticks=[(0,"0"),(50,"50"),(100,"100")])
        self.add(p.parts)
        bars = VGroup()
        for i,(name,gap,value,c) in enumerate([("matched",0,96,TEAL),("partial",60,92,ORANGE),("full",100,89,RED)]):
            x = p.pt(i+.5,0)[0]
            y = p.pt(0,value)[1]
            r = Rectangle(width=1.25,height=y-p.y0,stroke_width=0,fill_color=c,fill_opacity=.85).move_to([x,(p.y0+y)/2,0])
            bars.add(VGroup(r,label(f"{value}%",x,y+.27,30,c),
                            label(name,x,-2.3,28),label(f"gap {gap}",x,-2.74,24)))
        self.at("Standing out")
        self.play(GrowFromEdge(bars[0][0],DOWN),FadeIn(bars[0][1:]),run_time=.7)
        self.at("Model estimates")
        sample = label("186 hares · 2 sites · ~3 years",2.4,-3.31,26)
        self.play(FadeIn(sample),run_time=.5)
        self.at("mismatched coats")
        for bar in bars[1:]:
            self.play(GrowFromEdge(bar[0],DOWN),FadeIn(bar[1:]),run_time=.65)
        self.at("If warming stretches mismatch")
        self.play(FadeOut(sample),run_time=.25)
        drop = label("−7 percentage points per week",2.4,-3.35,28,RED)
        # Review fix: computed week bars get a clear stage and a name, not the schematic forest texture.
        texture = VGroup(*world[6:10])
        head = label("computed\n89% per week",-4.75,-.6,26,RED)
        self.play(FadeIn(drop),FadeOut(texture),run_time=.5)
        self.play(FadeIn(head),run_time=.3)
        # Computed consecutive-week products visually show compounding.
        weeks = VGroup()
        for i in range(4):
            x = -5.9+i*.77
            h = .82*(.89**(i+1))
            weeks.add(Rectangle(width=.48,height=h,stroke_width=0,fill_color=RED,fill_opacity=.85)
                      .move_to([x,-1.8+h/2,0]))
        self.play(LaggedStart(*[GrowFromEdge(w,DOWN) for w in weeks],lag_ratio=.2),run_time=.9)
        self.at("compounds")
        self.play(FadeIn(label("weeks →",-4.75,-2.05,26,RED)),run_time=.4)
        self.finish()


class S13Selection(SpokenScene):
    def construct(self):
        world = habitat("forest",snow=False)
        world.add(world.collar)
        p,base,a,b = response_plot()
        self.add(world,base,a)
        self.at("No individual")
        fixed = stamp("one lifetime: fixed line",2.4,-3.1,WHITE,30)
        self.play(FadeIn(fixed),run_time=.5)
        dot = Dot(p.pt(.2,12+24*.2),radius=.12,color=ORANGE)
        self.at("Plasticity works within")
        self.play(FadeIn(dot),run_time=.3)
        self.play(dot.animate.move_to(p.pt(.8,12+24*.8)),run_time=1.2)
        self.at("Across generations")
        self.play(FadeOut(fixed),FadeOut(dot),run_time=.3)
        self.at("heritable variation")
        self.play(Create(b),a.animate.set_stroke(width=3,opacity=.6),run_time=.8)
        variation = label("heritable variation in population",2.4,-3.1,28,WHITE)
        self.play(FadeIn(variation),run_time=.5)
        self.at("Natural selection")
        self.play(FadeOut(variation),run_time=.25)
        # Review fix: the old arrow spanned 0.5 units and its tip and stroke were capped to near-invisible.
        arrow = Arrow(p.pt(.92,22),p.pt(.92,38),color=GREEN,buff=0,stroke_width=7,
                      max_tip_length_to_length_ratio=.3,max_stroke_width_to_length_ratio=10)
        self.play(GrowArrow(arrow),a.animate.set_stroke(color=GREEN,width=7,opacity=1),
                  b.animate.set_stroke(opacity=.3),run_time=.9)
        self.play(FadeIn(label("Selection shifts alleles\nacross generations",2.4,-3.1,30,GREEN)),run_time=.5)
        self.finish()


class S14Idea(SpokenScene):
    def construct(self):
        # A visibly divided habitat: eggs ABOVE, exposed hare BELOW, never a hare in a nest.
        world = habitat(warmth=ORANGE)
        world.remove(world.eggs,world[5],world[3])
        world.add(label("Nest & hare",-4.75,2.59,26),
                  Rectangle(width=3.4,height=1.57,stroke_width=0,fill_color=BROWN,
                            fill_opacity=.35).move_to([-4.75,-1.57,0]),
                  Line([-6.4,-.72,0],[-3.1,-.72,0],color=BROWN,stroke_width=3),
                  VGroup(*[egg(x,.08,.61) for x in [-5.5,-4.75,-4.0]]),
                  hare(WHITE).scale(.6).move_to([-4.75,-1.47,0]))
        self.add(world)
        self.at("So remember")
        self.play(Indicate(world.wave,color=ORANGE,scale_factor=1.01),run_time=.7)
        p = Plot((-.9,5.9,-.6,1.95),(0,20),(0,100))
        curve = p.curve(PchipInterpolator(DAYS,FEMALE["LA"]),0,20,TEAL,5)
        axes = p.parts
        pin = Line([1.3,-1.5,0],[5.65,-1.5,0],color=BLUE,stroke_width=12)
        fixed = Line([3.0,-1.25,0],[3.0,-1.85,0],color=GOLD,stroke_width=5)
        heading = label("Cues can misfire",2.4,3.12,38)
        self.add(heading)
        self.play(Create(axes),Create(curve),run_time=.7)
        self.at("It follows cues")
        self.play(Create(pin),Create(fixed),run_time=.6)
        labels = VGroup(label("computed · turtle response",2.4,2.48,26,TEAL),
                        label("schematic · calendar cue",2.4,-2.18,26,GOLD))
        self.play(FadeIn(labels),run_time=.5)
        self.at("rapid environmental change")
        mismatch = Line([3.2,-1.5,0],[4.7,-1.5,0],color=RED,stroke_width=14)
        self.play(Create(mismatch),run_time=.6)
        self.at("Natural selection across generations")
        self.play(FadeOut(axes),FadeOut(curve),FadeOut(pin),FadeOut(fixed),FadeOut(mismatch),FadeOut(labels),FadeOut(heading),run_time=.4)
        rp,base,a,b = response_plot()
        # Replace the data example with inherited lines before showing selection.
        self.play(FadeIn(base),Create(a),Create(b),run_time=.6)
        # Review fix: the old arrow spanned 0.5 units and its tip and stroke were capped to near-invisible.
        arrow = Arrow(rp.pt(.92,22),rp.pt(.92,38),color=GREEN,buff=0,stroke_width=7,
                      max_tip_length_to_length_ratio=.3,max_stroke_width_to_length_ratio=10)
        self.play(GrowArrow(arrow),a.animate.set_color(GREEN),run_time=.7)
        self.play(FadeIn(label("Selection shifts response lines\nacross generations",2.4,-3.14,30,GREEN)),run_time=.6)
        self.finish()


class S15End(EndCard):
    LINE = "Plasticity follows cues; selection across generations can shift the response line."

    def construct(self):
        hexm = hex_mascot(1.5)
        line = T("Plasticity follows cues;\nselection across generations\ncan shift the response line.",
                 size=38,font=TITLE_FONT)
        sub = T(SITE_HOST,size=24,color=TEAL)
        VGroup(hexm,line,sub).arrange(DOWN,buff=.42)
        self.play(FadeIn(hexm),FadeIn(line),run_time=.6)
        self.play(FadeIn(sub),run_time=.3)
        for _ in range(2):
            self.play(Rotate(hexm.arm,angle=-.55,about_point=hexm.arm.get_start()),
                      rate_func=there_and_back,run_time=.35)
        self.finish()
