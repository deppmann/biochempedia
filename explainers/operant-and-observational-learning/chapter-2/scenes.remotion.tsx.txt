import React from "react";
import {
  BeatStrip,
  Callout,
  COLORS,
  CountdownRing,
  easeInOutCubic,
  easeOutCubic,
  EndCard,
  fadeIn,
  fadeOut,
  FONT,
  FRAME,
  Illustration,
  lerp,
  progress,
  SceneFrame,
  StepStrip,
  TitleCard,
  useScene,
  type SceneMap,
  type StepItem,
} from "../../engine/src";

/** Shared role color map matching script.json */
const STAGE_BG = "#29303C";
const TEAL = COLORS.accents.teal;
const PURPLE = COLORS.accents.purple;
const GOLD = "#F4C95D";
const CORAL = "#F26A6A";
const WHITE = "#F8FAFC";

/** 3-2-3 eight-beat schematic grouping with accents on beats 1, 4, and 6 (0-based: 0, 3, 5). */
const RHYTHM_GROUPS: number[] = [3, 2, 3];
const RHYTHM_ACCENTS: number[] = [0, 3, 5];

/** Soft edge feather for square 1024x1024 single-figure cutouts so they blend seamlessly onto #29303C. */
const CUTOUT_MASK: React.CSSProperties = {
  WebkitMaskImage:
    "radial-gradient(ellipse 84% 82% at 50% 47%, #000 62%, transparent 96%)",
  maskImage:
    "radial-gradient(ellipse 84% 82% at 50% 47%, #000 62%, transparent 96%)",
};

/** Clean editorial card frame for the tapping hand (anchors wrist edge cleanly with zero dark-square seam). */
const TAPPING_HAND_FRAME: React.CSSProperties = {
  position: "absolute",
  left: 720,
  top: 290,
  width: 480,
  height: 480,
  borderRadius: 28,
  border: "2px solid rgba(248, 250, 252, 0.18)",
  backgroundColor: "#252B36",
  overflow: "hidden",
  boxShadow: "0 14px 40px rgba(0, 0, 0, 0.32)",
  boxSizing: "border-box",
};

/** Smooth single pulse wave (0 -> 1 -> 0) over `dur` frames. */
function pulseWave(frame: number, startFrame: number, dur = 30): number {
  const dist = frame - startFrame;
  if (dist < 0 || dist > dur) return 0;
  return Math.sin((dist / dur) * Math.PI);
}

/** Crisp white question / prompt card. */
const PromptCard: React.FC<{
  text: string;
  x: number;
  y: number;
  width: number;
  borderColor?: string;
  textColor?: string;
  fontSize?: number;
  enterAtFrame?: number;
  animateEnter?: boolean;
  opacity?: number;
}> = ({
  text,
  x,
  y,
  width,
  borderColor = WHITE,
  textColor = WHITE,
  fontSize = FONT.size.cardTitle,
  enterAtFrame = 0,
  animateEnter = true,
  opacity = 1,
}) => {
  const { frame } = useScene();
  const t = animateEnter ? fadeIn(frame, enterAtFrame, 10) : 1;
  const eff = t * opacity;
  if (eff <= 0.005) return null;

  return (
    <div
      data-safe-check="true"
      style={{
        position: "absolute",
        left: x,
        top: y,
        width,
        opacity: eff,
        transform: animateEnter ? `translateY(${lerp(12, 0, t)}px)` : undefined,
        backgroundColor: COLORS.bgDeep,
        border: `3px solid ${borderColor}`,
        borderRadius: 18,
        padding: "24px 32px",
        boxShadow: "0 12px 32px rgba(0, 0, 0, 0.34)",
        fontSize,
        fontWeight: FONT.weight.bold,
        color: textColor,
        lineHeight: 1.2,
        textAlign: "center",
        boxSizing: "border-box",
      }}
    >
      {text}
    </div>
  );
};

/** Crisp pill badge (<= 5 words) used for clues, tags, and closing bars. */
const PillBadge: React.FC<{
  text: string;
  x: number;
  y: number;
  width?: number;
  color: string;
  bgTint: string;
  enterAtFrame?: number;
  animateEnter?: boolean;
  opacity?: number;
  centered?: boolean;
  pulse?: number;
}> = ({
  text,
  x,
  y,
  width,
  color,
  bgTint,
  enterAtFrame = 0,
  animateEnter = true,
  opacity = 1,
  centered = false,
  pulse = 0,
}) => {
  const { frame } = useScene();
  const t = animateEnter ? fadeIn(frame, enterAtFrame, 10) : 1;
  const eff = t * opacity;
  if (eff <= 0.005) return null;

  return (
    <div
      data-safe-check="true"
      style={{
        position: "absolute",
        left: x,
        top: y,
        width,
        opacity: eff,
        transform: centered
          ? `translate(-50%, ${animateEnter ? lerp(-10, 0, t) : 0}px)`
          : animateEnter
          ? `translateY(${lerp(-10, 0, t)}px)`
          : undefined,
        backgroundColor: COLORS.bgDeep,
        backgroundImage: `linear-gradient(0deg, ${bgTint}, ${bgTint})`,
        border: `2.5px solid ${color}`,
        borderRadius: 999,
        padding: "12px 26px",
        boxShadow:
          pulse > 0.02
            ? `0 0 ${Math.round(28 * pulse)}px ${color}`
            : "0 6px 18px rgba(0, 0, 0, 0.28)",
        fontSize: 38,
        fontWeight: FONT.weight.bold,
        color,
        textAlign: "center",
        whiteSpace: "nowrap",
        boxSizing: "border-box",
      }}
    >
      {text}
    </div>
  );
};

/** Shared compact hypothesis card for s04_predict and s04b_predict_hold. */
const HypothesisCard: React.FC<{
  title: string;
  sublabel: string;
  color: string;
  bgTint: string;
  x: number;
  y: number;
  width: number;
  height: number;
  enterAtFrame?: number;
  animateEnter?: boolean;
  opacity?: number;
}> = ({
  title,
  sublabel,
  color,
  bgTint,
  x,
  y,
  width,
  height,
  enterAtFrame = 0,
  animateEnter = true,
  opacity = 1,
}) => {
  const { frame } = useScene();
  const t = animateEnter ? fadeIn(frame, enterAtFrame, 10) : 1;
  const eff = t * opacity;
  if (eff <= 0.005) return null;

  return (
    <div
      data-safe-check="true"
      style={{
        position: "absolute",
        left: x,
        top: y,
        width,
        height,
        opacity: eff,
        transform: animateEnter ? `translateY(${lerp(12, 0, t)}px)` : undefined,
        backgroundColor: COLORS.bgDeep,
        backgroundImage: `linear-gradient(0deg, ${bgTint}, ${bgTint})`,
        border: `3px solid ${color}`,
        borderRadius: 16,
        padding: "22px 20px",
        boxSizing: "border-box",
        display: "flex",
        flexDirection: "column",
        alignItems: "center",
        justifyContent: "center",
        gap: 12,
        textAlign: "center",
      }}
    >
      <div
        style={{
          fontSize: 44,
          fontWeight: FONT.weight.bold,
          color: WHITE,
          lineHeight: 1.15,
          whiteSpace: "nowrap",
        }}
      >
        {title}
      </div>
      <div
        style={{
          fontSize: 38,
          fontWeight: FONT.weight.medium,
          color,
          lineHeight: 1.2,
          whiteSpace: "nowrap",
        }}
      >
        {sublabel}
      </div>
    </div>
  );
};

/** Dashed schematic arrows from the beat strip down to Retention and Reproduction. */
const PredictArrows: React.FC<{
  leftEnterFrame: number;
  rightEnterFrame: number;
  animateEnter?: boolean;
  opacity?: number;
}> = ({ leftEnterFrame, rightEnterFrame, animateEnter = true, opacity = 1 }) => {
  const { frame } = useScene();
  const leftT = animateEnter ? easeOutCubic(progress(frame, leftEnterFrame, 12)) : 1;
  const rightT = animateEnter ? easeOutCubic(progress(frame, rightEnterFrame, 12)) : 1;
  if (opacity <= 0.005 || (leftT <= 0.01 && rightT <= 0.01)) return null;

  return (
    <svg
      data-background="true"
      width={FRAME.width}
      height={FRAME.height}
      viewBox={`0 0 ${FRAME.width} ${FRAME.height}`}
      style={{ position: "absolute", inset: 0, pointerEvents: "none", opacity }}
    >
      {leftT > 0.01 ? (
        <g opacity={leftT}>
          <line
            x1={1370}
            y1={276}
            x2={lerp(1370, 1259, leftT)}
            y2={lerp(276, 378, leftT)}
            stroke={PURPLE}
            strokeWidth={4}
            strokeDasharray="10 8"
            strokeLinecap="round"
          />
          {leftT > 0.85 ? (
            <polygon points="1259,388 1249,368 1272,374" fill={PURPLE} />
          ) : null}
        </g>
      ) : null}
      {rightT > 0.01 ? (
        <g opacity={rightT}>
          <line
            x1={1538}
            y1={276}
            x2={lerp(1538, 1649, rightT)}
            y2={lerp(276, 378, rightT)}
            stroke={TEAL}
            strokeWidth={4}
            strokeDasharray="10 8"
            strokeLinecap="round"
          />
          {rightT > 0.85 ? (
            <polygon points="1649,388 1636,374 1659,368" fill={TEAL} />
          ) : null}
        </g>
      ) : null}
    </svg>
  );
};

// =============================================================================
// Scene 1: s01_open (11.975s)
// =============================================================================
const s01_open: React.FC = () => {
  const { frame, scene, at } = useScene();

  const garbledF = at("comes out garbled");
  const stalledF = at("Which steps stalled");
  const listenF = at("Listen");

  const sfxPattern = scene.sfxCues?.[0]?.patternFrames ?? [0, 4, 9, 26, 34, 49, 53, 62];
  const exitEase = fadeOut(frame, listenF + 8, 14);

  return (
    <SceneFrame background={STAGE_BG}>
      {/* Full-frame Pose 1 of 5: student hesitating mid-passage at music stand */}
      <Illustration
        poses={[{ src: "student_playing_stalled.png", atFrame: 0 }]}
        fullBleed
        pushIn={0.025}
        pushInOrigin="34% 48%"
      />

      {/* Compact 3-2-3 schematic beat strip synced to 01_sour_strings.wav */}
      <BeatStrip
        mode="scattered"
        tickGroups={RHYTHM_GROUPS}
        accentTicks={RHYTHM_ACCENTS}
        dotAccent="coral"
        enterAtFrame={0}
        dotFrames={sfxPattern}
        dotsClearAtFrame={listenF}
        scatterBurstAtFrame={garbledF}
        showSchematicTag
        schematicLabel="Schematic illustration"
        schematicPosition="top-right"
        x={1084}
        y={88}
        width={740}
        height={216}
      />

      {/* Crisp white question overlay on "Which step stalled" */}
      <PromptCard
        text="Which step stalled?"
        x={1144}
        y={440}
        width={620}
        enterAtFrame={stalledF}
        opacity={exitEase}
      />
    </SceneFrame>
  );
};

// =============================================================================
// Scene 2: s01b_listen (2.0s silent — NO countdown ring)
// =============================================================================
const s01b_listen: React.FC = () => {
  const { scene } = useScene();
  const sfxPattern = scene.sfxCues?.[0]?.patternFrames ?? [3, 8, 14, 25, 30, 41, 46, 52];

  return (
    <SceneFrame background={STAGE_BG}>
      {/* Warm-framed flashback border */}
      <div
        data-background="true"
        style={{
          position: "absolute",
          inset: 18,
          borderRadius: 22,
          border: `3px solid rgba(244, 201, 93, 0.42)`,
          boxShadow: "inset 0 0 60px rgba(244, 201, 93, 0.08)",
          pointerEvents: "none",
        }}
      />

      {/* Pro violinist Pose A poised -> cross-fade at 0.4s (frame 12) to Pose B clean stroke */}
      <div
        data-background="true"
        style={{
          position: "absolute",
          left: 110,
          top: 24,
          width: 780,
          height: 780,
          ...CUTOUT_MASK,
        }}
      >
        <Illustration
          poses={[
            { src: "pro_poised.png", atFrame: 0 },
            { src: "pro_demonstrating.png", atFrame: 12 },
          ]}
          fullBleed
          x={0}
          y={0}
          width={780}
          height={780}
          crossFadeFrames={6}
        />
      </div>

      {/* Watching teenage student Pose 2 of 5 leaning forward watching bow hand */}
      <div
        data-background="true"
        style={{
          position: "absolute",
          left: 1010,
          top: 32,
          width: 780,
          height: 780,
          ...CUTOUT_MASK,
        }}
      >
        <Illustration
          poses={[{ src: "student_watching.png", atFrame: 0 }]}
          fullBleed
          x={0}
          y={0}
          width={780}
          height={780}
        />
      </div>

      {/* Minimal white 3-2-3 schematic beat bar synced to 02_clean_marimba.wav */}
      <BeatStrip
        mode="aligned"
        tickGroups={RHYTHM_GROUPS}
        accentTicks={RHYTHM_ACCENTS}
        dotAccent="white"
        enterAtFrame={0}
        animateEnter
        dotFrames={sfxPattern}
        showSchematicTag
        schematicLabel="Schematic illustration"
        schematicPosition="top-right"
        x={280}
        y={822}
        width={1360}
        height={196}
      />
    </SceneFrame>
  );
};

// =============================================================================
// Scene 3: s02_watch_model (12.4s)
// =============================================================================
const s02_watch_model: React.FC = () => {
  const { frame, durationInFrames, at } = useScene();

  const modelF = at("a model");
  const obsLearnF = at("observational learning");
  const fourStepsF = at("Four steps turn watching into action");
  const failedCopyF = at("A failed copy alone");

  const crossT = easeInOutCubic(progress(frame, fourStepsF - 4, 12));
  const proPairAlpha = 1 - crossT;
  const stalledAlpha = crossT;

  const unlabeledSteps: StepItem[] = [
    { label: "", visualState: "white", atFrame: fourStepsF },
    { label: "", visualState: "white", atFrame: fourStepsF + 4 },
    { label: "", visualState: "white", atFrame: fourStepsF + 8 },
    { label: "", visualState: "white", atFrame: fourStepsF + 12 },
  ];

  return (
    <SceneFrame background={STAGE_BG}>
      {/* Beat 1: Full-frame pro violinist & watching student before any term lands */}
      {proPairAlpha > 0.005 ? (
        <div
          data-background="true"
          style={{ position: "absolute", inset: 0, opacity: proPairAlpha }}
        >
          <div
            data-background="true"
            style={{
              position: "absolute",
              left: 110,
              top: 56,
              width: 820,
              height: 820,
              ...CUTOUT_MASK,
            }}
          >
            <Illustration
              poses={[{ src: "pro_demonstrating.png", atFrame: 0 }]}
              fullBleed
              x={0}
              y={0}
              width={820}
              height={820}
            />
          </div>
          <div
            data-background="true"
            style={{
              position: "absolute",
              left: 990,
              top: 66,
              width: 820,
              height: 820,
              ...CUTOUT_MASK,
            }}
          >
            <Illustration
              poses={[{ src: "student_watching.png", atFrame: 0 }]}
              fullBleed
              x={0}
              y={0}
              width={820}
              height={820}
            />
          </div>
        </div>
      ) : null}

      {/* Beat 2: Full-frame return to student struggling at her music stand (Pose 1 of 5) */}
      {stalledAlpha > 0.005 ? (
        <Illustration
          poses={[{ src: "student_playing_stalled.png", atFrame: 0 }]}
          fullBleed
          opacity={stalledAlpha}
          pushIn={0.02}
          pushInRange={[fourStepsF, durationInFrames]}
          pushInOrigin="34% 48%"
        />
      ) : null}

      {/* Crisp white "Model" tag beside pro violinist */}
      <PillBadge
        text="Model"
        x={124}
        y={144}
        color={WHITE}
        bgTint="rgba(248, 250, 252, 0.10)"
        enterAtFrame={modelF}
        opacity={proPairAlpha}
      />

      {/* Clean white top-right header "Observational learning" */}
      <div
        data-safe-check="true"
        style={{
          position: "absolute",
          right: FRAME.safeMarginX,
          top: 72,
          opacity: fadeIn(frame, obsLearnF, 10),
          backgroundColor: COLORS.bgDeep,
          border: `2.5px solid ${WHITE}`,
          borderRadius: 14,
          padding: "14px 28px",
          fontSize: FONT.size.body,
          fontWeight: FONT.weight.bold,
          color: WHITE,
          whiteSpace: "nowrap",
        }}
      >
        Observational learning
      </div>

      {/* Four sleek unlabeled white step outlines + CORAL outline on "A failed copy alone" */}
      {frame >= fourStepsF - 2 ? (
        <StepStrip
          steps={unlabeledSteps}
          connectingLine
          connectingLineAtFrame={fourStepsF + 4}
          groupOutline={{ color: CORAL, startFrame: Math.max(0, failedCopyF - 4) }}
          schematicLabel="Schematic illustration"
          schematicPosition="top-right"
          enterAtFrame={fourStepsF}
          compact
          opaqueBackdrop
          y={858}
        />
      ) : null}
    </SceneFrame>
  );
};

// =============================================================================
// Scene 4: s02b_title (2.0s silent — NO countdown ring, film title only per Standing override)
// =============================================================================
const s02b_title: React.FC = () => {
  return (
    <SceneFrame background={STAGE_BG}>
      <Illustration
        poses={[{ src: "practice_music_stand.png", atFrame: 0 }]}
        fullBleed
        pushIn={0.02}
        pushInOrigin="35% 60%"
      />
      {/* Soft dark radial vignette scrim so centered title pops cleanly over music stand */}
      <div
        data-background="true"
        style={{
          position: "absolute",
          inset: 0,
          background:
            "radial-gradient(ellipse 68% 44% at 50% 50%, rgba(24, 30, 40, 0.76) 0%, rgba(28, 34, 44, 0.44) 100%)",
        }}
      />
      <TitleCard title="The Rhythm She Can Hum" accent="gold" centered />
    </SceneFrame>
  );
};

// =============================================================================
// Scene 5: s03_two_clues (20.125s)
// =============================================================================
const s03_two_clues: React.FC = () => {
  const { frame, at } = useScene();

  const bowHandF = at("bow hand");
  const attentionF = at("is attention");
  const pointsAway1F = at("that points away");
  const auditionF = at("Her audition");
  const motivationF = at("motivation");
  const liftingF = at("Lifting her bow");

  // Strip appears on "is attention; that points away", slides OFF on "Her audition",
  // slides back UP on "motivation. Lifting her bow..."
  const slide1In = easeOutCubic(progress(frame, attentionF - 4, 12));
  const slide1Out = easeInOutCubic(progress(frame, auditionF - 6, 10));
  const slide2In = easeOutCubic(progress(frame, motivationF - 2, 12));

  const stripVisible1 = slide1In * (1 - slide1Out);
  const stripOpacity = frame < motivationF - 4 ? stripVisible1 : slide2In;
  const stripY =
    frame < motivationF - 4
      ? lerp(882, 844, slide1In) + lerp(0, 38, slide1Out)
      : lerp(882, 844, slide2In);

  const attentionDimmed = frame >= pointsAway1F;
  const motivationDimmed = frame >= liftingF;

  const steps: StepItem[] = [
    {
      label: "Attention",
      visualState: attentionDimmed ? "muted" : "white",
      badge: attentionDimmed
        ? {
            text: "Clue evidence",
            accent: "gold",
            enterAtFrame: pointsAway1F,
          }
        : undefined,
    },
    {
      label: "",
      accent: "purple",
      visualState: "bright",
    },
    {
      label: "",
      accent: "teal",
      visualState: "bright",
    },
    {
      label: "Motivation",
      visualState: motivationDimmed ? "muted" : "white",
      badge: motivationDimmed
        ? {
            text: "Clue evidence",
            accent: "gold",
            enterAtFrame: liftingF,
          }
        : undefined,
    },
  ];

  return (
    <SceneFrame background={STAGE_BG}>
      {/* Pose 3 of 5 -> Pose 4 of 5 on "Her audition" */}
      <Illustration
        poses={[
          { src: "student_noting_score.png", atFrame: 0 },
          { src: "student_lifting_bow.png", atFrame: auditionF },
        ]}
        fullBleed
        crossFadeFrames={10}
        pushIn={0.02}
        pushInOrigin="35% 48%"
      />

      {/* Callout "bow hand" pointing to the gold-highlighted line on the score */}
      <Callout
        text="bow hand"
        targetX={805}
        targetY={446}
        labelX={1060}
        labelY={362}
        labelWidth={244}
        accent="gold"
        enterAtFrame={Math.max(0, bowHandF - 3)}
        exitAtFrame={auditionF - 6}
      />

      {/* Callout "Audition" beside sheet music when Pose 4 arrives */}
      <Callout
        text="Audition"
        targetX={965}
        targetY={370}
        labelX={1088}
        labelY={320}
        labelWidth={228}
        accent="gold"
        enterAtFrame={auditionF + 4}
      />

      {/* Four-step schematic strip (boxes 2 & 3 unlabeled until s04_predict) */}
      {stripOpacity > 0.01 ? (
        <StepStrip
          steps={steps}
          schematicLabel="Schematic illustration"
          schematicPosition="bottom-right"
          enterAtFrame={0}
          opacity={stripOpacity}
          compact
          opaqueBackdrop
          y={stripY}
        />
      ) : null}
    </SceneFrame>
  );
};

// =============================================================================
// Scene 6: s03b_hold (1.0s silent — NO countdown ring)
// =============================================================================
const s03b_hold: React.FC = () => {
  const steps: StepItem[] = [
    {
      label: "Attention",
      visualState: "muted",
      badge: { text: "Clue evidence", accent: "gold", animateEnter: false },
    },
    { label: "", accent: "purple", visualState: "bright" },
    { label: "", accent: "teal", visualState: "bright" },
    {
      label: "Motivation",
      visualState: "muted",
      badge: { text: "Clue evidence", accent: "gold", animateEnter: false },
    },
  ];

  return (
    <SceneFrame background={STAGE_BG}>
      <Illustration
        poses={[{ src: "student_lifting_bow.png", atFrame: 0 }]}
        fullBleed
        initialScale={1.02}
        pushInOrigin="35% 48%"
      />
      <StepStrip
        steps={steps}
        schematicLabel="Schematic illustration"
        schematicPosition="bottom-right"
        enterAtFrame={0}
        compact
        opaqueBackdrop
        y={844}
      />
    </SceneFrame>
  );
};

// =============================================================================
// Scene 7: s04_predict (19.675s)
// =============================================================================
const s04_predict: React.FC = () => {
  const { scene, at } = useScene();

  const garblesF = at("Her playing garbles the rhythm too");
  const retentionF = at("lost the sequence from memory");
  const reproductionF = at("lacks physical ability");
  const whichStalledF = at("Which stalled");

  const sfxPattern =
    scene.sfxCues?.[0]?.patternFrames ?? [102, 105, 110, 119, 125, 133, 136, 142];

  return (
    <SceneFrame background={STAGE_BG}>
      {/* Full-frame Pose 1 of 5 */}
      <Illustration
        poses={[{ src: "student_playing_stalled.png", atFrame: 0 }]}
        fullBleed
        pushIn={0.02}
        pushInOrigin="34% 48%"
      />

      {/* 3-2-3 schematic beat strip synced to 03_sour_strings.wav */}
      <BeatStrip
        mode="scattered"
        tickGroups={RHYTHM_GROUPS}
        accentTicks={RHYTHM_ACCENTS}
        dotAccent="coral"
        enterAtFrame={0}
        dotFrames={sfxPattern}
        scatterBurstAtFrame={garblesF}
        showSchematicTag
        schematicLabel="Schematic illustration"
        schematicPosition="top-right"
        x={1084}
        y={72}
        width={740}
        height={200}
      />

      {/* Equal dashed arrows to Retention (PURPLE) and Reproduction (TEAL) */}
      <PredictArrows leftEnterFrame={retentionF} rightEnterFrame={reproductionF} />

      {/* Retention card */}
      <HypothesisCard
        title="Retention"
        sublabel="Memory"
        color={PURPLE}
        bgTint="rgba(167, 139, 250, 0.14)"
        x={1084}
        y={390}
        width={350}
        height={188}
        enterAtFrame={retentionF}
      />

      {/* Reproduction card */}
      <HypothesisCard
        title="Reproduction"
        sublabel="Physical ability"
        color={TEAL}
        bgTint="rgba(46, 196, 182, 0.14)"
        x={1474}
        y={390}
        width={350}
        height={188}
        enterAtFrame={reproductionF}
      />

      {/* Unhighlighted prompt card — leaves space on right for CountdownRing in s04b */}
      <PromptCard
        text="Retention or reproduction?"
        x={1084}
        y={654}
        width={636}
        fontSize={42}
        enterAtFrame={whichStalledF}
      />
    </SceneFrame>
  );
};

// =============================================================================
// Scene 8: s04b_predict_hold (5.0s silent — WITH countdown ring)
// =============================================================================
const s04b_predict_hold: React.FC = () => {
  return (
    <SceneFrame background={STAGE_BG}>
      <Illustration
        poses={[{ src: "student_playing_stalled.png", atFrame: 0 }]}
        fullBleed
        initialScale={1.02}
        pushInOrigin="34% 48%"
      />

      <BeatStrip
        mode="scattered"
        tickGroups={RHYTHM_GROUPS}
        accentTicks={RHYTHM_ACCENTS}
        dotAccent="coral"
        animateEnter={false}
        showSchematicTag
        schematicLabel="Schematic illustration"
        schematicPosition="top-right"
        x={1084}
        y={72}
        width={740}
        height={200}
      />

      <PredictArrows leftEnterFrame={0} rightEnterFrame={0} animateEnter={false} />

      <HypothesisCard
        title="Retention"
        sublabel="Memory"
        color={PURPLE}
        bgTint="rgba(167, 139, 250, 0.14)"
        x={1084}
        y={390}
        width={350}
        height={188}
        animateEnter={false}
      />

      <HypothesisCard
        title="Reproduction"
        sublabel="Physical ability"
        color={TEAL}
        bgTint="rgba(46, 196, 182, 0.14)"
        x={1474}
        y={390}
        width={350}
        height={188}
        animateEnter={false}
      />

      <PromptCard
        text="Retention or reproduction?"
        x={1084}
        y={654}
        width={636}
        fontSize={42}
        animateEnter={false}
      />

      <CountdownRing
        durationSec={5.0}
        x={1738}
        y={660}
        size={86}
        strokeWidth={6}
        color={WHITE}
      />
    </SceneFrame>
  );
};

// =============================================================================
// Scene 9: s05a_tap_slow (5.475s)
// =============================================================================
const s05a_tap_slow: React.FC = () => {
  const { frame, at } = useScene();

  const testF = at("Test that rhythm");
  const tapSlowF = at("tap it slowly");

  // Smoothly retire prior scene across "That try leaves both open" right into the interactive cue (zero empty gap)
  const prevFade = fadeOut(frame, 36, 44);
  const stageEnter = fadeIn(frame, Math.max(0, testF - 14), 12);
  const pulse = pulseWave(frame, tapSlowF, 26);

  return (
    <SceneFrame background={STAGE_BG}>
      {/* Outgoing visual softly clearing to clean dark-slate interactive stage */}
      {prevFade > 0.005 ? (
        <div
          data-background="true"
          style={{ position: "absolute", inset: 0, opacity: prevFade }}
        >
          <Illustration
            poses={[{ src: "student_playing_stalled.png", atFrame: 0 }]}
            fullBleed
            initialScale={1.02}
            pushInOrigin="34% 48%"
          />
        </div>
      ) : null}

      {/* Interactive stage: centered prompt + illustrated hand cue + minimal pulse circle */}
      {stageEnter > 0.005 ? (
        <>
          <div
            data-safe-check="true"
            style={{
              position: "absolute",
              left: 360,
              top: 164,
              width: 1200,
              opacity: stageEnter,
              textAlign: "center",
              fontSize: 68,
              fontWeight: FONT.weight.bold,
              color: WHITE,
              lineHeight: 1.18,
            }}
          >
            Tap the rhythm slowly
          </div>

          {/* Minimal rhythmic pulse circle beside the hand */}
          <svg
            data-background="true"
            width={160}
            height={160}
            viewBox="0 0 160 160"
            style={{
              position: "absolute",
              left: 512,
              top: 450,
              opacity: stageEnter,
              overflow: "visible",
            }}
          >
            <circle
              cx={80}
              cy={80}
              r={46 + 16 * pulse}
              fill="none"
              stroke={WHITE}
              strokeOpacity={0.28 + 0.52 * pulse}
              strokeWidth={4}
            />
            <circle cx={80} cy={80} r={14} fill={WHITE} fillOpacity={0.92} />
          </svg>

          {/* Illustrated tapping hand: single poised -> tap -> poised cue */}
          <div
            data-background="true"
            style={{
              ...TAPPING_HAND_FRAME,
              opacity: stageEnter,
            }}
          >
            <Illustration
              poses={[
                { src: "tapping_hand_poised.png", atFrame: 0 },
                { src: "tapping_hand_tap.png", atFrame: tapSlowF },
                { src: "tapping_hand_poised.png", atFrame: tapSlowF + 16 },
              ]}
              fullBleed
              x={0}
              y={0}
              width={480}
              height={480}
              crossFadeFrames={5}
            />
          </div>
        </>
      ) : null}
    </SceneFrame>
  );
};

// =============================================================================
// Scene 10: s05b_tap_slow_hold (6.0s silent — 0..2s clean rhythm replay w/ beat dots, 2..6s 4s countdown ring)
// =============================================================================
const s05b_tap_slow_hold: React.FC = () => {
  const { frame, scene } = useScene();
  const sfxPattern = scene.sfxCues?.[0]?.patternFrames ?? [3, 8, 14, 25, 30, 41, 46, 52];

  // 0.0s..2.0s (frames 0..60): clean rhythm replays once with 8 white beat dots synced to 07_clean_marimba.wav.
  // 2.0s..6.0s (frames 60..180): beat strip fades away and 4.0s countdown ring runs while viewer taps.
  const beatStripAlpha = fadeOut(frame, 58, 8);
  const ringOpacity = fadeIn(frame, 58, 6) * 0.92;

  return (
    <SceneFrame background={STAGE_BG}>
      <div
        data-safe-check="true"
        style={{
          position: "absolute",
          left: 360,
          top: 164,
          width: 1200,
          textAlign: "center",
          fontSize: 68,
          fontWeight: FONT.weight.bold,
          color: WHITE,
          lineHeight: 1.18,
        }}
      >
        Tap the rhythm slowly
      </div>

      {ringOpacity > 0.005 ? (
        <CountdownRing
          durationSec={4.0}
          startFrame={60}
          x={1470}
          y={156}
          size={96}
          strokeWidth={7}
          color={WHITE}
          opacity={ringOpacity}
        />
      ) : null}

      {/* Still illustrated hand cue */}
      <div data-background="true" style={TAPPING_HAND_FRAME}>
        <Illustration
          poses={[{ src: "tapping_hand_poised.png", atFrame: 0 }]}
          fullBleed
          x={0}
          y={0}
          width={480}
          height={480}
        />
      </div>

      {/* Clean 3-2-3 schematic beat bar synced to 07_clean_marimba.wav during the opening 2s replay */}
      {beatStripAlpha > 0.005 ? (
        <BeatStrip
          mode="aligned"
          tickGroups={RHYTHM_GROUPS}
          accentTicks={RHYTHM_ACCENTS}
          dotAccent="white"
          enterAtFrame={0}
          animateEnter
          dotFrames={sfxPattern}
          showSchematicTag
          schematicLabel="Schematic illustration"
          schematicPosition="top-right"
          x={280}
          y={804}
          width={1360}
          height={200}
          opacity={beatStripAlpha}
        />
      ) : null}
    </SceneFrame>
  );
};

// =============================================================================
// Scene 11: s05c_tap_fast (5.525s)
// =============================================================================
const s05c_tap_fast: React.FC = () => {
  const { frame, scene, at } = useScene();

  const matchingF = at("A matching tap");
  const nowFasterF = at("Now tap it faster");
  const fasterF = at("faster");

  const clickFrames = scene.sfxCues?.[0]?.patternFrames ?? [fasterF, fasterF + 8];
  const click1 = clickFrames[0] ?? fasterF;
  const click2 = clickFrames[1] ?? click1 + 8;

  const clickPulse = Math.max(
    pulseWave(frame, click1, 9),
    pulseWave(frame, click2, 9)
  );
  const tagAlpha = fadeIn(frame, matchingF, 8) * fadeOut(frame, nowFasterF - 4, 8);
  const fastEnter = fadeIn(frame, nowFasterF, 6);

  return (
    <SceneFrame background={STAGE_BG}>
      {/* Brief warm PURPLE tag "Clue about memory" */}
      <PillBadge
        text="Clue about memory"
        x={960}
        y={76}
        color={PURPLE}
        bgTint="rgba(167, 139, 250, 0.16)"
        enterAtFrame={matchingF}
        opacity={tagAlpha}
        centered
      />

      {/* Bold crisp white & TEAL-accented prompt "Tap it faster" */}
      {fastEnter > 0.005 ? (
        <div
          data-safe-check="true"
          style={{
            position: "absolute",
            left: 360,
            top: 164,
            width: 1200,
            opacity: fastEnter,
            textAlign: "center",
            fontSize: 72,
            fontWeight: FONT.weight.bold,
            color: WHITE,
            lineHeight: 1.18,
          }}
        >
          Tap it <span style={{ color: TEAL }}>faster</span>
        </div>
      ) : null}

      {/* Minimal tempo pulse circle synced to the two woodblock clicks */}
      {fastEnter > 0.005 ? (
        <svg
          data-background="true"
          width={140}
          height={140}
          viewBox="0 0 140 140"
          style={{
            position: "absolute",
            left: 1448,
            top: 138,
            opacity: fastEnter,
            overflow: "visible",
          }}
        >
          <circle
            cx={70}
            cy={70}
            r={38 + 16 * clickPulse}
            fill="none"
            stroke={TEAL}
            strokeOpacity={0.35 + 0.65 * clickPulse}
            strokeWidth={5}
          />
          <circle
            cx={70}
            cy={70}
            r={12 + 4 * clickPulse}
            fill={clickPulse > 0.2 ? TEAL : WHITE}
          />
        </svg>
      ) : null}

      {/* Illustrated hand cue tapping twice in sync with the 0.25s tempo clicks */}
      <div data-background="true" style={TAPPING_HAND_FRAME}>
        <Illustration
          poses={[
            { src: "tapping_hand_poised.png", atFrame: 0 },
            { src: "tapping_hand_tap.png", atFrame: click1 },
            { src: "tapping_hand_poised.png", atFrame: click1 + 4 },
            { src: "tapping_hand_tap.png", atFrame: click2 },
            { src: "tapping_hand_poised.png", atFrame: click2 + 5 },
          ]}
          fullBleed
          x={0}
          y={0}
          width={480}
          height={480}
          crossFadeFrames={3}
        />
      </div>
    </SceneFrame>
  );
};

// =============================================================================
// Scene 12: s05d_tap_fast_hold (4.0s silent — WITH countdown ring + CORAL outer accent)
// =============================================================================
const s05d_tap_fast_hold: React.FC = () => {
  return (
    <SceneFrame background={STAGE_BG}>
      <div
        data-safe-check="true"
        style={{
          position: "absolute",
          left: 360,
          top: 164,
          width: 1200,
          textAlign: "center",
          fontSize: 72,
          fontWeight: FONT.weight.bold,
          color: WHITE,
          lineHeight: 1.18,
        }}
      >
        Tap it <span style={{ color: TEAL }}>faster</span>
      </div>

      <CountdownRing
        durationSec={4.0}
        x={1470}
        y={156}
        size={96}
        strokeWidth={7}
        color={WHITE}
        outerAccentColor={CORAL}
      />

      <div data-background="true" style={TAPPING_HAND_FRAME}>
        <Illustration
          poses={[{ src: "tapping_hand_poised.png", atFrame: 0 }]}
          fullBleed
          x={0}
          y={0}
          width={480}
          height={480}
        />
      </div>
    </SceneFrame>
  );
};

// =============================================================================
// Scene 13: s05e_body_payoff_hum (11.25s)
// =============================================================================
const s05e_body_payoff_hum: React.FC = () => {
  const { frame, durationInFrames, scene, at } = useScene();

  const stumbledF = at("stumbled faster");
  const laterF = at("Later");
  const humsF = at("she hums the passage");
  const cleanlyF = at("Every beat lands cleanly");

  const sfxPattern =
    scene.sfxCues?.[0]?.patternFrames ?? [213, 218, 224, 235, 240, 251, 256, 262];

  // Crisp GOLD vertical divider wipe sweeping left -> right on "Later"
  const wipeT = easeInOutCubic(progress(frame, laterF, 18));
  const wipeX = lerp(-20, FRAME.width + 20, wipeT);
  const showComparison = wipeT < 0.99;
  const showHumScene = wipeT > 0.01;

  return (
    <SceneFrame background={STAGE_BG}>
      {/* Beat 1: Schematic comparison "One possible result" */}
      {showComparison ? (
        <div
          style={{
            position: "absolute",
            inset: 0,
            clipPath:
              wipeT > 0.01 ? `inset(0 0 0 ${Math.max(0, wipeX)}px)` : undefined,
          }}
        >
          <div
            data-safe-check="true"
            style={{
              position: "absolute",
              left: 280,
              top: 120,
              width: 1360,
              textAlign: "center",
              fontSize: FONT.size.heading,
              fontWeight: FONT.weight.bold,
              color: WHITE,
            }}
          >
            One possible result
          </div>

          <BeatStrip
            label="Slow tap"
            labelColor="purple"
            mode="aligned"
            tickGroups={RHYTHM_GROUPS}
            accentTicks={RHYTHM_ACCENTS}
            dotAccent="purple"
            enterAtFrame={0}
            dotsAtFrame={6}
            dotStaggerFrames={4}
            showSchematicTag
            schematicLabel="Schematic illustration"
            schematicPosition="top-right"
            x={280}
            y={246}
            width={1360}
            height={232}
          />

          <BeatStrip
            label="Fast tap"
            labelColor="coral"
            mode="scattered"
            tickGroups={RHYTHM_GROUPS}
            accentTicks={RHYTHM_ACCENTS}
            dotAccent="coral"
            enterAtFrame={Math.max(0, stumbledF - 6)}
            dotsAtFrame={stumbledF}
            dotStaggerFrames={3}
            showSchematicTag={false}
            x={280}
            y={526}
            width={1360}
            height={232}
          />
        </div>
      ) : null}

      {/* Beat 2: Full-frame humming student (Pose 5 of 5) + aligned PURPLE "Hummed" beat strip */}
      {showHumScene ? (
        <div
          style={{
            position: "absolute",
            inset: 0,
            clipPath:
              wipeT < 0.99
                ? `inset(0 ${Math.max(0, FRAME.width - wipeX)}px 0 0)`
                : undefined,
          }}
        >
          <Illustration
            poses={[{ src: "student_humming_cased.png", atFrame: 0 }]}
            fullBleed
            pushIn={0.02}
            pushInRange={[laterF, durationInFrames]}
            pushInOrigin="30% 48%"
          />

          <BeatStrip
            label="Hummed"
            labelColor="gold"
            mode="aligned"
            tickGroups={RHYTHM_GROUPS}
            accentTicks={RHYTHM_ACCENTS}
            dotAccent="purple"
            enterAtFrame={Math.max(0, humsF - 6)}
            dotFrames={sfxPattern}
            pulseAtFrame={cleanlyF}
            showSchematicTag
            schematicLabel="Schematic illustration"
            schematicPosition="top-right"
            x={1084}
            y={150}
            width={740}
            height={224}
          />
        </div>
      ) : null}

      {/* Sweeping crisp GOLD vertical divider bar */}
      {wipeT > 0.005 && wipeT < 0.995 ? (
        <div
          data-background="true"
          style={{
            position: "absolute",
            left: wipeX - 5,
            top: 0,
            width: 10,
            height: FRAME.height,
            backgroundColor: GOLD,
            boxShadow: `0 0 24px ${GOLD}`,
          }}
        />
      ) : null}
    </SceneFrame>
  );
};

// =============================================================================
// Scene 14: s05f_hum_verdict (19.0s)
// =============================================================================
const s05f_hum_verdict: React.FC = () => {
  const { frame, at } = useScene();

  const storedF = at("rhythm was stored");
  const anotherClueF = at("Another clue");
  const verdictF = at("The evidence points to reproduction");
  const eachClueF = at("Each clue is evidence");

  const stripSlide = easeOutCubic(progress(frame, 0, 14));
  const stripY = lerp(792, 720, stripSlide);
  const humStripAlpha = fadeOut(frame, anotherClueF - 4, 10);

  const hasFingerClue = frame >= anotherClueF;
  const hasVerdict = frame >= verdictF;

  const steps: StepItem[] = [
    { label: "Attention", visualState: "muted" },
    {
      label: "Retention",
      accent: "purple",
      visualState: "soft",
      badge: {
        text: "Rhythm stored",
        accent: "gold",
        enterAtFrame: Math.max(10, storedF - 6),
      },
    },
    {
      label: "Reproduction",
      accent: "teal",
      secondaryAccent: hasVerdict ? "coral" : undefined,
      visualState: hasVerdict ? "focus" : "white",
      glow: hasVerdict ? pulseWave(frame, verdictF, 32) : 0,
      badge: hasFingerClue
        ? {
            text: "Fingers not yet fast enough",
            accent: "gold",
            enterAtFrame: anotherClueF + 6,
          }
        : undefined,
    },
    { label: "Motivation", visualState: "muted" },
  ];

  return (
    <SceneFrame background={STAGE_BG}>
      {/* Pose 5 (humming) -> Pose 6 (dramatic fingerboard close-up) on "Another clue" */}
      <Illustration
        poses={[
          { src: "student_humming_cased.png", atFrame: 0 },
          { src: "student_fingerboard_closeup.png", atFrame: anotherClueF },
        ]}
        fullBleed
        crossFadeFrames={10}
        initialScale={1.0}
        pushIn={0.02}
        pushInOrigin="34% 48%"
      />

      {/* Settled PURPLE "Hummed" beat strip with gentle pulse during humming beat */}
      {humStripAlpha > 0.005 ? (
        <BeatStrip
          label="Hummed"
          labelColor="gold"
          mode="aligned"
          tickGroups={RHYTHM_GROUPS}
          accentTicks={RHYTHM_ACCENTS}
          dotAccent="purple"
          animateEnter={false}
          pulseAtFrame={12}
          showSchematicTag
          schematicLabel="Schematic illustration"
          schematicPosition="top-right"
          x={1084}
          y={150}
          width={740}
          height={224}
          opacity={humStripAlpha}
        />
      ) : null}

      {/* Four-step schematic strip along lower quarter (Box 4 has no badge -> top-right schematic tag clear!) */}
      <StepStrip
        steps={steps}
        schematicLabel="Schematic illustration"
        schematicPosition="top-right"
        enterAtFrame={0}
        compact
        opaqueBackdrop
        y={stripY}
      />

      {/* Crisp GOLD closing bar beneath strip on "Each clue is evidence" */}
      <PillBadge
        text="Follow where evidence points most"
        x={960}
        y={936}
        color={GOLD}
        bgTint="rgba(244, 201, 93, 0.14)"
        enterAtFrame={Math.max(0, eachClueF - 4)}
        centered
      />
    </SceneFrame>
  );
};

// =============================================================================
// Scene 15: s06a_bowtie_try (16.1s)
// =============================================================================
const BOWTIE_BADGE_POS = [
  { text: "Named key loop", x: 1180, y: 262 },
  { text: "Full tie when guided", x: 1180, y: 356 },
  { text: "Trying for dance", x: 1180, y: 450 },
] as const;

const s06a_bowtie_try: React.FC = () => {
  const { frame, at } = useScene();

  const loopF = at("names the loop");
  const guidedF = at("Guided");
  const danceF = at("still trying");
  const aloneF = at("Alone");
  const whereF = at("Where does evidence point");

  const stripSlide = easeOutCubic(progress(frame, whereF - 2, 12));
  const stripY = lerp(880, 824, stripSlide);

  const freshSteps: StepItem[] = [
    { label: "Attention", visualState: "white" },
    { label: "Retention", visualState: "white" },
    { label: "Reproduction", visualState: "white" },
    { label: "Motivation", visualState: "white" },
  ];

  return (
    <SceneFrame background={STAGE_BG}>
      {/* Full-frame Bow-tie Pose 1 -> Pose 2 -> Pose 3 */}
      <Illustration
        poses={[
          { src: "tie_student_watching_tablet.png", atFrame: 0 },
          { src: "tie_student_guided_tie.png", atFrame: guidedF },
          { src: "tie_student_puzzled_untied.png", atFrame: aloneF },
        ]}
        fullBleed
        crossFadeFrames={10}
        pushIn={0.02}
        pushInOrigin="32% 45%"
      />

      {/* Prompt at upper right ONLY on "Where does evidence point?" */}
      <PromptCard
        text="Where does evidence point?"
        x={1104}
        y={74}
        width={604}
        fontSize={40}
        enterAtFrame={whereF}
      />

      {/* Three floating GOLD clue badges stacked in open right third */}
      <PillBadge
        text={BOWTIE_BADGE_POS[0].text}
        x={BOWTIE_BADGE_POS[0].x}
        y={BOWTIE_BADGE_POS[0].y}
        color={GOLD}
        bgTint="rgba(244, 201, 93, 0.14)"
        enterAtFrame={loopF}
      />
      <PillBadge
        text={BOWTIE_BADGE_POS[1].text}
        x={BOWTIE_BADGE_POS[1].x}
        y={BOWTIE_BADGE_POS[1].y}
        color={GOLD}
        bgTint="rgba(244, 201, 93, 0.14)"
        enterAtFrame={guidedF + 12}
      />
      <PillBadge
        text={BOWTIE_BADGE_POS[2].text}
        x={BOWTIE_BADGE_POS[2].x}
        y={BOWTIE_BADGE_POS[2].y}
        color={GOLD}
        bgTint="rgba(244, 201, 93, 0.14)"
        enterAtFrame={danceF}
      />

      {/* Crisp CORAL tag "Lost order" on "Alone" */}
      <PillBadge
        text="Lost order"
        x={1180}
        y={568}
        color={CORAL}
        bgTint="rgba(242, 106, 106, 0.16)"
        enterAtFrame={aloneF + 6}
      />

      {/* Fresh four-step strip slides up ONLY on "Where does evidence point?" */}
      {stripSlide > 0.01 ? (
        <StepStrip
          steps={freshSteps}
          schematicLabel="Schematic illustration"
          schematicPosition="bottom-right"
          enterAtFrame={0}
          opacity={stripSlide}
          compact
          opaqueBackdrop
          y={stripY}
        />
      ) : null}
    </SceneFrame>
  );
};

// =============================================================================
// Scene 16: s06b_bowtie_hold (3.0s silent — WITH countdown ring)
// =============================================================================
const s06b_bowtie_hold: React.FC = () => {
  const freshSteps: StepItem[] = [
    { label: "Attention", visualState: "white" },
    { label: "Retention", visualState: "white" },
    { label: "Reproduction", visualState: "white" },
    { label: "Motivation", visualState: "white" },
  ];

  return (
    <SceneFrame background={STAGE_BG}>
      <Illustration
        poses={[{ src: "tie_student_puzzled_untied.png", atFrame: 0 }]}
        fullBleed
        initialScale={1.02}
        pushInOrigin="32% 45%"
      />

      <PromptCard
        text="Where does evidence point?"
        x={1104}
        y={74}
        width={604}
        fontSize={40}
        animateEnter={false}
      />

      <CountdownRing
        durationSec={3.0}
        x={1734}
        y={82}
        size={88}
        strokeWidth={6}
        color={WHITE}
      />

      {BOWTIE_BADGE_POS.map((b) => (
        <PillBadge
          key={b.text}
          text={b.text}
          x={b.x}
          y={b.y}
          color={GOLD}
          bgTint="rgba(244, 201, 93, 0.14)"
          animateEnter={false}
        />
      ))}

      <PillBadge
        text="Lost order"
        x={1180}
        y={568}
        color={CORAL}
        bgTint="rgba(242, 106, 106, 0.16)"
        animateEnter={false}
      />

      <StepStrip
        steps={freshSteps}
        schematicLabel="Schematic illustration"
        schematicPosition="bottom-right"
        enterAtFrame={0}
        compact
        opaqueBackdrop
        y={824}
      />
    </SceneFrame>
  );
};

// =============================================================================
// Scene 17: s06c_bowtie_reveal (10.975s)
// =============================================================================
const s06c_bowtie_reveal: React.FC = () => {
  const { frame, at } = useScene();

  const attF = at("attention");
  const repF = at("reproduction");
  const motF = at("motivation");
  const forgetF = at("Forgetting the order");
  const retF = at("retention");

  const promptOut = fadeOut(frame, 0, 10);

  // Hovering badges smoothly disappear as they drop onto their matching strip tiles
  const hoverAttAlpha = fadeOut(frame, attF - 4, 8);
  const hoverRepAlpha = fadeOut(frame, repF - 4, 8);
  const hoverMotAlpha = fadeOut(frame, motF - 4, 8);

  const attDim = frame >= attF;
  const repDim = frame >= repF;
  const motDim = frame >= motF;
  const retFocus = frame >= forgetF;

  const steps: StepItem[] = [
    {
      label: "Attention",
      visualState: attDim ? "muted" : "white",
      badge: attDim
        ? { text: "Named key loop", accent: "gold", enterAtFrame: attF }
        : undefined,
    },
    {
      label: "Retention",
      accent: "purple",
      secondaryAccent: retFocus ? "coral" : undefined,
      visualState: retFocus ? "focus" : "white",
      glow: retFocus ? pulseWave(frame, retF, 30) : 0,
    },
    {
      label: "Reproduction",
      visualState: repDim ? "muted" : "white",
      badge: repDim
        ? { text: "Full tie when guided", accent: "gold", enterAtFrame: repF }
        : undefined,
    },
    {
      label: "Motivation",
      visualState: motDim ? "muted" : "white",
      badge: motDim
        ? { text: "Trying for dance", accent: "gold", enterAtFrame: motF }
        : undefined,
    },
  ];

  return (
    <SceneFrame background={STAGE_BG}>
      <Illustration
        poses={[{ src: "tie_student_puzzled_untied.png", atFrame: 0 }]}
        fullBleed
        initialScale={1.02}
        pushInOrigin="32% 45%"
      />

      {promptOut > 0.005 ? (
        <PromptCard
          text="Where does evidence point?"
          x={1104}
          y={74}
          width={604}
          fontSize={40}
          animateEnter={false}
          opacity={promptOut}
        />
      ) : null}

      {/* Hovering badges until each drops onto its matching step */}
      <PillBadge
        text={BOWTIE_BADGE_POS[0].text}
        x={BOWTIE_BADGE_POS[0].x}
        y={BOWTIE_BADGE_POS[0].y}
        color={GOLD}
        bgTint="rgba(244, 201, 93, 0.14)"
        animateEnter={false}
        opacity={hoverAttAlpha}
      />
      <PillBadge
        text={BOWTIE_BADGE_POS[1].text}
        x={BOWTIE_BADGE_POS[1].x}
        y={BOWTIE_BADGE_POS[1].y}
        color={GOLD}
        bgTint="rgba(244, 201, 93, 0.14)"
        animateEnter={false}
        opacity={hoverRepAlpha}
      />
      <PillBadge
        text={BOWTIE_BADGE_POS[2].text}
        x={BOWTIE_BADGE_POS[2].x}
        y={BOWTIE_BADGE_POS[2].y}
        color={GOLD}
        bgTint="rgba(244, 201, 93, 0.14)"
        animateEnter={false}
        opacity={hoverMotAlpha}
      />

      <PillBadge
        text="Lost order"
        x={1180}
        y={568}
        color={CORAL}
        bgTint="rgba(242, 106, 106, 0.16)"
        animateEnter={false}
      />

      <StepStrip
        steps={steps}
        schematicLabel="Schematic illustration"
        schematicPosition="bottom-right"
        enterAtFrame={0}
        compact
        opaqueBackdrop
        y={824}
      />
    </SceneFrame>
  );
};

// =============================================================================
// Scene 18: s07_close (20.3s)
// =============================================================================
const s07_close: React.FC = () => {
  const { frame, durationInFrames, scene, at } = useScene();

  const bowTieF = at("Bow tie clues pointed to retention");
  const humF = at("Humming showed stored rhythm");
  const fingersF = at("fingers not yet fast enough");
  const diffProblemsF = at("Different problems");
  const blameF = at("Before blaming the move");

  const echoPattern = scene.sfxCues?.[0]?.patternFrames ?? [humF, humF + 6, humF + 11];

  // Beat 1 -> Beat 2 transition just ahead of "Humming showed stored rhythm" so "Bow tie" clears cleanly
  const toViolinT = easeInOutCubic(progress(frame, humF - 14, 12));
  const bowStripAlpha = 1 - toViolinT;
  const studentAlpha = toViolinT;
  const violinStripY = lerp(586, 816, toViolinT);

  // Beat 3: settle hum strip on "Different problems", clear violin strip cleanly ahead of "Before blaming the move"
  const humStripAlpha = toViolinT * fadeOut(frame, diffProblemsF - 4, 12);
  const violinStripAlpha = fadeOut(frame, blameF - 14, 10);

  const bowSteps: StepItem[] = [
    { label: "Attention", visualState: "muted" },
    {
      label: "Retention",
      accent: "purple",
      secondaryAccent: "coral",
      visualState: "focus",
      glow: pulseWave(frame, bowTieF, 34),
    },
    { label: "Reproduction", visualState: "muted" },
    { label: "Motivation", visualState: "muted" },
  ];

  const violinSteps: StepItem[] = [
    { label: "Attention", visualState: "muted" },
    {
      label: "Retention",
      accent: "purple",
      visualState: "soft",
      badge: { text: "Rhythm stored", accent: "gold", animateEnter: false },
    },
    {
      label: "Reproduction",
      accent: "teal",
      secondaryAccent: "coral",
      visualState: "focus",
      glow: pulseWave(frame, fingersF, 36),
      badge: {
        text: "Fingers not yet fast enough",
        accent: "gold",
        animateEnter: false,
        pulseAtFrame: fingersF,
      },
    },
    { label: "Motivation", visualState: "muted" },
  ];

  return (
    <SceneFrame background={STAGE_BG}>
      {/* Full-frame violin student Pose 4 of 5 returns on "Humming showed stored rhythm" */}
      {studentAlpha > 0.005 ? (
        <Illustration
          poses={[{ src: "student_lifting_bow.png", atFrame: 0 }]}
          fullBleed
          opacity={studentAlpha}
          pushIn={0.02}
          pushInRange={[humF, durationInFrames]}
          pushInOrigin="34% 48%"
        />
      ) : null}

      {/* Top stacked strip: "Bow tie" (Beat 1) */}
      {bowStripAlpha > 0.005 ? (
        <StepStrip
          steps={bowSteps}
          stripLabel="Bow tie"
          schematicLabel="Schematic illustration"
          schematicPosition="top-right"
          enterAtFrame={0}
          opacity={bowStripAlpha}
          compact
          opaqueBackdrop
          y={184}
        />
      ) : null}

      {/* Aligned PURPLE "Hummed" beat strip with 3-tone echo synced to 06_hum_echo.wav */}
      {humStripAlpha > 0.005 ? (
        <BeatStrip
          label="Hummed"
          labelColor="gold"
          mode="aligned"
          tickGroups={RHYTHM_GROUPS}
          accentTicks={RHYTHM_ACCENTS}
          dotAccent="purple"
          animateEnter={false}
          dotPulseFrames={echoPattern}
          showSchematicTag
          schematicLabel="Schematic illustration"
          schematicPosition="top-right"
          x={1084}
          y={136}
          width={740}
          height={220}
          opacity={humStripAlpha}
        />
      ) : null}

      {/* Bottom strip: "Violin" (glides cleanly to lower quarter, clears on "Before blaming the move") */}
      {violinStripAlpha > 0.005 ? (
        <StepStrip
          steps={violinSteps}
          stripLabel="Violin"
          schematicLabel={bowStripAlpha < 0.5 ? "Schematic illustration" : undefined}
          schematicPosition="bottom-right"
          enterAtFrame={0}
          opacity={violinStripAlpha}
          compact
          opaqueBackdrop
          y={violinStripY}
        />
      ) : null}

      {/* Crisp white closing bar on "Before blaming the move" */}
      <PromptCard
        text="Weigh clues for each step"
        x={520}
        y={892}
        width={880}
        fontSize={44}
        enterAtFrame={Math.max(0, blameF - 4)}
      />
    </SceneFrame>
  );
};

// =============================================================================
// Scene 19: s08_end (9.0s silent — NO countdown ring)
// 0.0s..3.0s: Take-home line alone centered
// 3.0s..9.0s: Glide up + thin GOLD divider + 4 stacked level rows with "High school (this level):"
// =============================================================================
const s08_end: React.FC = () => {
  return (
    <SceneFrame background={STAGE_BG}>
      <EndCard
        accent="teal"
        dividerAccent="gold"
        revealStripAtFrame={90}
        startLiftAtReveal
        stripTop={248}
      />
    </SceneFrame>
  );
};

export const scenes: SceneMap = {
  s01_open,
  s01b_listen,
  s02_watch_model,
  s02b_title,
  s03_two_clues,
  s03b_hold,
  s04_predict,
  s04b_predict_hold,
  s05a_tap_slow,
  s05b_tap_slow_hold,
  s05c_tap_fast,
  s05d_tap_fast_hold,
  s05e_body_payoff_hum,
  s05f_hum_verdict,
  s06a_bowtie_try,
  s06b_bowtie_hold,
  s06c_bowtie_reveal,
  s07_close,
  s08_end,
};
