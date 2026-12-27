/* =============================================================================
   Courses
   -----------------------------------------------------------------------------
   A course is an ordered list of units, and a unit is an ordered list of lesson
   slugs. Membership is by slug (as the homepage units always were) so a typo or
   an unmapped lesson is visible: a lesson whose `course` names a course here but
   whose slug is in none of its units lands in a "New" unit on that course's
   page. It is never silently dropped.

   A lesson says which course it belongs to with `course:` in its frontmatter
   (default "biochemistry"). The homepage shows one card per course, core courses
   first and electives below. Every course has a page at /courses/<slug>/, and
   that page (and its homepage card) exists only once the course has at least one
   published lesson, so adding a course here changes nothing on the live site
   until a lesson in it stops being a draft. A hidden course and all its lessons
   remain private even then; astro dev includes hidden courses and drafts.
   ============================================================================ */

export interface Unit {
  name: string;
  slugs: string[];
  /** Cross-course reading links; these lessons keep their original course and numbering. */
  reuseSlugs?: string[];
}

export type CourseSubject = 'biology' | 'psychology' | 'sociology' | 'physics';
/** The columns ideas are compared in across subjects. Neuroscience is a lane inside biology. */
export type CourseLane = CourseSubject | 'neuroscience';

export interface Course {
  slug: string;
  title: string;
  /** Broad subject for course spines and future subject-aware browsing. Defaults to biology. */
  subject?: CourseSubject;
  /** Position in the subject spine, from ages 5–10 through the college course sequence. */
  subjectStep?: 1 | 2 | 3 | 4 | 5;
  /** Defaults to the course's subject. The neuroscience courses have their own lane. */
  lane?: CourseLane;
  /** Where the course sits academically; the homepage lists each tier separately.
   *  families: hands-on activities for ages 5–10, written for the parent or K–5 teacher (Virginia K–4 SOL).
   *  highschool: Virginia Standards of Learning courses for grades 7–12.
   *  foundation: intro courses for the first two years (1000-2000 level).
   *  core: the 3000-level courses every biology major takes.
   *  elective: 3000-level subjects taken further.
   *  advanced: 4000-level and above, built around current research. */
  tier: 'families' | 'highschool' | 'foundation' | 'core' | 'elective' | 'advanced';
  /** True when the course covers material the MCAT tests; shown as a tag on the homepage card. */
  mcat?: boolean;
  /** Hidden courses and their lessons appear only in astro dev. Flip this to publish. */
  hidden?: boolean;
  /** Use the unit slug sequence instead of frontmatter order (for a planned course). */
  orderByUnits?: boolean;
  /** Keep the framework visible while its lessons are being written. */
  keepEmptyUnits?: boolean;
  /** Grades 7–12 courses only: the step the course sits on in the depth ladder
   *  (1 Life Science, grade 7; 2 Biology; 3 AP Biology). Defaults to 2.
   *  Psychology uses the same steps: 1 Brain and Behavior (middle school), 3 AP Psychology. */
  ladderStep?: 1 | 2 | 3;
  /** A short level note shown after the band name, when the band alone undersells the course.
   *  Never an exam claim. */
  levelNote?: string;
  /** One line under the title on the course page and on the homepage card. */
  tagline: string;
  /** A short paragraph for the course page. */
  blurb: string;
  /** Example searches shown in the course page's search box; the site-wide default is used if absent. */
  searchHint?: string;
  units: Unit[];
}

export const SOCIOLOGY_MCAT = 'Introductory Sociology complements Introductory Psychology. It covers the sociology portion of the MCAT’s Psychological, Social, and Biological Foundations of Behavior section, including the social aspects of Foundational Concepts 7 to 10.';

/* Order is the suggested path: within each tier, courses appear in the order a student
   should take them (the homepage numbers the core courses). */
const COURSE_DEFINITIONS: Course[] = [
  {
    slug: 'biology-together',
    title: 'Biology Together',
    subject: 'biology',
    subjectStep: 1,
    tier: 'families',
    mcat: false,
    tagline: 'Hands-on biology activities for ages 5–10, written for parents and K–5 teachers.',
    searchHint: 'Try “seeds”, “camouflage”, “earthworms”…',
    blurb:
      'Thirty-one short activities a parent or teacher can run with children aged 5 to 10, using cheap things from around the house. The page is for the grown-up; the child does the activity away from the screen. Each one gives the big idea in plain words, the steps, questions that get a child to predict before they look, what children often think and how to answer, safety notes, an easier and a harder version, and an observation sheet to print. They follow the life science strand of Virginia’s kindergarten to grade 4 science standards, and each links one step up to the matching grade 7 Life Science lesson where there is one.',
    units: [
      { name: 'Alive and growing', slugs: ['alive-or-not', 'wake-up-a-seed', 'like-parent-not-the-same'] },
      { name: 'Our senses', slugs: ['mystery-feely-bag', 'smell-detectives', 'listening-walk'] },
      { name: 'What plants need and how they work', slugs: ['what-plants-need', 'plant-parts-we-eat', 'thirsty-celery', 'leaf-detectives'] },
      { name: 'Flowers, seeds and life cycles', slugs: ['flower-take-apart', 'bean-to-bean', 'seeds-on-the-move', 'mealworm-metamorphosis'] },
      { name: 'Animal bodies, homes and adaptations', slugs: ['fur-feathers-scales', 'beak-buffet', 'blubber-glove', 'camouflage-hunt', 'backyard-habitat-hunt', 'fossil-prints'] },
      { name: 'Food chains, soil and decomposers', slugs: ['food-chain-web', 'rot-detectives', 'soil-shake', 'earthworm-choices'] },
      { name: 'Seasons and living things', slugs: ['adopt-a-tree', 'sleep-or-travel', 'hidden-leaf-colors'] },
      { name: 'Virginia and Chesapeake nature', slugs: ['watershed-in-a-pan', 'roots-hold-the-soil', 'creek-critters', 'leaf-blanket'] },
    ],
  },
  {
    slug: 'minds-together',
    title: 'Minds Together',
    subject: 'psychology',
    subjectStep: 1,
    tier: 'families',
    hidden: false,
    orderByUnits: true,
    keepEmptyUnits: true,
    mcat: false,
    tagline: 'Hands-on psychology activities for ages 5–10, written for parents and K–5 teachers.',
    searchHint: 'Try “attention”, “memory”, “habits”…',
    blurb:
      'Thirty-one short activities a parent or teacher can run with children aged 5 to 10 using ordinary household materials. Children investigate perception, attention, memory, practice, habits, body clues, problem solving and fair tests away from the screen. Each guide gives the adult clear steps, questions for two age ranges, safety notes and a printable observation sheet.',
    units: [
      { name: 'Eyes, Ears and What the Brain Adds', slugs: ['be-the-brain', 'blind-spot-hunt', 'same-size-different-look', 'two-eyes-one-aim', 'warm-cold-getting-used-to-it', 'catch-a-ruler'] },
      { name: 'Paying Attention', slugs: ['counting-trap', 'color-words-gone-wrong', 'one-job-or-two', 'find-the-odd-one-out', 'noise-and-focus'] },
      { name: 'Remembering and Forgetting', slugs: ['memory-span-game', 'group-it-to-keep-it', 'first-last-middle', 'practice-now-or-spread-it-out', 'pass-the-story-along'] },
      { name: 'Learning, Practice and Habits', slugs: ['try-check-change', 'practice-makes-a-curve', 'watch-and-copy', 'breaking-a-tiny-habit', 'same-signal-new-meaning'] },
      { name: 'Sleep, Clocks and Body Clues', slugs: ['day-and-night-log', 'bright-room-dark-room', 'heartbeats-on-the-move', 'steady-breath-steady-hand', 'faces-voices-posture'] },
      { name: 'Thinking, Puzzles and Working Together', slugs: ['sort-it-two-ways', 'wait-for-a-bigger-turn', 'see-from-another-seat', 'same-facts-different-picture', 'fair-test-of-a-claim'] },
    ],
  },
  {
    slug: 'life-science',
    title: 'Life Science',
    subject: 'biology',
    subjectStep: 2,
    tier: 'highschool',
    ladderStep: 1,
    mcat: false,
    tagline: 'Grade 7 Life Science, aligned to the Virginia Standards of Learning, with supports for every reader.',
    searchHint: 'Try “osmosis”, “food web”, “Punnett square”…',
    blurb:
      'A complete grade 7 Life Science course built on the Virginia Life Science Standards of Learning (LS.1 to LS.11). Every lesson opens with something you can see, runs a simulation, works with real data (much of it from Virginia and the Chesapeake Bay), and ends in claim, evidence and reasoning. A supports switch adds word banks, sentence frames and labeled diagrams without changing the task, and a depth ladder links each idea one step up to the matching high school Biology lesson.',
    units: [
      { name: 'Cells', slugs: ['cells-everywhere', 'inside-a-cell', 'plant-and-animal-cells', 'cells-divide', 'diffusion-and-osmosis'] },
      { name: 'Organizing and classifying life', slugs: ['levels-of-organization', 'sorting-living-things', 'domains-kingdoms-and-dna'] },
      { name: 'Energy for life', slugs: ['photosynthesis-feeds-the-world', 'releasing-energy-from-food', 'photosynthesis-and-respiration-partners'] },
      { name: 'Matter and energy in ecosystems', slugs: ['food-webs-and-energy', 'producers-consumers-decomposers', 'carbon-and-water-cycles', 'nitrogen-for-life'] },
      { name: 'Living together', slugs: ['predators-and-prey', 'competition-and-cooperation', 'living-together-symbiosis', 'habitat-and-niche', 'land-and-water-ecosystems', 'adaptations-for-survival'] },
      { name: 'Changing ecosystems', slugs: ['daily-and-seasonal-rhythms', 'populations-rise-and-fall', 'eutrophication-and-big-changes', 'people-change-habitats', 'restoring-ecosystems'] },
      { name: 'Heredity', slugs: ['dna-the-code-of-life', 'reproduction-and-meiosis', 'predicting-traits', 'inherited-or-acquired'] },
      { name: 'Change over time', slugs: ['mutations-and-variation', 'natural-selection-in-action', 'evidence-for-change', 'extinction-and-survival'] },
    ],
  },
  {
    slug: 'brain-and-behavior',
    title: 'Brain and Behavior',
    subject: 'psychology',
    subjectStep: 2,
    tier: 'highschool',
    ladderStep: 1,
    hidden: false,
    orderByUnits: true,
    keepEmptyUnits: true,
    mcat: false,
    tagline: 'A middle school course about signals, memory, learning, stress and social behavior.',
    searchHint: 'Try “memory”, “stress”, “multitasking”…',
    blurb:
      'A middle school course on how the nervous system handles signals and how attention, memory, learning, habits, stress and groups shape behavior. Lessons use observable evidence, simple data and health-literacy skills without diagnosing disorders or making medical claims.',
    units: [
      { name: 'Signals From World to Brain', slugs: ['observation-versus-experiment', 'stimulus-receptor-response', 'nervous-system-highway', 'brain-regions-and-changing-connections', 'sensors-versus-brains', 'touch-smell-taste-body-position', 'brain-fills-in-blanks'] },
      { name: 'Attention, Memory and Study Science', slugs: ['limited-attention-multitasking', 'memories-built-and-rebuilt', 'forgetting-curves-and-practice', 'sleep-and-daily-clock', 'screens-algorithms-attention'] },
      { name: 'Learning, Habits and Choices', slugs: ['learning-pairing-consequences', 'learning-by-watching', 'habit-loops-and-goals', 'thinking-shortcuts-and-decisions'] },
      { name: 'Stress, Body Systems and Coping', slugs: ['body-alarm-system', 'emotion-signals-and-appraisals', 'everyday-stress-and-coping', 'reliable-health-information'] },
      { name: 'Peers, Groups and Communication', slugs: ['growing-up-teen-body-brain-sleep', 'groups-shape-choices', 'boundaries-and-consent', 'conflict-and-perspectives', 'stereotypes-fairness-speaking-up'] },
      { name: 'Testing Ideas About Behavior', slugs: ['correlation-is-not-cause', 'samples-averages-misleading-graphs', 'checking-brain-claims'] },
    ],
  },
  {
    slug: 'high-school-biology',
    title: 'Biology',
    subject: 'biology',
    subjectStep: 3,
    tier: 'highschool',
    mcat: false,
    tagline: 'High school Biology, aligned to the Virginia Standards of Learning, with supports for every reader.',
    searchHint: 'Try “osmosis”, “Punnett square”, “blue crab”…',
    blurb:
      'A complete high school Biology course for grades 9 and 10, built on the Virginia Biology Standards of Learning (BIO.1 to BIO.8). Every lesson opens with a phenomenon, runs a simulation, works with real data (much of it from Virginia and the Chesapeake Bay), and ends in claim, evidence and reasoning. A supports switch adds word banks, sentence frames and labeled diagrams without changing the task, and a depth ladder links each idea one step down to grade 7 Life Science and one step up to Biology II and college.',
    units: [
      {
        name: 'The chemistry of life',
        slugs: ['nature-of-science', 'water-and-life', 'macromolecules', 'enzymes-at-work', 'photosynthesis-energy-capture', 'respiration-and-atp'],
      },
      {
        name: 'Cells',
        slugs: ['cell-theory-evidence', 'organelles-as-a-system', 'crossing-the-membrane', 'homeostasis-in-action', 'cell-cycle-and-mitosis', 'one-cell-or-many'],
      },
      {
        name: 'Bacteria and viruses',
        slugs: ['living-or-not', 'how-microbes-multiply', 'microbes-in-ecosystems', 'germs-vaccines-antibiotics'],
      },
      {
        name: 'DNA and inheritance',
        slugs: ['dna-structure-and-copying', 'discovering-dna-structure', 'protein-synthesis', 'meiosis-and-variation', 'punnett-squares', 'beyond-dominance', 'genetic-engineering'],
      },
      {
        name: 'Classifying life',
        slugs: ['building-a-tree-of-life', 'domains-and-kingdoms', 'classification-changes'],
      },
      {
        name: 'Evolution',
        slugs: ['evidence-for-evolution', 'variation-and-survival', 'natural-selection-and-speciation'],
      },
      {
        name: 'Ecosystems',
        slugs: ['ecology-basics-and-biomes', 'carrying-capacity', 'energy-in-ecosystems', 'matter-cycles', 'succession-in-virginia', 'chesapeake-under-pressure'],
      },
    ],
  },
  {
    slug: 'psychology',
    title: 'AP Psychology',
    subject: 'psychology',
    subjectStep: 3,
    tier: 'highschool',
    ladderStep: 3,
    hidden: false,
    orderByUnits: true,
    keepEmptyUnits: true,
    mcat: false,
    tagline: 'AP-level high school psychology, from research methods and the brain to social behavior and mental health.',
    searchHint: 'Try “memory”, “conditioning”, “personality”…',
    blurb:
      'A high school psychology course taught at AP level and aligned to the APA national standards. Its six units are one possible sequence: science practices first, then biological bases of behavior, cognition, development and learning, social psychology and personality, and mental and physical health.',
    units: [
      { name: 'Unit 0 Science Practices', slugs: ['psychology-as-science', 'research-designs-in-psychology', 'distributions-significance-replication', 'psychological-research-ethics', 'reading-a-study-and-arguing-from-evidence'] },
      { name: 'Unit 1 Biological Bases of Behavior', slugs: ['neurons-synapses-brain-organization', 'genes-environment-neuroplasticity', 'sleep-dreams-circadian-rhythms', 'altered-states-and-drugs', 'sensory-thresholds-and-systems'] },
      { name: 'Unit 2 Cognition', slugs: ['attention-and-perceptual-organization', 'encoding-storage-and-retrieval', 'eyewitness-memory-and-reconstruction', 'thinking-and-judgment-biases', 'intelligence-theories-tests-misuse'] },
      { name: 'Unit 3 Development and Learning', slugs: ['infancy-and-child-development', 'contexts-parents-lifespan-stages', 'adolescence-adulthood-aging', 'classical-conditioning', 'operant-and-observational-learning', 'language-acquisition-and-thought'] },
      { name: 'Unit 4 Social Psychology and Personality', slugs: ['personality-traits-and-social-cognition', 'traits-situations-behavior', 'attributions-and-attitudes', 'conformity-obedience-groups', 'prejudice-aggression-prosocial-behavior', 'culture-diversity-gender', 'motivation-drives-incentives-goals', 'emotion-body-appraisal-expression'] },
      { name: 'Unit 5 Mental and Physical Health', slugs: ['stress-health-coping', 'disorders-and-stigma', 'categories-of-psychological-disorders', 'dissociative-eating-personality-disorders', 'evidence-based-therapy-and-medication', 'mental-health-care-ethics-law'] },
    ],
  },
  {
    slug: 'sociology',
    title: 'Sociology',
    subject: 'sociology',
    subjectStep: 3,
    tier: 'highschool',
    hidden: false,
    orderByUnits: true,
    keepEmptyUnits: true,
    mcat: false,
    tagline: 'High school sociology, from family and school to inequality and social change.',
    searchHint: 'Try “culture”, “social roles”, “migration”…',
    blurb:
      'Who gets to take calculus? Why do some people put off a visit to the doctor? This course uses surveys, census data and everyday examples to study how groups and institutions shape people’s choices and opportunities.',
    units: [
      { name: 'Studying Society', slugs: ['a-commute-in-context', 'three-views-of-school', 'asking-about-trust', 'counting-a-school'] },
      { name: 'Culture and Socialization', slugs: ['objects-and-values', 'new-tools-old-rules', 'learning-to-belong', 'many-roles-one-day'] },
      { name: 'Groups and Rules', slugs: ['circles-of-support', 'when-groups-make-rules', 'rules-reports-and-crime', 'why-people-break-rules'] },
      { name: 'Social Institutions', slugs: ['homes-and-families', 'belonging-and-belief', 'who-gets-calculus', 'government-and-the-economy', 'rules-at-work'] },
      { name: 'Inequality and Life Chances', slugs: ['income-and-a-head-start', 'categories-and-gaps', 'prejudice-discrimination-segregation', 'jobs-and-gender', 'rent-and-opportunity', 'a-visit-put-off'] },
      { name: 'Population and Social Change', slugs: ['reading-an-age-pyramid', 'moving-and-belonging', 'connected-but-unequal', 'weighing-change'] },
    ],
  },
  {
    slug: 'high-school-physics',
    title: 'High School Physics',
    subject: 'physics',
    subjectStep: 3,
    tier: 'highschool',
    orderByUnits: true,
    tagline: 'Use motion graphs and forces to explain how objects move.',
    searchHint: 'Try “free fall”, “balanced forces”, “projectile motion”…',
    blurb: 'Read motion graphs, use force diagrams to explain pushes and friction, and predict how objects fall, fly and turn.',
    units: [
      { name: 'Motion', slugs: ['physics-speeding-up', 'physics-falling'] },
      { name: 'Forces', slugs: ['physics-glide', 'physics-pushes', 'physics-scale'] },
      { name: 'Curves and gravity', slugs: ['physics-projectile', 'physics-circle'] },
    ],
  },
  {
    slug: 'ap-biology',
    title: 'AP® Biology exam preparation',
    tier: 'highschool',
    ladderStep: 3,
    hidden: false,
    orderByUnits: true,
    keepEmptyUnits: true,
    mcat: false,
    tagline: 'Eight AP Biology units, with quantitative problems and science practices where you need them.',
    searchHint: 'Try “water potential”, “chi-square”, “chemiosmosis”…',
    blurb:
      'Prepare for the AP Biology exam with lessons at introductory college depth, linked readings from existing courses, and practice in experiments, graphs, statistics and scientific arguments. The eight units follow the AP framework, between high school Biology and the college core courses.',
    // DESIGN.md §§4.1–4.2. AP codes identify the planned lessons; absent slugs render no links.
    units: [
      {
        name: 'Unit 1 Chemistry of Life',
        // S-1 precedes the unit content.
        slugs: ['ap-experimental-design', // AP S-1
          'ap-polymers-sugars-fats', // AP 1-A
          'ap-nucleic-acids-proteins'], // AP 1-B
        reuseSlugs: ['water-and-life'],
      },
      {
        name: 'Unit 2 Cells',
        slugs: ['ap-graphs-error-bars', // AP S-2: with Unit 2
          'ap-membrane-structure', // AP 2-A
          'ap-membrane-transport', // AP 2-B
          'ap-water-potential', // AP 2-C
          'ap-compartments-endosymbiosis'], // AP 2-D
        reuseSlugs: ['organelles-as-a-system', 'size-and-scaling'],
      },
      {
        name: 'Unit 3 Cellular Energetics',
        slugs: ['ap-enzymes', // AP 3-A
          'ap-cellular-energy', // AP 3-B
          'ap-photosynthesis', // AP 3-C
          'ap-respiration-glucose-to-carriers', // AP 3-D
          'ap-etc-chemiosmosis-fermentation'], // AP 3-E (pilot)
      },
      {
        name: 'Unit 4 Cell Communication and Cell Cycle',
        slugs: ['ap-cell-signaling', // AP 4-A
          'ap-signal-pathway-changes', // AP 4-B
          'ap-cell-cycle-regulation', // AP 4-C
          'ap-free-response-writing'], // AP S-4: after Unit 4 content
        reuseSlugs: ['homeostasis-in-action', 'tissues-and-homeostasis', 'cell-cycle-and-mitosis'],
      },
      {
        name: 'Unit 5 Heredity',
        slugs: ['ap-meiosis-mendel', // meiosis and Mendel's laws: before AP S-3
          'ap-chi-square', // AP S-3 (pilot): before AP 5-A
          'ap-linkage-sex-linkage', // AP 5-A
          'ap-environment-phenotype'], // AP 5-B
        reuseSlugs: ['chromosomes-and-meiosis', 'chromosome-changes', 'probability-and-crosses',
          'meiosis-and-variation', 'punnett-squares'],
      },
      {
        name: 'Unit 6 Gene Expression and Regulation',
        slugs: ['ap-dna-packing-replication', // AP 6-A
          'ap-transcription-processing', // AP 6-B
          'ap-translation', // AP 6-C
          'ap-operons', // AP 6-D
          'ap-eukaryotic-regulation', // AP 6-E
          'ap-mutations', // AP 6-F
          'ap-biotechnology'], // after AP 6-F
        reuseSlugs: ['genetic-engineering', 'recombinant-dna-and-pcr'],
      },
      {
        name: 'Unit 7 Natural Selection',
        slugs: ['ap-natural-selection', // before AP 7-A
          'ap-artificial-selection', // AP 7-A
          'ap-drift-gene-flow', // AP 7-B
          'ap-hardy-weinberg', // AP 7-C
          'ap-common-ancestry', // AP 7-D
          'ap-speciation', // AP 7-E
          'ap-origins-of-life'], // AP 7-F (pilot)
        reuseSlugs: ['variation-and-survival', 'natural-selection-and-speciation',
          'selection-in-ecological-context', 'evidence-for-evolution',
          'reading-phylogenetic-trees', 'building-a-tree-of-life'],
      },
      {
        name: 'Unit 8 Ecology',
        slugs: ['ap-behavior', // AP 8-A
          'ap-energy-budgets', // AP 8-B
          'ap-population-growth', // AP 8-C (pilot)
          'ap-communities', // AP 8-D
          'ap-biodiversity-disruptions', // AP 8-E
          'ap-succession-climate-habitat'], // after AP 8-E
        reuseSlugs: ['matter-cycles', 'chesapeake-under-pressure'],
      },
    ],
  },
  {
    slug: 'organismal-biology',
    title: 'Organismal Biology',
    subject: 'biology',
    subjectStep: 4,
    tier: 'foundation',
    mcat: true,
    tagline: 'How animals and plants are built and how their organs keep them alive.',
    searchHint: 'Try “nephron”, “hemoglobin”, “auxin”…',
    blurb:
      'An introductory course for first- and second-year students. It starts with the problems every organism has to solve and the diversity of ways life solves them, then takes the animal body one system at a time (control, circulation, breathing, digestion, salt and water, immunity, muscle, reproduction and development) and ends with how plants grow, move water and sugar, feed, sense and reproduce.',
    /* Sequence set 2026-10-19, modelled on UVA BIOL 2200 without the laboratory. */
    units: [
      {
        name: 'Organisms and their diversity',
        slugs: ['organism-problems', 'size-and-scaling', 'microbes-protists-fungi', 'animal-body-plans', 'plant-diversity-life-cycles'],
      },
      {
        name: 'Control and constancy',
        slugs: ['tissues-and-homeostasis', 'nervous-control', 'endocrine-system', 'thermoregulation'],
      },
      {
        name: 'Supply and exchange',
        slugs: ['circulation-and-heart', 'blood-and-vessels', 'gas-exchange', 'oxygen-transport', 'digestive-systems'],
      },
      {
        name: 'Water, salts and wastes',
        slugs: ['osmoregulation', 'kidney'],
      },
      {
        name: 'Defense, movement and reproduction',
        slugs: ['innate-immunity', 'adaptive-immunity', 'muscle-and-movement', 'animal-reproduction', 'animal-development'],
      },
      {
        name: 'How plants work',
        slugs: ['plant-body-and-growth', 'plant-transport', 'plant-nutrition', 'plant-signals', 'plant-reproduction'],
      },
    ],
  },
  {
    slug: 'introductory-psychology',
    title: 'Introductory Psychology',
    subject: 'psychology',
    subjectStep: 4,
    tier: 'foundation',
    hidden: false,
    orderByUnits: true,
    keepEmptyUnits: true,
    mcat: true,
    tagline: 'A first college psychology course, including the psychology content tested on the MCAT.',
    searchHint: 'Try “signal detection”, “memory”, “social influence”…',
    blurb:
      'A first college course in psychological science, from research methods and biological bases through sensation, cognition, development, personality, social behavior, disorders and treatment. It covers the psychology portion of the MCAT, Foundational Concepts 6 to 8. Sociology comes in a later Introductory Sociology course.',
    units: [
      { name: 'Psychological Science and Methods', slugs: ['psychological-science-validity', 'quantitative-reasoning-in-psychology'] },
      { name: 'Biological Bases of Behavior', slugs: ['neurons-and-neural-communication', 'brain-imaging-and-behavior', 'neurotransmitters-hormones-behavioral-genetics', 'genes-evolution-and-behavior', 'brain-development-sensitive-periods'] },
      { name: 'Sensation and Perception', slugs: ['psychophysics-and-signal-detection', 'senses-behavioral-perspectives', 'perceptual-constancies-and-integration'] },
      { name: 'Consciousness, Sleep and Psychoactive Drugs', slugs: ['consciousness-sleep-circadian-rhythms', 'drugs-reward-and-addiction'] },
      { name: 'Attention, Memory, Cognition and Language', slugs: ['selective-and-divided-attention', 'memory-architecture-and-consolidation', 'retrieval-forgetting-memory-dysfunction', 'problem-solving-and-judgment', 'intelligence-and-its-measurement', 'language-structure-acquisition-pathways'] },
      { name: 'Learning, Motivation, Emotion and Stress', slugs: ['habituation-and-classical-conditioning', 'operant-conditioning-and-observational-learning', 'motivation-homeostasis-drives-incentives', 'emotion-theories-and-physiology', 'stress-theories-and-coping'] },
      { name: 'Lifespan Development, Identity and Personality', slugs: ['cognitive-moral-socioemotional-development', 'self-concept-and-social-identity', 'personality-biological-and-social-cognitive'] },
      { name: 'Social Thinking, Influence and Interaction', slugs: ['attitudes-persuasion-and-dissonance', 'social-influence-and-group-dynamics', 'social-cognition-stereotypes-prejudice', 'interpersonal-behavior-and-self-presentation'] },
      { name: 'Psychological Disorders and Evidence-Based Treatment', slugs: ['psychopathology-diagnosis-and-stigma', 'anxiety-ocd-trauma-somatic-disorders', 'depressive-and-bipolar-disorders', 'schizophrenia-dissociation-personality-disorders', 'psychological-and-biomedical-therapies'] },
    ],
  },
  {
    slug: 'introductory-sociology',
    title: 'Introductory Sociology',
    subject: 'sociology',
    subjectStep: 4,
    tier: 'foundation',
    hidden: false,
    orderByUnits: true,
    keepEmptyUnits: true,
    mcat: true,
    tagline: 'A first college course in sociology, from social interaction to institutions, inequality and population change.',
    searchHint: 'Try “social networks”, “mobility”, “health disparities”…',
    blurb:
      'Compare sociological theories and use data to examine how social networks, schools, workplaces and health care systems shape people’s lives. ' + SOCIOLOGY_MCAT,
    units: [
      { name: 'Sociological Theory and Evidence', slugs: ['from-biography-to-pattern', 'theories-of-social-order', 'measuring-social-trust', 'samples-weights-and-inference'] },
      { name: 'Culture, Socialization and Interaction', slugs: ['culture-and-transmission', 'platforms-and-popular-culture', 'identity-through-others', 'status-roles-and-performance'] },
      { name: 'Groups, Organizations and Control', slugs: ['networks-and-support', 'bureaucracy-and-dissent', 'deviance-and-social-control'] },
      { name: 'Stratification and Identity', slugs: ['class-capital-and-mobility', 'poverty-in-a-global-economy', 'racial-formation-and-discrimination', 'gender-sexuality-and-work'] },
      { name: 'Institutions and Power', slugs: ['kinship-marriage-and-care', 'religion-and-modernity', 'schooling-and-reproduction', 'authority-and-government', 'crime-policing-and-prisons', 'labor-markets-and-benefits'] },
      { name: 'Population and Place', slugs: ['cohorts-and-population-change', 'migration-and-membership', 'urban-change-and-exposure'] },
      { name: 'Health and Collective Change', slugs: ['medicine-as-an-institution', 'health-gradients-and-care', 'collective-action-and-change'] },
    ],
  },
  {
    slug: 'college-physics-1',
    title: 'College Physics 1',
    subject: 'physics',
    subjectStep: 4,
    tier: 'foundation',
    levelNote: 'algebra-based',
    orderByUnits: true,
    tagline: 'Algebra-based mechanics and fluid flow.',
    searchHint: 'Try “torque”, “lever arm”, “pipe flow”…',
    blurb: 'Use torque to work out how hard muscles pull, and use pressure and resistance to predict flow through pipes.',
    units: [
      { name: 'Turning, holding, stretching', slugs: ['physics-muscles-pull-hard'] },
      { name: 'Fluids', slugs: ['physics-narrow-pipes'] },
    ],
  },
  {
    slug: 'college-physics-2',
    title: 'College Physics 2',
    subject: 'physics',
    subjectStep: 5,
    tier: 'foundation',
    levelNote: 'algebra-based',
    orderByUnits: true,
    tagline: 'Algebra-based electric fields and voltage.',
    searchHint: 'Try “electric field”, “voltage”, “equipotential”…',
    blurb: 'Use voltage measurements to find the direction and strength of an electric field, from metal plates to cell membranes.',
    units: [{ name: 'Charge and voltage', slugs: ['physics-field-from-voltage'] }],
  },
  {
    slug: 'cell-biology',
    title: 'Cell Biology',
    tier: 'core',
    mcat: true,
    tagline: 'How a eukaryotic cell is built, moves things around, divides and lives among other cells.',
    searchHint: 'Try “Golgi”, “kinesin”, “mitosis”…',
    blurb:
      'A core course for biology majors and premedical students. It starts with how cells are measured and how experiments tell mechanisms apart, then follows membranes and compartments, the traffic of proteins and vesicles, the cytoskeleton and motors, the cell cycle, division and cell death, and ends with cells in tissues: adhesion, epithelia, stem cells and cell state.',
    /* Sequence set 2026-10-17 from a curriculum benchmark (six university courses, four textbooks). */
    units: [
      {
        name: 'Seeing and testing cells',
        slugs: ['cell-map', 'measured-eukaryotic-cell', 'microscopy-and-images', 'experiments-that-distinguish'],
      },
      {
        name: 'Membranes and compartments',
        slugs: ['membrane-organization-topology', 'membrane-transport', 'organelles-as-environments', 'protein-sorting', 'nuclear-transport', 'quality-control-and-autophagy', 'nuclear-architecture-condensates'],
      },
      {
        name: 'Traffic and movement',
        slugs: ['vesicle-traffic', 'secretory-pathway', 'endocytosis', 'cell-communication', 'cytoskeleton-dynamics', 'molecular-motors', 'migration-and-cilia'],
      },
      {
        name: 'Division and cell loss',
        slugs: ['cell-cycle-control', 'checkpoints', 'mitosis', 'cytokinesis', 'cell-death'],
      },
      {
        name: 'Cells in tissues',
        slugs: ['adhesion-and-ecm', 'epithelia', 'stem-cells', 'cell-state-and-disease', 'cellbio-experimental-design'],
      },
    ],
  },
  {
    slug: 'genetics',
    title: 'Genetics and Molecular Biology',
    tier: 'core',
    mcat: true,
    tagline: 'How traits are inherited, and how DNA stores, copies and uses the information.',
    searchHint: 'Try “Mendel”, “lac operon”, “CRISPR”…',
    blurb:
      'A core course for biology majors and premedical students. It starts with Mendel and the logic of crosses, follows the gene onto chromosomes and into DNA, then shows how genes are copied, changed, expressed and controlled, how modern tools read and edit genomes, and how genetics works across populations and complex traits.',
    /* Sequence set 2026-10-17 from a curriculum benchmark (six university courses, four textbooks). */
    units: [
      {
        name: 'Inheritance',
        slugs: ['mendels-peas', 'chromosomes-and-meiosis', 'probability-and-crosses', 'extending-mendel', 'pedigrees', 'sex-linkage-and-beyond'],
      },
      {
        name: 'Mapping and gene function',
        slugs: ['linkage-and-mapping', 'three-point-mapping', 'complementation-and-pathways', 'quantitative-genetics', 'chromosome-changes', 'bacterial-and-phage-genetics'],
      },
      {
        name: 'DNA: copying, changing, repairing',
        slugs: ['dna-the-genetic-material', 'dna-replication', 'mutation', 'dna-repair-and-recombination', 'mobile-dna-and-transposition'],
      },
      {
        name: 'From gene to protein, and its control',
        slugs: ['transcription', 'rna-processing', 'genetic-code-and-translation', 'lac-operon', 'eukaryotic-regulation', 'cancer-genetics'],
      },
      {
        name: 'Tools and genomes',
        slugs: ['recombinant-dna-and-pcr', 'sequencing-and-genomes', 'crispr-and-functional-genomics', 'genetic-testing-and-ethics'],
      },
      {
        name: 'Populations and complex traits',
        slugs: ['population-genetics', 'complex-traits-and-gwas'],
      },
    ],
  },
  {
    slug: 'ecology-evolution',
    title: 'Ecology and Evolution',
    tier: 'core',
    tagline: 'How populations change over generations, and how organisms, populations and ecosystems work together.',
    searchHint: 'Try “finches”, “phylogeny”, “Paine”…',
    blurb:
      'A core course for biology majors and premedical students. It starts with how evolutionary explanations are tested and how to read a tree, follows selection, drift, speciation and the history of life, then moves up the ecological scales: populations, species interactions, communities, ecosystems, and global change and conservation.',
    /* Sequence set 2026-10-17 from a curriculum benchmark (C-ecoevo-benchmark). */
    units: [
      {
        name: 'Evidence and evolutionary reasoning',
        slugs: ['testing-evolutionary-explanations', 'reading-phylogenetic-trees', 'selection-in-ecological-context', 'drift-gene-flow-explanations'],
      },
      {
        name: 'Genomes, development and diversification',
        slugs: ['molecular-evolution', 'evolution-of-development', 'speciation', 'history-of-life', 'human-evolution', 'life-histories'],
      },
      {
        name: 'Environments and populations',
        slugs: ['climate-and-biomes', 'niches-and-distributions', 'demography', 'population-growth', 'spatial-populations'],
      },
      {
        name: 'Interactions and communities',
        slugs: ['competition', 'predation', 'mutualism-parasitism-coevolution', 'diversity-and-succession', 'island-biogeography'],
      },
      {
        name: 'Ecosystem processes',
        slugs: ['energy-flow', 'nutrient-cycling', 'biodiversity-ecosystem-function'],
      },
      {
        name: 'Global change and decisions',
        slugs: ['global-change', 'conservation', 'ecoevo-evidence-workshop'],
      },
    ],
  },
  {
    slug: 'biochemistry',
    title: 'Biochemistry',
    tier: 'elective',
    mcat: true,
    tagline: 'The one-semester sequence: molecules, enzymes, membranes, metabolism.',
    blurb:
      'Thirty-two lessons that follow a one-semester biochemistry course, from water and weak bonds to the integration of metabolism.',
    /* Course units (approved 2026-08-13). */
    units: [
      { name: 'Foundations', slugs: ['vitalism', 'intro-biochemistry-cell-biology', 'water-weak-bonds'] },
      { name: 'Proteins', slugs: ['amino-acids', 'protein-3d-structure', 'protein-purification-techniques'] },
      { name: 'Enzymes & Binding', slugs: ['protein-binding-allostery', 'enzyme-action-basics', 'enzyme-kinetics'] },
      { name: 'Sugars, Lipids & Membranes', slugs: ['carbohydrates', 'lipids', 'membrane-structure-function'] },
      { name: 'Signaling & Digestion', slugs: ['signal-transduction', 'digestion'] },
      { name: 'Central Metabolism', slugs: ['metabolism-basic-concepts', 'glycolysis', 'gluconeogenesis', 'pentose-phosphate-pathway', 'glycogen-metabolism', 'pyruvate-dehydrogenase', 'citric-acid-cycle', 'oxidative-phosphorylation', 'proton-motive-force'] },
      { name: 'Photosynthesis', slugs: ['light-reactions', 'calvin-cycle'] },
      { name: 'Fuels, Fat & Nitrogen', slugs: ['fatty-acid-degradation', 'fatty-acid-synthesis', 'lipid-synthesis', 'protein-turnover-amino-acid-catabolism', 'amino-acid-biosynthesis'] },
      { name: 'Supplements', slugs: ['nucleotide-metabolism', 'integration-of-metabolism'] },
    ],
  },
  {
    slug: 'neuroscience',
    title: 'Neuroscience',
    tier: 'elective',
    lane: 'neuroscience',
    mcat: true,
    tagline: 'How neurons signal, and how circuits of them sense, move, regulate the body, feel, remember and decide.',
    searchHint: 'Try “action potential”, “retina”, “basal ganglia”…',
    blurb:
      'A core course for biology majors and premedical students. It starts with the map of the nervous system and how neurons signal, then synapses and plasticity, the senses, movement, homeostasis and emotion, memory and cognition, and ends with neurodegeneration and how modern experiments test what a circuit does. How the brain is built is taught in Developmental Neuroscience.',
    /* Sequence approved by Chris 2026-10-18: benchmark C-neuro-benchmark (26) plus transmitter systems and neurodegeneration. */
    units: [
      {
        name: 'Neurons and their signals',
        slugs: ['nervous-system-map', 'neurons-and-glia-at-work', 'ion-channels-and-gradients', 'resting-membrane-passive', 'action-potential'],
      },
      {
        name: 'Synapses and plasticity',
        slugs: ['synaptic-transmission', 'transmitter-systems', 'synaptic-integration', 'synaptic-plasticity'],
      },
      {
        name: 'Sensory systems',
        slugs: ['sensory-coding', 'retina', 'visual-cortex', 'hearing-and-balance', 'touch-and-pain', 'smell-and-taste'],
      },
      {
        name: 'Motor systems',
        slugs: ['motor-units-reflexes', 'basal-ganglia', 'cerebellum'],
      },
      {
        name: 'Homeostasis and affect',
        slugs: ['hypothalamus-autonomic', 'motivation-and-reward', 'emotion-and-stress', 'sleep-and-rhythms'],
      },
      {
        name: 'Cognition and learning',
        slugs: ['memory-systems', 'memory-consolidation', 'language', 'attention-and-decisions'],
      },
      {
        name: 'Evidence and disease',
        slugs: ['neurodegeneration', 'large-scale-neuroscience', 'circuit-experiment-design'],
      },
    ],
  },
  {
    slug: 'physiology',
    title: 'Physiology',
    tier: 'elective',
    mcat: true,
    tagline: 'How the human body’s organ systems work, measured: pressures, flows, volumes and the experiments behind them.',
    searchHint: 'Try “pressure-volume loop”, “dead space”, “anion gap”…',
    blurb:
      'A 3000-level course in human and mammalian physiology for biology majors and premedical students. It takes each organ system the way physiologists study it, with numbers and with the classic and modern experiments that settled how it works: body fluids and control, muscle, the heart and circulation, breathing, the kidney and acid-base balance, the endocrine glands, digestion, lymphoid organs and skin, reproduction, and exercise as the whole body at work. Every lesson has a worked problem, a simulation and original MCAT-style questions. The first look at each system, compared across animals, is in Organismal Biology.',
    /* Sequence set 2026-10-26 from an audit of the organ systems the MCAT outline lists, open university syllabi, and the site's other courses. */
    units: [
      {
        name: 'The internal environment and its control',
        slugs: ['homeostasis-and-feedback', 'body-fluid-compartments', 'endocrine-axes-and-testing'],
      },
      {
        name: 'Muscle',
        slugs: ['skeletal-muscle-mechanics', 'smooth-muscle'],
      },
      {
        name: 'The heart and circulation',
        slugs: ['cardiac-electrophysiology-ecg', 'pressure-volume-loops', 'cardiac-output-venous-return', 'resistance-compliance-local-flow', 'capillary-exchange-and-lymph', 'blood-pressure-regulation', 'blood-cells-and-hemostasis', 'hemoglobin-and-oxygen-delivery'],
      },
      {
        name: 'Breathing',
        slugs: ['lung-mechanics-surfactant', 'ventilation-perfusion', 'control-of-breathing'],
      },
      {
        name: 'Kidney, fluids and acid-base',
        slugs: ['nephron-map', 'glomerular-filtration', 'tubular-transport-diuretics', 'water-sodium-potassium', 'acid-base-balance'],
      },
      {
        name: 'Endocrine systems',
        slugs: ['thyroid-hormone', 'adrenal-glands', 'insulin-glucagon-glucose', 'calcium-phosphate-bone'],
      },
      {
        name: 'Digestion and absorption',
        slugs: ['digestion-in-outline', 'gut-motility-secretion', 'absorption-and-liver'],
      },
      {
        name: 'Defense, skin and temperature',
        slugs: ['immunity-in-outline', 'lymphoid-organs-immune-traffic', 'skin-and-human-heat'],
      },
      {
        name: 'Reproduction',
        slugs: ['sexual-differentiation-testis', 'ovarian-cycle-fertility', 'pregnancy-birth-lactation'],
      },
      {
        name: 'Integration',
        slugs: ['exercise-physiology'],
      },
    ],
  },
  {
    slug: 'signaling',
    title: 'Cell Signaling',
    tier: 'advanced',
    tagline: 'How a cell hears a message and decides what to do next.',
    blurb:
      'An elective that follows the biochemistry course. It starts with the parts every pathway is built from, then takes the pathways one family at a time.',
    units: [
      {
        name: 'How a cell knows anything',
        slugs: ['signals-and-distance', 'finding-a-signal', 'binding-and-dose-response', 'receptor-field-guide', 'signaling-circuits'],
      },
      {
        name: 'The parts: switches and wiring',
        slugs: ['phosphorylation-switch', 'gtpase-switches', 'ubiquitin-and-proteolysis', 'protein-interaction-modules', 'adaptors-and-scaffolds', 'lipid-anchors-and-addresses'],
      },
      {
        name: 'G-protein-coupled receptors and second messengers',
        slugs: ['gpcrs-and-g-proteins', 'camp-and-pka', 'plc-ip3-dag-pkc', 'calcium-signaling', 'turning-signals-off', 'senses-and-cgmp'],
      },
      {
        name: 'Receptors with enzymes attached',
        slugs: ['receptor-tyrosine-kinases', 'ras-to-mapk', 'pi3k-akt-insulin', 'mtor-and-ampk', 'jak-stat', 'tgf-beta-and-smads'],
      },
      {
        name: 'Signals that build and defend an animal',
        slugs: ['wnt-signaling', 'notch-signaling', 'hedgehog-and-cilium', 'integrins-and-rho-gtpases', 'tlr-and-nf-kb', 'antigen-receptors-and-checkpoints'],
      },
      {
        name: 'Channels, the nucleus, and life or death',
        slugs: ['ion-channels-as-receptors', 'nuclear-receptors', 'signaling-to-the-nucleus', 'stress-signals', 'death-receptors-bcl2-caspases'],
      },
      {
        name: 'Space, time and distance',
        slugs: ['shape-of-a-signal', 'endocytosis-and-signaling-endosomes', 'long-distance-signaling-in-neurons', 'exosomes-and-extracellular-vesicles', 'reverse-signaling'],
      },
      {
        name: 'Evolution, disease and tools',
        slugs: ['how-signaling-evolved', 'oncogenes', 'drugs-against-a-part', 'detecting-a-signal', 'hacking-the-cell'],
      },
    ],
  },
  {
    slug: 'developmental-neuroscience',
    title: 'Developmental Neuroscience',
    tier: 'advanced',
    lane: 'neuroscience',
    tagline: 'How a nervous system builds itself, one local decision at a time.',
    searchHint: 'Try “netrin”, “Reelin”, “NGF”…',
    blurb:
      'An elective that follows Cell Signaling. It starts with a sheet of embryonic cells and ends with a working, wired brain: how tissue becomes neural, how neurons are made and move, how axons find their targets, why half the neurons die, and how experience refines what the genes began.',
    /* Course units (proposed 2026-10-16, approved by Chris the same day). */
    units: [
      {
        name: 'The problem and the tools',
        slugs: ['wiring-problem', 'neuron-doctrine', 'tools-for-development'],
      },
      {
        name: 'Becoming neural',
        slugs: ['the-organizer', 'neural-induction', 'neurulation-and-tube-defects'],
      },
      {
        name: 'Coordinates: patterning the tube',
        slugs: ['hox-and-hindbrain', 'local-organizers', 'shh-bmp-neural-tube', 'motor-neuron-code', 'cortical-areas'],
      },
      {
        name: 'Making neurons',
        slugs: ['radial-glia-progenitors', 'proneural-and-lateral-inhibition', 'asymmetric-division', 'birth-order-and-layers'],
      },
      {
        name: 'Cells on the move',
        slugs: ['radial-migration', 'reelin-and-reeler', 'tangential-migration', 'neural-crest'],
      },
      {
        name: 'Axons find their way',
        slugs: ['neuronal-polarity', 'growth-cone', 'guidance-cues-and-pioneers', 'netrin-and-dcc', 'crossing-the-midline', 'semaphorins', 'topographic-maps', 'partners-layers-self-avoidance'],
      },
      {
        name: 'Survival and competition',
        slugs: ['naturally-occurring-death', 'neurotrophic-hypothesis', 'trk-and-p75', 'death-machinery-in-neurons', 'competition-for-targets', 'retrograde-signal', 'axon-pruning'],
      },
      {
        name: 'Building synapses',
        slugs: ['neuromuscular-junction', 'cns-synapses', 'synapse-elimination'],
      },
      {
        name: 'Experience refines the wiring',
        slugs: ['spontaneous-activity', 'ocular-dominance', 'critical-period-control', 'microglia-complement-pruning', 'sensitive-periods-behavior', 'behavioral-development'],
      },
      {
        name: 'Glia',
        slugs: ['origins-of-glia', 'myelination', 'glia-metabolic-partners'],
      },
      {
        name: 'Rebuilding, evolving, and going wrong',
        slugs: ['injury-and-regeneration', 'adult-neurogenesis', 'microcephaly-and-malformations', 'synapse-disorders', 'human-brain-expansion', 'organoids'],
      },
    ],
  },
  {
    slug: 'sensory-systems',
    title: 'Sensory Systems',
    tier: 'advanced',
    lane: 'neuroscience',
    tagline: 'How touch, pain, itch, the body, sight, sound, smell and taste are sensed, read through current research.',
    searchHint: 'Try “Piezo2”, “Merkel cell”, “TMC1”…',
    blurb:
      'An advanced elective that follows the Neuroscience course. It starts where the textbook account of each sense ends: the genetically defined cell types of the skin, retina, ear, nose and gut, the channels that turn force, heat and chemicals into current, and the circuits that first read them. It covers touch and its receptors in depth, temperature, pain and itch, proprioception and sensing the body from inside, vision, hearing and balance, smell and taste, and ends with how the senses are combined, predicted and restored by prostheses.',
    /* Sequence set 2026-10-19 (starting plan approved by Chris; docs/expansion/SENSORY_AUDIT.md). */
    units: [
      {
        name: 'Transduction and sensory cell types',
        slugs: ['transduction-strategies', 'mechanotransduction-channels', 'sensory-neuron-atlas'],
      },
      {
        name: 'Touch',
        slugs: ['ltmr-classes', 'merkel-cells', 'vibration-corpuscles', 'hairy-skin-and-affective-touch', 'dorsal-horn-touch', 'touch-in-autism-models'],
      },
      {
        name: 'Temperature, pain and itch',
        slugs: ['thermosensation', 'nociceptors-and-sodium-channels', 'spinal-pain-circuits', 'itch', 'chronic-pain'],
      },
      {
        name: 'Proprioception and interoception',
        slugs: ['proprioception', 'vagal-sensory-neurons', 'gut-brain-sensing'],
      },
      {
        name: 'Vision',
        slugs: ['photoreceptor-adaptation-and-degeneration', 'retinal-cell-types', 'direction-selectivity', 'iprgcs', 'central-visual-pathways'],
      },
      {
        name: 'Hearing and balance',
        slugs: ['hair-cell-transduction-channel', 'cochlear-amplifier', 'central-auditory-pathways', 'hearing-loss-and-repair', 'vestibular-system'],
      },
      {
        name: 'Smell and taste',
        slugs: ['olfactory-receptor-choice', 'olfactory-bulb-and-cortex', 'taste-coding'],
      },
      {
        name: 'Integration and repair',
        slugs: ['multisensory-and-prediction', 'sensory-prostheses'],
      },
    ],
  },
];

/** Central course gate, also used by the lesson collection reader. Unknown courses
 * retain their existing fallback behavior. Safe to import from Node check scripts. */
export function courseVisible(slug: string): boolean {
  return !!import.meta.env?.DEV || !COURSE_DEFINITIONS.find((c) => c.slug === slug)?.hidden;
}

/** The subject a course belongs to. Older course records are biology by default. */
export function subjectOf(course: Pick<Course, 'subject'>): CourseSubject {
  return course.subject ?? 'biology';
}

/** The subject lane a course sits in for links across subjects: its own `lane`, else its subject. */
export function laneOf(course: Pick<Course, 'subject' | 'lane'>): CourseLane {
  return course.lane ?? subjectOf(course);
}

/** True until a course's production gate is deliberately flipped. */
export function courseHidden(slug: string): boolean {
  return !!COURSE_DEFINITIONS.find((c) => c.slug === slug)?.hidden;
}

/** Every course list imports this already-filtered view, including browser data. */
export const COURSES: Course[] = COURSE_DEFINITIONS.filter((c) => courseVisible(c.slug));

/** One subject's available steps, independent of the AP-specific high-school depth ladder. */
export function subjectLadder(course: Pick<Course, 'subject' | 'subjectStep'>): Course[] {
  if (!course.subjectStep) return [];
  const subject = subjectOf(course);
  return COURSES
    .filter((c) => c.subjectStep && subjectOf(c) === subject)
    .sort((a, b) => a.subjectStep! - b.subjectStep!);
}

/** The course a lesson belongs to. An unknown slug falls back to a bare course
 *  with no units, so its lessons still render and still show up under "New". */
export function courseOf(slug: string): Course {
  return COURSE_DEFINITIONS.find((c) => c.slug === slug) ?? { slug, title: slug, tier: 'elective', tagline: '', blurb: '', units: [] };
}

/** Shared ordering for cards, map, skim and previous/next navigation. */
export function orderLessons<T extends { data: { slug: string; order?: number } }>(course: Course, lessons: T[]) {
  const ranks = new Map(course.units.flatMap((u) => u.slugs).map((slug, i) => [slug, i]));
  return [...lessons].sort((a, b) => course.orderByUnits
    ? (ranks.get(a.data.slug) ?? Infinity) - (ranks.get(b.data.slug) ?? Infinity)
      || (a.data.order ?? 999) - (b.data.order ?? 999)
    : (a.data.order ?? 999) - (b.data.order ?? 999));
}

/** Group a course's lessons into its units, in unit order, keeping each lesson's
 *  running number. Lessons the units do not name are collected under "New". */
export function unitsFor<T extends { data: { slug: string; order?: number } }>(course: Course, lessons: T[]) {
  const sorted = orderLessons(course, lessons);
  const numbered = sorted.map((l, i) => ({ l, n: i + 1 }));
  const mapped = new Set(course.units.flatMap((u) => u.slugs));
  const units = course.units
    .map((u) => ({ name: u.name, reuseSlugs: u.reuseSlugs ?? [], entries: numbered.filter(({ l }) => u.slugs.includes(l.data.slug)) }))
    .filter((u) => course.keepEmptyUnits || u.entries.length > 0);
  const unmapped = numbered.filter(({ l }) => !mapped.has(l.data.slug));
  if (unmapped.length > 0) units.push({ name: 'New', reuseSlugs: [], entries: unmapped });
  return units;
}

/** Where a course lives. */
export const courseHref = (slug: string) => `/courses/${slug}/`;

/** The course's one-page Skim version: each lesson's guiding idea and film take-homes, in order. */
export const courseSkimHref = (slug: string) => `/courses/${slug}/skim/`;
