/* Card icons for the psychology courses (Minds Together, Brain and Behavior, Psychology, Introductory
   Psychology), lessons and course cards. Drawn with psy-kit.ts: biology's engraving hand, terracotta
   accent, set on a faint thought disc by LessonIcon. Kept apart from LESSON_ICONS so LessonIcon can tell
   a psychology icon from a biology one. */
import type { IconArt } from '../signaling-icons';
import { ICONS as MT, COURSE as MT_COURSE } from './psy-minds';
import { ICONS as BB, COURSE as BB_COURSE } from './psy-bnb';
import { ICONS as HS, COURSE as HS_COURSE } from './psy-hs';
import { ICONS as IP, COURSE as IP_COURSE } from './psy-intro';

export const PSYCH_ICONS: Record<string, IconArt> = { ...MT, ...BB, ...HS, ...IP, ...MT_COURSE, ...BB_COURSE, ...HS_COURSE, ...IP_COURSE };
