import React from "react";
import {
  BarChart,
  COLORS,
  CountdownRing,
  easeInOutCubic,
  easeOutCubic,
  EndCard,
  fadeIn,
  fadeOut,
  fadeWindow,
  FONT,
  FRAME,
  Illustration,
  lerp,
  PredictCard,
  progress,
  SceneFrame,
  StepStrip,
  useScene,
  type BarDatum,
  type SceneMap,
  type StepItem,
} from "../../engine/src";

/** Deep-slate world color matching script.json and media illustrations. */
const STAGE_BG = "#242B35";

/** Consistent semantic color roles across the film. */
const PURPLE = "#A78BFA";
const TEAL = COLORS.accents.teal;
const CORAL = COLORS.accents.coral;
const GOLD = COLORS.accents.gold;
const BLUE = COLORS.accents.blue;
const WHITE = COLORS.ink;

/**
 * Shared tall portrait placement for the silent classmate (`watcher_p3_silent.png` /
 * `watcher_p4_glancing.png`, 864x1152 = 3:4). Fills 90% of the 1080p frame height
 * inside the 5% safe margin and stays pixel-identical across s01->s04 and s12->s13.
 */
const WATCHER_PORTRAIT = {
  x: 110,
  y: 54,
  width: 729,
  height: 972,
  borderRadius: 20,
  border: "2px solid rgba(245, 247, 250, 0.16)",
} as const;

/** Shared glowing GOLD incentive badge (<= 5 words). */
const GoldBadge: React.FC<{
  text: string;
  x?: number;
  right?: number;
  y: number;
  enterAtFrame?: number;
  animateEnter?: boolean;
  opacity?: number;
}> = ({ text, x, right, y, enterAtFrame = 0, animateEnter = true, opacity = 1 }) => {
  const { frame } = useScene();
  const t = animateEnter ? fadeIn(frame, enterAtFrame, 10) : 1;
  const eff = t * opacity;
  if (eff <= 0.005) return null;

  return (
    <div
      data-safe-check="true"
      style={{
        position: "absolute",
        left: right === undefined ? x : undefined,
        right,
        top: y,
        opacity: eff,
        transform: animateEnter ? `translateY(${lerp(-14, 0, easeOutCubic(t))}px)` : undefined,
        backgroundColor: "rgba(31, 37, 48, 0.92)",
        backgroundImage: "linear-gradient(0deg, rgba(242, 193, 78, 0.18), rgba(242, 193, 78, 0.18))",
        border: `2.5px solid ${GOLD}`,
        borderRadius: 999,
        padding: "14px 30px",
        boxShadow: "0 0 26px rgba(242, 193, 78, 0.30)",
        fontSize: FONT.size.label,
        fontWeight: FONT.weight.bold,
        color: GOLD,
        whiteSpace: "nowrap",
        boxSizing: "border-box",
      }}
    >
      {text}
    </div>
  );
};

/**
 * Shared Bandura schematic bar datasets (zero numerals; visibly non-identical
 * heights in both initial and incentive phases).
 */
const BANDURA_INITIAL_BARS: BarDatum[] = [
  { label: "Model rewarded", value: 78, color: "blue", capColor: "gold" },
  { label: "No consequence", value: 70, color: "blue" },
  { label: "Model punished", value: 30, color: "coral" },
];

/**
 * Shared Bandura three-ending panel geometry for s06_bandura_three_endings
 * and s07_initial_imitation.
 */
const BANDURA_PANELS = [
  {
    src: "bandura_p3a_reward.png",
    shortLabel: "Model rewarded",
    s06Label: "Model rewarded",
    color: GOLD,
    x: 96,
  },
  {
    src: "bandura_p3b_none.png",
    shortLabel: "No consequence",
    s06Label: "No consequence",
    color: BLUE,
    x: 682,
  },
  {
    src: "bandura_p3c_punish.png",
    shortLabel: "Model punished",
    s06Label: "Reprimand and punishment",
    color: CORAL,
    x: 1268,
  },
] as const;

const PANEL_WIDTH = 556;

/** Shared blank chalk-outline recall prompt card used in s12_viewer_test and s13_viewer_recall_hold. */
const BoardRecallCard: React.FC<{
  enterAtFrame?: number;
  animateEnter?: boolean;
  pulseAtFrame?: number;
}> = ({ enterAtFrame = 0, animateEnter = true, pulseAtFrame }) => {
  const { frame } = useScene();
  const t = animateEnter ? fadeIn(frame, enterAtFrame, 12) : 1;
  if (t <= 0.005) return null;

  let pulse = 0;
  if (pulseAtFrame !== undefined) {
    const d = frame - pulseAtFrame;
    if (d >= 0 && d <= 32) {
      pulse = Math.sin((d / 32) * Math.PI);
    }
  }

  return (
    <div
      data-safe-check="true"
      style={{
        position: "absolute",
        left: 924,
        top: 256,
        width: 900,
        opacity: t,
        transform: animateEnter ? `translateY(${lerp(14, 0, easeOutCubic(t))}px)` : undefined,
        backgroundColor: COLORS.bgDeep,
        border: `2.5px solid ${WHITE}`,
        borderRadius: 20,
        padding: "40px 44px",
        boxSizing: "border-box",
        display: "flex",
        flexDirection: "column",
        alignItems: "center",
        gap: 32,
      }}
    >
      <div
        style={{
          fontSize: FONT.size.cardTitle,
          fontWeight: FONT.weight.bold,
          color: WHITE,
          textAlign: "center",
          lineHeight: 1.2,
        }}
      >
        What was on the board?
      </div>

      <div
        style={{
          width: "100%",
          padding: "36px 28px",
          borderRadius: 14,
          border: `3px dashed rgba(245, 247, 250, ${(0.72 + 0.28 * pulse).toFixed(2)})`,
          backgroundColor: `rgba(245, 247, 250, ${(0.04 + 0.08 * pulse).toFixed(3)})`,
          boxShadow:
            pulse > 0.02 ? `0 0 ${Math.round(24 * pulse)}px rgba(245, 247, 250, 0.35)` : undefined,
          textAlign: "center",
          fontSize: FONT.size.heading,
          fontWeight: FONT.weight.bold,
          letterSpacing: "0.18em",
          color: WHITE,
          boxSizing: "border-box",
        }}
      >
        ___ ___
      </div>
    </div>
  );
};

/** Shared top split header ("HELD | SHOWN") used in s19_close and s20_close_hold. */
const TopSplitHeader: React.FC<{ opacity: number }> = ({ opacity }) => {
  if (opacity <= 0.005) return null;
  return (
    <div
      data-safe-check="true"
      style={{
        position: "absolute",
        left: 600,
        top: 54,
        width: 720,
        opacity,
        backgroundColor: "rgba(31, 37, 48, 0.88)",
        border: "2px solid rgba(245, 247, 250, 0.22)",
        borderRadius: 16,
        padding: "14px 40px",
        display: "flex",
        alignItems: "center",
        justifyContent: "center",
        gap: 36,
        boxSizing: "border-box",
      }}
    >
      <div
        style={{
          fontSize: FONT.size.cardTitle,
          fontWeight: FONT.weight.bold,
          letterSpacing: "0.06em",
          color: PURPLE,
        }}
      >
        HELD
      </div>
      <div
        data-background="true"
        style={{
          width: 4,
          height: 44,
          borderRadius: 2,
          backgroundColor: WHITE,
        }}
      />
      <div
        style={{
          fontSize: FONT.size.cardTitle,
          fontWeight: FONT.weight.bold,
          letterSpacing: "0.06em",
          color: TEAL,
        }}
      >
        SHOWN
      </div>
    </div>
  );
};

/* ============================================================================
 * s01_setup (11.75s)
 * Beat 1: wide seminar proposal (`seminar_wide_proposal.png`) with TEST FIRST visible.
 * Beat 2 ("sharply rebuked"): cross-fade to `seminar_wide_rebuke.png` (posture carries rebuke).
 * Beat 3 ("A classmate watches silently" / "Did she learn it"): smooth push-in onto
 * silent classmate `watcher_p3_silent.png` filling left 90% height + right-third question.
 * ============================================================================ */
const s01_setup: React.FC = () => {
  const { frame, at } = useScene();

  const fRebuke = at("sharply rebuked");
  const fWatches = at("A classmate watches silently");
  const fDidLearn = at("Did she learn it");

  // Two-step clean transition from wide seminar to tall watcher portrait (no ghost overlap)
  const wideOutT = easeInOutCubic(progress(frame, fWatches - 18, 9));
  const portraitInT = easeInOutCubic(progress(frame, fWatches - 9, 9));
  const wideOpacity = 1 - wideOutT;
  const portraitOpacity = portraitInT;

  const questionAlpha = fadeIn(frame, fDidLearn - 8, 10);

  return (
    <SceneFrame background={STAGE_BG}>
      {wideOpacity > 0.005 ? (
        <Illustration
          poses={[
            { src: "seminar_wide_proposal.png", atFrame: 0 },
            { src: "seminar_wide_rebuke.png", atFrame: fRebuke - 8 },
          ]}
          fullBleed={true}
          crossFadeFrames={8}
          pushIn={0.08}
          pushInRange={[Math.max(0, fWatches - 22), fWatches - 8]}
          pushInOrigin="54% 46%"
          opacity={wideOpacity}
        />
      ) : null}

      {portraitOpacity > 0.005 ? (
        <Illustration
          poses={[{ src: "watcher_p3_silent.png" }]}
          x={WATCHER_PORTRAIT.x}
          y={WATCHER_PORTRAIT.y}
          width={WATCHER_PORTRAIT.width}
          height={WATCHER_PORTRAIT.height}
          borderRadius={WATCHER_PORTRAIT.borderRadius}
          border={WATCHER_PORTRAIT.border}
          opacity={portraitOpacity}
        />
      ) : null}

      {questionAlpha > 0.01 ? (
        <div
          data-safe-check="true"
          style={{
            position: "absolute",
            left: 940,
            top: 472,
            width: 860,
            opacity: questionAlpha,
            transform: `translateY(${lerp(12, 0, easeOutCubic(questionAlpha))}px)`,
            fontSize: FONT.size.heading,
            fontWeight: FONT.weight.bold,
            color: WHITE,
            lineHeight: 1.2,
          }}
        >
          Did she learn it?
        </div>
      ) : null}
    </SceneFrame>
  );
};

/* ============================================================================
 * s02_title_hold (1.5s silent)
 * Hold calmly on watcher Pose 3; "Did she learn it?" fades away; crisp white
 * "The Silent Watcher" fades into upper right third. No countdown ring.
 * ============================================================================ */
const s02_title_hold: React.FC = () => {
  const { frame } = useScene();

  const questionFadeOut = fadeOut(frame, 2, 12);
  const titleAlpha = fadeIn(frame, 10, 12);

  return (
    <SceneFrame background={STAGE_BG}>
      <Illustration
        poses={[{ src: "watcher_p3_silent.png" }]}
        x={WATCHER_PORTRAIT.x}
        y={WATCHER_PORTRAIT.y}
        width={WATCHER_PORTRAIT.width}
        height={WATCHER_PORTRAIT.height}
        borderRadius={WATCHER_PORTRAIT.borderRadius}
        border={WATCHER_PORTRAIT.border}
      />

      {questionFadeOut > 0.01 ? (
        <div
          data-safe-check="true"
          style={{
            position: "absolute",
            left: 940,
            top: 472,
            width: 860,
            opacity: questionFadeOut,
            fontSize: FONT.size.heading,
            fontWeight: FONT.weight.bold,
            color: WHITE,
            lineHeight: 1.2,
          }}
        >
          Did she learn it?
        </div>
      ) : null}

      {titleAlpha > 0.01 ? (
        <div
          data-safe-check="true"
          style={{
            position: "absolute",
            left: 940,
            top: 230,
            width: 880,
            opacity: titleAlpha,
            transform: `translateY(${lerp(10, 0, easeOutCubic(titleAlpha))}px)`,
            fontSize: FONT.size.title,
            fontWeight: FONT.weight.bold,
            color: WHITE,
            letterSpacing: "-0.02em",
            lineHeight: 1.15,
          }}
        >
          The Silent Watcher
        </div>
      ) : null}
    </SceneFrame>
  );
};

/* ============================================================================
 * s03_commit_prompt (10.325s)
 * Beat 1 ("Commit, yes or no"): white-bordered card on right ("Did she learn it?" + YES / NO).
 * Beat 2 ("Silence looks identical"): pulse both pills together softly in white.
 * Beat 3 ("only not showing it"): cross-fade classmate Pose 3 -> Pose 4 (glancing at notebook).
 * ============================================================================ */
const s03_commit_prompt: React.FC = () => {
  const { at } = useScene();

  const fCommit = at("Commit, yes or no");
  const fIdentical = at("Silence looks identical");
  const fNotShowing = at("only not showing it");

  return (
    <SceneFrame background={STAGE_BG}>
      <Illustration
        poses={[
          { src: "watcher_p3_silent.png", atFrame: 0 },
          { src: "watcher_p4_glancing.png", atFrame: fNotShowing - 8 },
        ]}
        crossFadeFrames={8}
        x={WATCHER_PORTRAIT.x}
        y={WATCHER_PORTRAIT.y}
        width={WATCHER_PORTRAIT.width}
        height={WATCHER_PORTRAIT.height}
        borderRadius={WATCHER_PORTRAIT.borderRadius}
        border={WATCHER_PORTRAIT.border}
      />

      <PredictCard
        question="Did she learn it?"
        options={["YES", "NO"]}
        optionAccents={["white", "white"]}
        borderColor={WHITE}
        enterAtFrame={fCommit - 8}
        pulseAtFrames={[fIdentical - 4]}
        x={924}
        y={280}
        width={900}
      />
    </SceneFrame>
  );
};

/* ============================================================================
 * s04_commit_hold (4.0s silent)
 * Try-along 1: hold watcher Pose 4 + unhighlighted YES/NO card + prominent
 * crisp white 4-second countdown ring beside/below the card.
 * ============================================================================ */
const s04_commit_hold: React.FC = () => {
  return (
    <SceneFrame background={STAGE_BG}>
      <Illustration
        poses={[{ src: "watcher_p4_glancing.png" }]}
        x={WATCHER_PORTRAIT.x}
        y={WATCHER_PORTRAIT.y}
        width={WATCHER_PORTRAIT.width}
        height={WATCHER_PORTRAIT.height}
        borderRadius={WATCHER_PORTRAIT.borderRadius}
        border={WATCHER_PORTRAIT.border}
      />

      <PredictCard
        question="Did she learn it?"
        options={["YES", "NO"]}
        optionAccents={["white", "white"]}
        borderColor={WHITE}
        animateEnter={false}
        x={924}
        y={280}
        width={900}
      />

      <CountdownRing
        durationSec={4.0}
        x={1322}
        y={640}
        size={104}
        strokeWidth={7}
        color={WHITE}
      />
    </SceneFrame>
  );
};

/* ============================================================================
 * s05_bandura_setup (10.5s)
 * Beat 1: large framed classroom viewing screen with "Bandura, 1965" above and
 * seated child rear-view in lower-left foreground; Pose 1 inside screen.
 * Beat 2 ("1965 film study"): cross-fade inside screen to Pose 2 (striking Bobo doll)
 * and fade in crisp white label "Filmed model" beneath the screen.
 * ============================================================================ */
const s05_bandura_setup: React.FC = () => {
  const { frame, at } = useScene();

  const fObs = at("observational learning");
  const fBandura = at("Albert Bandura");
  const fFilmStudy = at("1965 film study");

  const headerAlpha = fadeIn(frame, Math.max(0, fObs - 12), 10);
  const headerGlow = fadeWindow(frame, fBandura - 6, fBandura + 24, 8, 12);
  const filmedLabelAlpha = fadeIn(frame, fFilmStudy - 8, 10);

  return (
    <SceneFrame background={STAGE_BG}>
      {/* Crisp white header */}
      <div
        data-safe-check="true"
        style={{
          position: "absolute",
          left: FRAME.safeMarginX,
          top: 54,
          width: FRAME.safeWidth,
          textAlign: "center",
          fontSize: FONT.size.cardTitle,
          fontWeight: FONT.weight.bold,
          color: WHITE,
          opacity: Math.max(0.92, headerAlpha),
          textShadow: headerGlow > 0.02 ? `0 0 ${Math.round(20 * headerGlow)}px rgba(245, 247, 250, 0.55)` : undefined,
        }}
      >
        Bandura, 1965
      </div>

      {/* Large framed classroom viewing screen (72% of frame height, clear of seated child) */}
      <Illustration
        poses={[
          { src: "bandura_p1_stand.png", atFrame: 0 },
          { src: "bandura_p2_tilt.png", atFrame: fFilmStudy - 8 },
        ]}
        crossFadeFrames={8}
        pushIn={0.03}
        pushInOrigin="58% 50%"
        x={444}
        y={132}
        width={1380}
        height={776}
        borderRadius={18}
        border="3px solid rgba(245, 247, 250, 0.72)"
        boxShadow="0 18px 44px rgba(0, 0, 0, 0.42)"
      />

      {/* Neutral rear-view seated child in lower-left foreground (unobstructed gap beside screen) */}
      <Illustration
        poses={[{ src: "bandura_child_rear.png" }]}
        x={96}
        y={590}
        width={324}
        height={432}
        borderRadius={18}
        border="2px solid rgba(245, 247, 250, 0.22)"
        boxShadow="0 12px 32px rgba(0, 0, 0, 0.45)"
      />

      {/* Crisp white label centered directly beneath the viewing screen */}
      {filmedLabelAlpha > 0.01 ? (
        <div
          data-safe-check="true"
          style={{
            position: "absolute",
            left: 444,
            top: 944,
            width: 1380,
            textAlign: "center",
            opacity: filmedLabelAlpha,
            transform: `translateY(${lerp(8, 0, easeOutCubic(filmedLabelAlpha))}px)`,
            fontSize: FONT.size.body,
            fontWeight: FONT.weight.semibold,
            color: WHITE,
          }}
        >
          Filmed model
        </div>
      ) : null}
    </SceneFrame>
  );
};

/* ============================================================================
 * s06_bandura_three_endings (10.225s)
 * Keep "Bandura, 1965" at top; three large side-by-side framed film screens across
 * upper area with identical neutral rear-view seated child before each screen.
 * Illuminate Rewarded (GOLD), No consequence (BLUE), and Punished (CORAL, with
 * required fact-check label "Reprimand and physical punishment") on exact cues.
 * ============================================================================ */
const s06_bandura_three_endings: React.FC = () => {
  const { frame, at } = useScene();

  const fThreeEndings = at("Three endings followed");
  const fReward = at("praise and treats");
  const fNone = at("no consequence");
  const fPunish = at("or punishment");

  const panelCues = [fReward - 8, fNone - 8, fPunish - 8];
  const readyBoost = fadeIn(frame, fThreeEndings - 8, 10);

  return (
    <SceneFrame background={STAGE_BG}>
      {/* Header */}
      <div
        data-safe-check="true"
        style={{
          position: "absolute",
          left: FRAME.safeMarginX,
          top: 54,
          width: FRAME.safeWidth,
          textAlign: "center",
          fontSize: FONT.size.cardTitle,
          fontWeight: FONT.weight.bold,
          color: WHITE,
        }}
      >
        Bandura, 1965
      </div>

      {BANDURA_PANELS.map((panel, idx) => {
        const litT = fadeIn(frame, panelCues[idx], 10);
        const isLit = litT > 0.1;
        const borderCol = isLit
          ? panel.color
          : readyBoost > 0.1
          ? "rgba(245, 247, 250, 0.42)"
          : "rgba(245, 247, 250, 0.22)";

        return (
          <React.Fragment key={panel.src}>
            {/* Framed film screen (large cover crop showing characters & Bobo doll clearly) */}
            <Illustration
              poses={[
                { src: "bandura_p2_tilt.png", atFrame: 0 },
                { src: panel.src, atFrame: panelCues[idx] },
              ]}
              crossFadeFrames={8}
              fit="cover"
              objectPosition="50% 50%"
              x={panel.x}
              y={132}
              width={PANEL_WIDTH}
              height={396}
              opacity={lerp(0.45 + 0.15 * readyBoost, 1, litT)}
              borderRadius={16}
              border={`4px solid ${borderCol}`}
              boxShadow={isLit ? `0 0 28px ${panel.color}44` : undefined}
            />

            {/* Panel label (>= 36px, exact fact-check label on punished panel) */}
            {litT > 0.01 ? (
              <div
                data-safe-check="true"
                style={{
                  position: "absolute",
                  left: panel.x,
                  top: 544,
                  width: PANEL_WIDTH,
                  opacity: litT,
                  transform: `translateY(${lerp(8, 0, easeOutCubic(litT))}px)`,
                  textAlign: "center",
                  fontSize: FONT.size.label,
                  fontWeight: FONT.weight.bold,
                  color: panel.color,
                  lineHeight: 1.2,
                }}
              >
                {panel.s06Label}
              </div>
            ) : null}

            {/* Identical neutral rear-view seated child silhouette beneath each screen */}
            <Illustration
              poses={[{ src: "bandura_child_rear.png" }]}
              x={panel.x + Math.round((PANEL_WIDTH - 264) / 2)}
              y={666}
              width={264}
              height={352}
              borderRadius={14}
              border="2px solid rgba(245, 247, 250, 0.14)"
            />
          </React.Fragment>
        );
      })}
    </SceneFrame>
  );
};

/* ============================================================================
 * s07_initial_imitation (9.525s)
 * Three framed film-ending screens across upper row directly over clean schematic
 * bar chart (zero numerals, "Schematic, no values" lower-left).
 * Beat 1 ("copied less at first"): bars rise (Punished sits lower in CORAL).
 * Beat 2 ("vicarious punishment"): underline Model punished panel in CORAL and
 * fade in crisp CORAL label "Vicarious punishment" above/beside lower bar.
 * ============================================================================ */
const s07_initial_imitation: React.FC = () => {
  const { frame, at } = useScene();

  const fCopiedLess = at("copied less at first");
  const fVicarious = at("vicarious punishment");

  const vicAlpha = fadeIn(frame, fVicarious - 8, 10);

  const compactW = 428;
  const compactH = 240;
  // Exact column centers of the 3 bars below (x=96, w=1728, pad=92, barMaxW=280, gap=30)
  const panelXs = [221, 746, 1271] as const;

  return (
    <SceneFrame background={STAGE_BG}>
      {/* Upper row of three framed film-ending screens (exact 16:9, pixel-aligned above bars) */}
      {BANDURA_PANELS.map((panel, idx) => (
        <Illustration
          key={panel.src}
          poses={[{ src: panel.src }]}
          fit="cover"
          objectPosition="50% 50%"
          x={panelXs[idx]}
          y={54}
          width={compactW}
          height={compactH}
          borderRadius={14}
          border={`3.5px solid ${panel.color}`}
        />
      ))}

      {/* CORAL underline under Model punished panel on "vicarious punishment" */}
      {vicAlpha > 0.01 ? (
        <div
          data-safe-check="true"
          style={{
            position: "absolute",
            left: panelXs[2],
            top: 302,
            width: compactW,
            height: 7,
            borderRadius: 4,
            backgroundColor: CORAL,
            boxShadow: `0 0 20px ${CORAL}`,
            opacity: vicAlpha,
          }}
        />
      ) : null}

      {/* Large schematic bar chart filling > 65% of frame height (plot area > 50% of 1080p) */}
      <BarChart
        bars={BANDURA_INITIAL_BARS}
        maxValue={100}
        schematic={true}
        schematicLabel="Schematic, no values"
        schematicPosition="bottom-left"
        enterAtFrame={fCopiedLess - 8}
        x={96}
        y={314}
        width={1728}
        height={712}
        barMaxWidth={280}
        barGap={30}
        horizontalPadding={92}
      />

      {/* Crisp CORAL label "Vicarious punishment" centered squarely above the shorter right bar */}
      {vicAlpha > 0.01 ? (
        <div
          data-safe-check="true"
          style={{
            position: "absolute",
            left: 1195,
            top: 632,
            width: 580,
            textAlign: "center",
            opacity: vicAlpha,
            transform: `translateY(${lerp(10, 0, easeOutCubic(vicAlpha))}px)`,
            fontSize: FONT.size.body,
            fontWeight: FONT.weight.bold,
            color: CORAL,
          }}
        >
          Vicarious punishment
        </div>
      ) : null}
    </SceneFrame>
  );
};

/* ============================================================================
 * s08_predict_question (9.25s)
 * Beat 1 ("offered rewards"): frozen schematic bar chart on left half + glowing
 * GOLD badge "Rewards offered" above it.
 * Beat 2 ("Does the punished model group"): white-bordered Predict card on right
 * half ("Catches up" / "Still lags"). Bars stay frozen, answer concealed.
 * ============================================================================ */
const s08_predict_question: React.FC = () => {
  const { at } = useScene();

  const fRewards = at("offered rewards");
  const fAsk = at("Does the punished model group");

  return (
    <SceneFrame background={STAGE_BG}>
      <GoldBadge text="Rewards offered" x={96} y={62} enterAtFrame={fRewards - 8} />

      <BarChart
        bars={BANDURA_INITIAL_BARS}
        maxValue={100}
        schematic={true}
        schematicLabel="Schematic, no values"
        schematicPosition="bottom-left"
        animateEnter={false}
        x={96}
        y={154}
        width={840}
        height={872}
        barMaxWidth={200}
        barGap={24}
        horizontalPadding={12}
      />

      <PredictCard
        question="Predict"
        options={["Catches up", "Still lags"]}
        optionAccents={["white", "white"]}
        borderColor={WHITE}
        enterAtFrame={fAsk - 8}
        x={996}
        y={280}
        width={828}
      />
    </SceneFrame>
  );
};

/* ============================================================================
 * s09_predict_hold (5.0s silent)
 * Exact 5-second predict pause: hold frozen chart + GOLD badge + Predict card +
 * prominent crisp white 5-second countdown ring beside/below the card.
 * ============================================================================ */
const s09_predict_hold: React.FC = () => {
  return (
    <SceneFrame background={STAGE_BG}>
      <GoldBadge text="Rewards offered" x={96} y={62} animateEnter={false} />

      <BarChart
        bars={BANDURA_INITIAL_BARS}
        maxValue={100}
        schematic={true}
        schematicLabel="Schematic, no values"
        schematicPosition="bottom-left"
        animateEnter={false}
        x={96}
        y={154}
        width={840}
        height={872}
        barMaxWidth={200}
        barGap={24}
        horizontalPadding={12}
      />

      <PredictCard
        question="Predict"
        options={["Catches up", "Still lags"]}
        optionAccents={["white", "white"]}
        borderColor={WHITE}
        animateEnter={false}
        x={996}
        y={280}
        width={828}
      />

      <CountdownRing
        durationSec={5.0}
        x={1358}
        y={640}
        size={104}
        strokeWidth={7}
        color={WHITE}
      />
    </SceneFrame>
  );
};

/* ============================================================================
 * s10_turn_reveal (10.45s)
 * Beat 1 ("Once incentives appeared" / "no longer differed reliably"): centered
 * schematic chart transitions all three bars smoothly upward to higher, near-equal,
 * visibly non-identical heights (Punished shifts CORAL -> TEAL-capped BLUE);
 * display "No longer differed reliably" above and compact CORAL/PURPLE tags below.
 * Beat 2 ("Watching splits in two" / "held and shown"): fade chart away, drop
 * vertical white divider, reveal bold PURPLE "HELD" and bold TEAL "SHOWN".
 * ============================================================================ */
const s10_turn_reveal: React.FC = () => {
  const { frame, at } = useScene();

  const fIncentives = at("Once incentives appeared");
  const fNoDiff = at("no longer differed reliably");
  const fSplit = at("Watching splits in two");
  const fHeldShown = at("held and shown");

  const chartFadeOut = fadeOut(frame, fSplit - 12, 10);
  const headlineAlpha = fadeIn(frame, fNoDiff - 8, 10) * chartFadeOut;

  const divProgress = progress(frame, fSplit - 6, 14);
  const divH = Math.round(864 * easeOutCubic(divProgress));
  const heldShownAlpha = fadeIn(frame, fHeldShown - 8, 10);

  const revealBars: BarDatum[] = [
    {
      label: "Model rewarded",
      value: 78,
      targetValue: 94,
      changeAtFrame: fIncentives - 8,
      changeDurationFrames: 24,
      color: "blue",
      capColor: "gold",
      targetCapColor: "gold",
    },
    {
      label: "No consequence",
      value: 70,
      targetValue: 88,
      changeAtFrame: fIncentives - 8,
      changeDurationFrames: 24,
      color: "blue",
    },
    {
      label: "Model punished",
      value: 30,
      targetValue: 82,
      changeAtFrame: fIncentives - 8,
      changeDurationFrames: 24,
      color: "coral",
      targetColor: "blue",
      targetCapColor: "teal",
    },
  ];

  return (
    <SceneFrame background={STAGE_BG}>
      {/* Beat 1: Centered schematic bar chart + tags */}
      {chartFadeOut > 0.01 ? (
        <div style={{ position: "absolute", inset: 0, opacity: chartFadeOut }}>
          <GoldBadge
            text="Rewards offered"
            right={FRAME.safeMarginX}
            y={56}
            animateEnter={false}
            opacity={chartFadeOut}
          />

          {headlineAlpha > 0.01 ? (
            <div
              data-safe-check="true"
              style={{
                position: "absolute",
                left: 160,
                top: 64,
                width: 1180,
                opacity: headlineAlpha,
                transform: `translateY(${lerp(8, 0, easeOutCubic(headlineAlpha))}px)`,
                fontSize: FONT.size.cardTitle,
                fontWeight: FONT.weight.bold,
                color: WHITE,
              }}
            >
              No longer differed reliably
            </div>
          ) : null}

          <BarChart
            bars={revealBars}
            maxValue={100}
            schematic={true}
            schematicLabel="Schematic, no values"
            schematicPosition="bottom-left"
            animateEnter={false}
            x={160}
            y={152}
            width={1600}
            height={790}
            barMaxWidth={280}
            barGap={64}
            horizontalPadding={100}
          />

          {/* Compact outcome tags below baseline (aligned cleanly to right of Schematic note) */}
          {headlineAlpha > 0.01 ? (
            <div
              data-safe-check="true"
              style={{
                position: "absolute",
                left: 840,
                top: 948,
                width: 920,
                opacity: headlineAlpha,
                display: "flex",
                justifyContent: "flex-end",
                gap: 24,
              }}
            >
              <div
                style={{
                  backgroundColor: "rgba(240, 100, 100, 0.14)",
                  border: `2px solid ${CORAL}`,
                  borderRadius: 999,
                  padding: "8px 24px",
                  fontSize: FONT.size.label,
                  fontWeight: FONT.weight.semibold,
                  color: CORAL,
                  whiteSpace: "nowrap",
                }}
              >
                Initially copied less
              </div>
              <div
                style={{
                  backgroundColor: "rgba(167, 139, 250, 0.16)",
                  border: `2px solid ${PURPLE}`,
                  borderRadius: 999,
                  padding: "8px 24px",
                  fontSize: FONT.size.label,
                  fontWeight: FONT.weight.semibold,
                  color: PURPLE,
                  whiteSpace: "nowrap",
                }}
              >
                Learning revealed
              </div>
            </div>
          ) : null}
        </div>
      ) : null}

      {/* Beat 2: Vertical white divider + HELD / SHOWN split */}
      {divH > 1 ? (
        <div
          data-background="true"
          style={{
            position: "absolute",
            left: FRAME.width / 2 - 2,
            top: 108,
            width: 4,
            height: divH,
            borderRadius: 2,
            backgroundColor: "rgba(245, 247, 250, 0.82)",
          }}
        />
      ) : null}

      {heldShownAlpha > 0.01 ? (
        <>
          <div
            data-safe-check="true"
            style={{
              position: "absolute",
              left: FRAME.safeMarginX,
              top: 230,
              width: 824,
              textAlign: "center",
              opacity: heldShownAlpha,
              transform: `translateY(${lerp(12, 0, easeOutCubic(heldShownAlpha))}px)`,
              fontSize: FONT.size.title,
              fontWeight: FONT.weight.bold,
              letterSpacing: "0.06em",
              color: PURPLE,
            }}
          >
            HELD
          </div>
          <div
            data-safe-check="true"
            style={{
              position: "absolute",
              left: FRAME.width / 2 + 40,
              top: 230,
              width: 824,
              textAlign: "center",
              opacity: heldShownAlpha,
              transform: `translateY(${lerp(12, 0, easeOutCubic(heldShownAlpha))}px)`,
              fontSize: FONT.size.title,
              fontWeight: FONT.weight.bold,
              letterSpacing: "0.06em",
              color: TEAL,
            }}
          >
            SHOWN
          </div>
        </>
      ) : null}
    </SceneFrame>
  );
};

/* ============================================================================
 * s11_acq_perf (13.275s)
 * Hold centered vertical divider + HELD (PURPLE) / SHOWN (TEAL).
 * Beat 1 ("Acquisition"): fade in PURPLE "Acquisition" + "Picked up and stored".
 * Beat 2 ("Performance"): fade in TEAL "Performance" + "Actually shown".
 * Beat 3 ("suppress performance"): sweep translucent CORAL bar across Performance
 * while Acquisition glows steadily in PURPLE.
 * ============================================================================ */
const s11_acq_perf: React.FC = () => {
  const { frame, at } = useScene();

  const fAcq = at("Acquisition");
  const fPerf = at("Performance");
  const fSuppress = at("suppress performance");

  const acqAlpha = fadeIn(frame, fAcq - 8, 12);
  const perfAlpha = fadeIn(frame, fPerf - 8, 12);
  const suppressT = easeOutCubic(progress(frame, fSuppress - 8, 16));
  const acqGlow = fadeIn(frame, fSuppress - 8, 12);

  return (
    <SceneFrame background={STAGE_BG}>
      {/* Centered vertical white divider (pixel-matched with end of s10) */}
      <div
        data-background="true"
        style={{
          position: "absolute",
          left: FRAME.width / 2 - 2,
          top: 108,
          width: 4,
          height: 864,
          borderRadius: 2,
          backgroundColor: "rgba(245, 247, 250, 0.82)",
        }}
      />

      {/* Left: HELD + Acquisition */}
      <div
        data-safe-check="true"
        style={{
          position: "absolute",
          left: FRAME.safeMarginX,
          top: 230,
          width: 824,
          textAlign: "center",
          fontSize: FONT.size.title,
          fontWeight: FONT.weight.bold,
          letterSpacing: "0.06em",
          color: PURPLE,
        }}
      >
        HELD
      </div>

      {acqAlpha > 0.01 ? (
        <div
          data-safe-check="true"
          style={{
            position: "absolute",
            left: 160,
            top: 420,
            width: 696,
            opacity: acqAlpha,
            transform: `translateY(${lerp(14, 0, easeOutCubic(acqAlpha))}px)`,
            backgroundColor: "rgba(167, 139, 250, 0.14)",
            border: `3px solid ${PURPLE}`,
            borderRadius: 20,
            padding: "42px 36px",
            boxShadow:
              acqGlow > 0.02
                ? `0 0 ${Math.round(36 * acqGlow)}px rgba(167, 139, 250, 0.55)`
                : undefined,
            textAlign: "center",
            boxSizing: "border-box",
          }}
        >
          <div
            style={{
              fontSize: FONT.size.heading,
              fontWeight: FONT.weight.bold,
              color: PURPLE,
              lineHeight: 1.15,
            }}
          >
            Acquisition
          </div>
          <div
            style={{
              marginTop: 22,
              fontSize: FONT.size.body,
              fontWeight: FONT.weight.medium,
              color: WHITE,
              lineHeight: 1.25,
            }}
          >
            Picked up and stored
          </div>
        </div>
      ) : null}

      {/* Right: SHOWN + Performance */}
      <div
        data-safe-check="true"
        style={{
          position: "absolute",
          left: FRAME.width / 2 + 40,
          top: 230,
          width: 824,
          textAlign: "center",
          fontSize: FONT.size.title,
          fontWeight: FONT.weight.bold,
          letterSpacing: "0.06em",
          color: TEAL,
        }}
      >
        SHOWN
      </div>

      {perfAlpha > 0.01 ? (
        <div
          data-safe-check="true"
          style={{
            position: "absolute",
            left: FRAME.width / 2 + 104,
            top: 420,
            width: 696,
            opacity: perfAlpha,
            transform: `translateY(${lerp(14, 0, easeOutCubic(perfAlpha))}px)`,
            backgroundColor: "rgba(46, 196, 182, 0.14)",
            border: `3px solid ${TEAL}`,
            borderRadius: 20,
            padding: "42px 36px",
            textAlign: "center",
            boxSizing: "border-box",
            overflow: "hidden",
          }}
        >
          <div
            style={{
              fontSize: FONT.size.heading,
              fontWeight: FONT.weight.bold,
              color: TEAL,
              lineHeight: 1.15,
              opacity: lerp(1, 0.58, suppressT),
            }}
          >
            Performance
          </div>
          <div
            style={{
              marginTop: 22,
              fontSize: FONT.size.body,
              fontWeight: FONT.weight.medium,
              color: WHITE,
              lineHeight: 1.25,
              opacity: lerp(1, 0.58, suppressT),
            }}
          >
            Actually shown
          </div>

          {/* Translucent CORAL suppression bar sweeping across Performance */}
          {suppressT > 0.01 ? (
            <div
              data-background="true"
              style={{
                position: "absolute",
                left: 28,
                top: 68,
                width: `${(suppressT * 92).toFixed(1)}%`,
                height: 22,
                borderRadius: 11,
                backgroundColor: "rgba(240, 100, 100, 0.58)",
                boxShadow: `0 0 24px ${CORAL}`,
              }}
            />
          ) : null}
        </div>
      ) : null}
    </SceneFrame>
  );
};

/* ============================================================================
 * s12_viewer_test (9.7s)
 * Beat 1: silent classmate Pose 3 filling left 90% height (whiteboard out of frame).
 * Beat 2 ("Try a quick check" / "What two words were on the board"): slide clean
 * white-bordered prompt card into right half ("What was on the board?" + "___ ___").
 * ============================================================================ */
const s12_viewer_test: React.FC = () => {
  const { at } = useScene();

  const fCheck = at("Try a quick check");
  const fTwoWords = at("What two words were on the board");

  return (
    <SceneFrame background={STAGE_BG}>
      <Illustration
        poses={[{ src: "watcher_p3_silent.png" }]}
        x={WATCHER_PORTRAIT.x}
        y={WATCHER_PORTRAIT.y}
        width={WATCHER_PORTRAIT.width}
        height={WATCHER_PORTRAIT.height}
        borderRadius={WATCHER_PORTRAIT.borderRadius}
        border={WATCHER_PORTRAIT.border}
      />

      <BoardRecallCard enterAtFrame={fCheck - 8} pulseAtFrame={fTwoWords - 6} />
    </SceneFrame>
  );
};

/* ============================================================================
 * s13_viewer_recall_hold (3.5s silent)
 * Viewer payoff pause: hold silent classmate Pose 3 + blank chalk-outline card +
 * prominent crisp white 3.5-second countdown ring beside/below the card.
 * ============================================================================ */
const s13_viewer_recall_hold: React.FC = () => {
  return (
    <SceneFrame background={STAGE_BG}>
      <Illustration
        poses={[{ src: "watcher_p3_silent.png" }]}
        x={WATCHER_PORTRAIT.x}
        y={WATCHER_PORTRAIT.y}
        width={WATCHER_PORTRAIT.width}
        height={WATCHER_PORTRAIT.height}
        borderRadius={WATCHER_PORTRAIT.borderRadius}
        border={WATCHER_PORTRAIT.border}
      />

      <BoardRecallCard animateEnter={false} />

      <CountdownRing
        durationSec={3.5}
        x={1322}
        y={650}
        size={104}
        strokeWidth={7}
        color={WHITE}
      />
    </SceneFrame>
  );
};

/* ============================================================================
 * s14_viewer_reveal_steps (11.375s)
 * Beat 1 ("Test first"): wide seminar room bringing back the dark whiteboard,
 * lighting the chalk box "TEST FIRST" brightly in PURPLE ("HELD").
 * Beat 2 ("Noticing was attention"): PURPLE tile "Attention" (sublabel "Noticing").
 * Beat 3 ("Storing was retention"): PURPLE tile "Retention" (sublabel "Storing").
 * ============================================================================ */
const s14_viewer_reveal_steps: React.FC = () => {
  const { frame, at } = useScene();

  const fTestFirst = at("Test first");
  const fAttention = at("Noticing was attention");
  const fRetention = at("Storing was retention");

  const boardGlowAlpha = fadeIn(frame, fTestFirst - 8, 10);
  const stripEnter = fAttention - 8;

  const heldSteps: StepItem[] = [
    {
      label: "Attention",
      sublabel: "Noticing",
      atFrame: fAttention - 8,
      showSlotBefore: false,
      accent: "purple",
      visualState: "bright",
    },
    {
      label: "Retention",
      sublabel: "Storing",
      atFrame: fRetention - 8,
      showSlotBefore: false,
      accent: "purple",
      visualState: "bright",
    },
  ];

  return (
    <SceneFrame background={STAGE_BG}>
      {/* Full-bleed wide seminar room */}
      <Illustration poses={[{ src: "seminar_wide_quiet.png" }]} fullBleed={true} />

      {/* Glowing PURPLE highlight hugging the chalk box TEST FIRST (measured x=371..826, y=178..310) */}
      {boardGlowAlpha > 0.01 ? (
        <>
          <div
            data-background="true"
            style={{
              position: "absolute",
              left: 363,
              top: 170,
              width: 471,
              height: 148,
              borderRadius: 10,
              border: `5px solid ${PURPLE}`,
              backgroundColor: "rgba(167, 139, 250, 0.14)",
              boxShadow: `0 0 32px ${PURPLE}, inset 0 0 18px rgba(167, 139, 250, 0.35)`,
              opacity: boardGlowAlpha,
            }}
          />
          <div
            data-safe-check="true"
            style={{
              position: "absolute",
              left: 862,
              top: 204,
              opacity: boardGlowAlpha,
              backgroundColor: "rgba(31, 37, 48, 0.92)",
              backgroundImage:
                "linear-gradient(0deg, rgba(167, 139, 250, 0.22), rgba(167, 139, 250, 0.22))",
              border: `2.5px solid ${PURPLE}`,
              borderRadius: 999,
              padding: "10px 26px",
              fontSize: FONT.size.label,
              fontWeight: FONT.weight.bold,
              letterSpacing: "0.06em",
              color: PURPLE,
              boxShadow: `0 0 22px rgba(167, 139, 250, 0.45)`,
            }}
          >
            HELD
          </div>
        </>
      ) : null}

      {/* Lower-left compact PURPLE HELD header + Attention / Retention tiles */}
      {frame >= stripEnter ? (
        <div
          data-safe-check="true"
          style={{
            position: "absolute",
            left: 96,
            top: 786,
            width: 860,
            opacity: fadeIn(frame, stripEnter, 10),
            borderTop: `4px solid ${PURPLE}`,
            paddingTop: 10,
            boxSizing: "border-box",
          }}
        >
          <div
            style={{
              fontSize: FONT.size.label,
              fontWeight: FONT.weight.bold,
              letterSpacing: "0.06em",
              color: PURPLE,
              marginBottom: 12,
              textShadow: "0 2px 10px rgba(0, 0, 0, 0.7)",
            }}
          >
            HELD
          </div>
          <StepStrip
            steps={heldSteps}
            enterAtFrame={stripEnter}
            compact={true}
            opaqueBackdrop={true}
            x={0}
            y={66}
            width={860}
          />
        </div>
      ) : null}
    </SceneFrame>
  );
};

/* ============================================================================
 * s15_seminar_payoff (14.625s)
 * Hold wide seminar room (Attention & Retention dimmed neutral-slate at bottom left).
 * Beat 1: quiet seminar room (`seminar_wide_quiet.png`).
 * Beat 2 ("participation credit"): glowing GOLD badge "Participation credit" (no motivation tile).
 * Beat 3 ("She speaks up"): cross-fade to `seminar_wide_speaking.png`, clean TEAL speech arc
 * labeled "Proposal explained", and brighten Attention & Retention in PURPLE.
 * Beat 4 ("That answers the guess"): compact TEAL pill "YES" beside brief ghost of
 * "Did she learn it?" in upper-right corner.
 * ============================================================================ */
const s15_seminar_payoff: React.FC = () => {
  const { frame, at } = useScene();

  const fCredit = at("participation credit");
  const fSpeaks = at("She speaks up");
  const fAnswers = at("That answers the guess");

  const speaksT = fadeIn(frame, fSpeaks - 8, 10);
  const answerT = fadeIn(frame, fAnswers - 8, 10);
  const tilesLit = frame >= fSpeaks - 8;

  const heldSteps: StepItem[] = [
    {
      label: "Attention",
      sublabel: "Noticing",
      accent: "purple",
      visualState: tilesLit ? "bright" : "muted",
    },
    {
      label: "Retention",
      sublabel: "Storing",
      accent: "purple",
      visualState: tilesLit ? "bright" : "muted",
    },
  ];

  return (
    <SceneFrame background={STAGE_BG}>
      {/* Full-bleed wide seminar room cross-fading quiet -> speaking */}
      <Illustration
        poses={[
          { src: "seminar_wide_quiet.png", atFrame: 0 },
          { src: "seminar_wide_speaking.png", atFrame: fSpeaks - 8 },
        ]}
        crossFadeFrames={10}
        fullBleed={true}
      />

      {/* Beat 4: Upper-right ghost question + compact TEAL YES pill */}
      {answerT > 0.01 ? (
        <div
          data-safe-check="true"
          style={{
            position: "absolute",
            left: 1212,
            top: 68,
            width: 612,
            opacity: answerT,
            transform: `translateY(${lerp(-10, 0, easeOutCubic(answerT))}px)`,
            display: "flex",
            alignItems: "center",
            justifyContent: "flex-end",
            gap: 20,
          }}
        >
          <div
            style={{
              fontSize: FONT.size.label,
              fontWeight: FONT.weight.medium,
              color: "rgba(245, 247, 250, 0.56)",
              whiteSpace: "nowrap",
            }}
          >
            Did she learn it?
          </div>
          <div
            style={{
              backgroundColor: "rgba(31, 37, 48, 0.94)",
              backgroundImage:
                "linear-gradient(0deg, rgba(46, 196, 182, 0.24), rgba(46, 196, 182, 0.24))",
              border: `3px solid ${TEAL}`,
              borderRadius: 999,
              padding: "10px 30px",
              fontSize: FONT.size.body,
              fontWeight: FONT.weight.bold,
              color: TEAL,
              boxShadow: `0 0 26px rgba(46, 196, 182, 0.45)`,
              whiteSpace: "nowrap",
            }}
          >
            YES
          </div>
        </div>
      ) : null}

      {/* Beat 2: Glowing GOLD Participation credit badge in open right third */}
      <GoldBadge
        text="Participation credit"
        right={FRAME.safeMarginX}
        y={224}
        enterAtFrame={fCredit - 8}
      />

      {/* Beat 3: Clean TEAL speech arc + "Proposal explained" label beside speaking classmate */}
      {speaksT > 0.01 ? (
        <>
          <svg
            width={1920}
            height={1080}
            viewBox="0 0 1920 1080"
            style={{ position: "absolute", inset: 0, pointerEvents: "none", opacity: speaksT }}
          >
            <path
              d="M 1170 462 Q 1246 424 1322 456"
              fill="none"
              stroke={TEAL}
              strokeWidth={5}
              strokeLinecap="round"
            />
            <circle cx={1170} cy={462} r={8} fill={TEAL} />
          </svg>
          <div
            data-safe-check="true"
            style={{
              position: "absolute",
              left: 1332,
              top: 422,
              opacity: speaksT,
              transform: `translateY(${lerp(8, 0, easeOutCubic(speaksT))}px)`,
              backgroundColor: "rgba(31, 37, 48, 0.94)",
              backgroundImage:
                "linear-gradient(0deg, rgba(46, 196, 182, 0.20), rgba(46, 196, 182, 0.20))",
              border: `2.5px solid ${TEAL}`,
              borderRadius: 16,
              padding: "16px 28px",
              fontSize: FONT.size.body,
              fontWeight: FONT.weight.bold,
              color: TEAL,
              boxShadow: `0 0 26px rgba(46, 196, 182, 0.35)`,
              whiteSpace: "nowrap",
            }}
          >
            Proposal explained
          </div>
        </>
      ) : null}

      {/* Bottom-left HELD tiles: dimmed neutral-slate until she speaks, then brightened PURPLE */}
      <div
        data-safe-check="true"
        style={{
          position: "absolute",
          left: 96,
          top: 786,
          width: 860,
          borderTop: `4px solid ${tilesLit ? PURPLE : COLORS.border}`,
          paddingTop: 10,
          boxSizing: "border-box",
        }}
      >
        <div
          style={{
            fontSize: FONT.size.label,
            fontWeight: FONT.weight.bold,
            letterSpacing: "0.06em",
            color: tilesLit ? PURPLE : COLORS.inkSubtle,
            marginBottom: 12,
            textShadow: "0 2px 10px rgba(0, 0, 0, 0.7)",
          }}
        >
          HELD
        </div>
        <StepStrip steps={heldSteps} compact={true} opaqueBackdrop={true} x={0} y={66} width={860} />
      </div>
    </SceneFrame>
  );
};

/* ============================================================================
 * s16_baker_prompt (10.4s)
 * Full-bleed kitchen scene (subjects in left two-thirds, clean slate right third).
 * Beat 1: baker Pose 1 (`baker_p1_strands.png`).
 * Beat 2 ("braid dough"): cross-fade to Pose 2 (`baker_p2_braiding.png`).
 * Beat 3 ("yet never tries the braid" / "Held or shown"): cross-fade to Pose 3
 * (`baker_p3_finished.png`) and slide white-bordered HELD (PURPLE) / SHOWN (TEAL)
 * card into open right third.
 * ============================================================================ */
const s16_baker_prompt: React.FC = () => {
  const { at } = useScene();

  const fBraid = at("braid dough");
  const fNeverTries = at("yet never tries the braid");
  const fHeldShown = at("Held or shown");

  return (
    <SceneFrame background={STAGE_BG}>
      <Illustration
        poses={[
          { src: "baker_p1_strands.png", atFrame: 0 },
          { src: "baker_p2_braiding.png", atFrame: fBraid - 8 },
          { src: "baker_p3_finished.png", atFrame: fNeverTries - 8 },
        ]}
        crossFadeFrames={8}
        fullBleed={true}
      />

      <PredictCard
        options={["HELD", "SHOWN"]}
        optionAccents={["purple", "teal"]}
        optionsLayout="column"
        borderColor={WHITE}
        enterAtFrame={fNeverTries - 6}
        pulseAtFrames={[fHeldShown - 6]}
        x={1312}
        y={270}
        width={512}
      />
    </SceneFrame>
  );
};

/* ============================================================================
 * s17_baker_hold (3.0s silent)
 * Try-along 2: hold finished braided loaf + still watcher + unhighlighted HELD / SHOWN
 * pills + prominent crisp white 3-second countdown ring beside/below the card.
 * ============================================================================ */
const s17_baker_hold: React.FC = () => {
  return (
    <SceneFrame background={STAGE_BG}>
      <Illustration poses={[{ src: "baker_p3_finished.png" }]} fullBleed={true} />

      <PredictCard
        options={["HELD", "SHOWN"]}
        optionAccents={["purple", "teal"]}
        optionsLayout="column"
        borderColor={WHITE}
        animateEnter={false}
        x={1312}
        y={270}
        width={512}
      />

      <CountdownRing
        durationSec={3.0}
        x={1516}
        y={624}
        size={104}
        strokeWidth={7}
        color={WHITE}
      />
    </SceneFrame>
  );
};

/* ============================================================================
 * s18_baker_reveal (11.975s)
 * Baker and still watcher on upper left two-thirds (60% frame height, zero crop
 * of subjects). Beat 1 ("Held not shown"): light HELD pill PURPLE, dim SHOWN,
 * display "Held, not shown". Beat 2 ("reproduction"): reveal bottom 4-slot split
 * strip (Attention & Retention lit PURPLE under HELD; Reproduction muted TEAL
 * under SHOWN). Beat 3 ("motivation"): slide in fourth tile Motivation.
 * ============================================================================ */
const s18_baker_reveal: React.FC = () => {
  const { at } = useScene();

  const fHeld = at("Held not shown");
  const fRepro = at("reproduction");
  const fMotiv = at("motivation");

  const fourSteps: StepItem[] = [
    {
      label: "Attention",
      sublabel: "Noticing",
      group: 0,
      accent: "purple",
      visualState: "lit",
    },
    {
      label: "Retention",
      sublabel: "Storing",
      group: 0,
      accent: "purple",
      visualState: "lit",
    },
    {
      label: "Reproduction",
      sublabel: "Physical ability",
      group: 1,
      accent: "teal",
      atFrame: fRepro - 8,
      showSlotBefore: false,
      visualState: "soft",
    },
    {
      label: "Motivation",
      sublabel: "Reason to act",
      group: 1,
      accent: "teal",
      atFrame: fMotiv - 8,
      showSlotBefore: false,
      visualState: "soft",
    },
  ];

  return (
    <SceneFrame background={STAGE_BG}>
      {/* Baker & still watcher framed cleanly above bottom strip (60% frame height) */}
      <Illustration
        poses={[{ src: "baker_p3_finished.png" }]}
        fit="cover"
        objectPosition="0% 55%"
        x={96}
        y={54}
        width={980}
        height={644}
        borderRadius={18}
        border="2px solid rgba(245, 247, 250, 0.16)"
      />

      {/* Upper-right HELD / SHOWN card resolving to PURPLE "Held, not shown" */}
      <PredictCard
        options={["HELD", "SHOWN"]}
        optionAccents={["purple", "teal"]}
        optionsLayout="column"
        borderColor={WHITE}
        accent="purple"
        animateEnter={false}
        revealIndex={0}
        revealAtFrame={fHeld - 8}
        revealLabel="Held, not shown"
        x={1132}
        y={152}
        width={692}
      />

      {/* Four-slot horizontal strip along bottom split by short white vertical divider */}
      <StepStrip
        steps={fourSteps}
        halves={[
          { label: "HELD", accent: "purple" },
          { label: "SHOWN", accent: "teal" },
        ]}
        showCenterDivider={true}
        centerGap={28}
        opaqueBackdrop={true}
        enterAtFrame={fRepro - 8}
        x={96}
        y={732}
        width={1728}
      />
    </SceneFrame>
  );
};

/* ============================================================================
 * s19_close (12.525s)
 * Beat 1: full-frame wide seminar room (`seminar_wide_speaking.png`).
 * Beat 2 ("Judging by action alone"): clean top split bar HELD (PURPLE) | SHOWN (TEAL).
 * Beat 3 ("Before judging what someone learned"): gently soften and dim seminar room
 * behind crisp centered white "Held vs. shown".
 * ============================================================================ */
const s19_close: React.FC = () => {
  const { frame, at } = useScene();

  const fJudging = at("Judging by action alone");
  const fBefore = at("Before judging what someone learned");

  const splitHeaderAlpha = fadeIn(frame, fJudging - 8, 12);
  const veilAlpha = fadeIn(frame, fBefore - 8, 16);

  return (
    <SceneFrame background={STAGE_BG}>
      <Illustration
        poses={[{ src: "seminar_wide_speaking.png" }]}
        fullBleed={true}
        pushIn={0.025}
        pushInOrigin="50% 45%"
      />

      {/* Gentle darkening veil behind closing transfer line */}
      {veilAlpha > 0.01 ? (
        <div
          data-background="true"
          style={{
            position: "absolute",
            inset: 0,
            backgroundColor: `rgba(36, 43, 53, ${(0.64 * veilAlpha).toFixed(3)})`,
          }}
        />
      ) : null}

      <TopSplitHeader opacity={splitHeaderAlpha} />

      {veilAlpha > 0.01 ? (
        <div
          data-safe-check="true"
          style={{
            position: "absolute",
            left: FRAME.safeMarginX,
            top: 470,
            width: FRAME.safeWidth,
            textAlign: "center",
            opacity: veilAlpha,
            transform: `translateY(${lerp(12, 0, easeOutCubic(veilAlpha))}px)`,
            fontSize: FONT.size.title,
            fontWeight: FONT.weight.bold,
            color: WHITE,
            letterSpacing: "-0.01em",
            textShadow: "0 4px 28px rgba(0, 0, 0, 0.55)",
          }}
        >
          Held vs. shown
        </div>
      ) : null}
    </SceneFrame>
  );
};

/* ============================================================================
 * s20_close_hold (2.0s silent)
 * Hold calm softened seminar frame + top HELD | SHOWN split bar + centered
 * "Held vs. shown" motionless for 2 seconds. No countdown ring.
 * ============================================================================ */
const s20_close_hold: React.FC = () => {
  return (
    <SceneFrame background={STAGE_BG}>
      <Illustration
        poses={[{ src: "seminar_wide_speaking.png" }]}
        fullBleed={true}
        initialScale={1.025}
        pushInOrigin="50% 45%"
      />

      <div
        data-background="true"
        style={{
          position: "absolute",
          inset: 0,
          backgroundColor: "rgba(36, 43, 53, 0.64)",
        }}
      />

      <TopSplitHeader opacity={1} />

      <div
        data-safe-check="true"
        style={{
          position: "absolute",
          left: FRAME.safeMarginX,
          top: 470,
          width: FRAME.safeWidth,
          textAlign: "center",
          fontSize: FONT.size.title,
          fontWeight: FONT.weight.bold,
          color: WHITE,
          letterSpacing: "-0.01em",
          textShadow: "0 4px 28px rgba(0, 0, 0, 0.55)",
        }}
      >
        Held vs. shown
      </div>
    </SceneFrame>
  );
};

/* ============================================================================
 * s21_end_card (9.5s silent)
 * Clean deep slate (#242B35). No countdown ring.
 * 0.0 to 3.0 s: ONLY centered crisp white take-home line.
 * 3.0 to 9.5 s: smooth glide up + four-rung ladder strip verbatim with College
 * highlighted by bold TEAL/PURPLE bar (held steady for > 6.0 s).
 * ============================================================================ */
const s21_end_card: React.FC = () => {
  return (
    <SceneFrame background={STAGE_BG}>
      <EndCard
        accent="teal"
        secondaryAccent="purple"
        dividerAccent="teal"
        revealStripAtFrame={90}
        startLiftAtReveal={true}
        stripTop={212}
      />
    </SceneFrame>
  );
};

export const scenes: SceneMap = {
  s01_setup,
  s02_title_hold,
  s03_commit_prompt,
  s04_commit_hold,
  s05_bandura_setup,
  s06_bandura_three_endings,
  s07_initial_imitation,
  s08_predict_question,
  s09_predict_hold,
  s10_turn_reveal,
  s11_acq_perf,
  s12_viewer_test,
  s13_viewer_recall_hold,
  s14_viewer_reveal_steps,
  s15_seminar_payoff,
  s16_baker_prompt,
  s17_baker_hold,
  s18_baker_reveal,
  s19_close,
  s20_close_hold,
  s21_end_card,
};
