"""Chapter 2: Holding Boundaries and Measuring Personal Space.

Finished editorial illustrations (img/p1.png .. img/p7.png) plus calibrated vector overlays.
Colour map:
- BLUE: spoken words and two-way talk arcs.
- GOLD: nonverbal cues (voice tone, posture) and the two measured survey averages.
- TEAL: checking, calm refusal, check loops, and the measured gap.
- GREEN: personal boundary rings and alternatives.
- RED: pressure and vague delays.
- WHITE (TEXT) / TRACK: titles, ruler, dividers, timers, neutral UI, and scope tags.
"""

import json
import sys
from pathlib import Path
from PIL import Image, ImageDraw
from bp_parts import *
from bp_style import EndCard, SpokenScene, TitleCard

# head_overlays lives in explainers/_pipeline (render.py runs with PYTHONPATH=_pipeline)
from head_overlays import brain_shape, body_brain_path

BASE_DIR = Path(__file__).resolve().parent
IMG_DIR = BASE_DIR / "img"
L = json.load(open(BASE_DIR / "redo/landmarks.json"))
L["p2_refuse"] = {
    **{k: v for k, v in L["p3"].items() if k.startswith("student_")},
    **{k: v for k, v in L["p2"].items() if not k.startswith("student_")},
}
L["p3_push"] = {
    **{k: v for k, v in L["p3"].items() if k.startswith("student_")},
    **{k: v for k, v in L["p2"].items() if k.startswith("friend_")},
}

# Boundary ring proportions and hallway ground styling.
RING_H = 0.50
RING_W = 3.36
RING_W_WIDE = 4.45
RING_H_WIDE = 0.68
RING_W_NARROW = 2.10
RING_H_NARROW = 0.36
RING_P2_H = 0.44
RING_W_P2 = 2.48
FLOOR_Y = -2.96
PRESSURE_Y = -0.45

# p5 is pad-shifted upward by 8.5% of frame height (using its uniform dark-slate bottom margin)
# so the student's feet sit directly on the 0 to 220 cm ruler while tick labels clear the scope tag.
P5_SHIFT_V = 0.085
RULER_Y = -2.16
SCALE_LEFT, SCALE_RIGHT = -5.16, 5.40

ARGENTINA_CM, SAUDI_ARABIA_CM = 76.5, 126.9
GAP_CM = round(SAUDI_ARABIA_CM - ARGENTINA_CM, 1)

TRACK = "#BBBFC9"
PAPER = "#343F50"
PAPER_TEAL = "#137E86"
QUESTION = "Can the survey prove cause?"

# Calibrated head anchor for the taller, upright rebuilt trusted adult in p4.
P4_ADULT_HEAD_RIGHT = (984, 162)

_BG_HEX_CACHE = None
_BG_RGB_CACHE = None
_P2_CLEAN_CACHE = None
_P3_CLEAN_CACHE = None
_P2_REFUSE_CACHE = None
_P3_PUSH_CACHE = None
_P4_ADULT_CACHE = None
_P5_ARRAY_CACHE = None
_P6_ARRAY_CACHE = None
_P7_ARRAY_CACHE = None


def picture(path):
    im = ImageMobject(path)
    im.scale_to_fit_width(config.frame_width)
    if im.height < config.frame_height:
        im.scale_to_fit_height(config.frame_height)
    return im


def px(im, x, y):  # pixel (x, y) on the picture -> point in the scene
    H, W = im.pixel_array.shape[0], im.pixel_array.shape[1]
    return im.get_corner(UL) + RIGHT * (x / W) * im.width + DOWN * (y / H) * im.height


def _target_bg_rgb():
    """Exact uint8 RGB triple of the uniform dark-slate background sampled from p1.png."""
    global _BG_RGB_CACHE
    if _BG_RGB_CACHE is None:
        arr = np.array(ImageMobject(str(IMG_DIR / "p1.png")).pixel_array, dtype=np.uint8)
        _BG_RGB_CACHE = np.median(arr[:24, :24, :3].reshape(-1, 3), axis=0).astype(np.uint8)
    return _BG_RGB_CACHE


def base_bg():
    """Exact dark-slate background hex sampled from p1.png so fades never show seams."""
    global _BG_HEX_CACHE
    if _BG_HEX_CACHE is None:
        rgb = _target_bg_rgb().astype(int)
        _BG_HEX_CACHE = f"#{rgb[0]:02x}{rgb[1]:02x}{rgb[2]:02x}"
    return _BG_HEX_CACHE


def _clean_slate_bg(arr):
    """Normalize dark-slate background pixels to exact base_bg() RGB so composites never show rectangular seams."""
    target = _target_bg_rgb().astype(np.float32)
    out = arr.copy()
    rgb = out[:, :, :3].astype(np.float32)
    r, g, b = rgb[:, :, 0], rgb[:, :, 1], rgb[:, :, 2]
    diff = rgb - target
    d_max = np.max(np.abs(diff), axis=2)
    d_l2 = np.linalg.norm(diff, axis=2)
    bg_like = (d_max <= 22.0) & (d_l2 <= 30.0) & ((b - r) >= 5.0) & ((b - g) >= 2.0)
    core_fg = ~bg_like
    near_fg = core_fg.copy()
    for _ in range(2):
        p = np.pad(near_fg, 1, mode="constant", constant_values=False)
        near_fg = (
            p[:-2, :-2] | p[:-2, 1:-1] | p[:-2, 2:]
            | p[1:-1, :-2] | p[1:-1, 1:-1] | p[1:-1, 2:]
            | p[2:, :-2] | p[2:, 1:-1] | p[2:, 2:]
        )
    target_u8 = _target_bg_rgb()
    out[~near_fg, :3] = target_u8
    rim = near_fg & (~core_fg)
    if np.any(rim):
        target_br = float(target[2] - target[0])
        hue_shift = np.abs((b[rim] - r[rim]) - target_br)
        w = np.clip((hue_shift - 4.5) / 8.0, 0.0, 1.0)[:, None]
        blended = target * (1.0 - w) + rgb[rim] * w
        out[rim, :3] = np.clip(np.round(blended), 0, 255).astype(np.uint8)
    return out


def _p2_clean_array():
    """Load p2.png with a completely uniform base_bg() dark-slate background."""
    global _P2_CLEAN_CACHE
    if _P2_CLEAN_CACHE is None:
        a2 = np.array(ImageMobject(str(IMG_DIR / "p2.png")).pixel_array, dtype=np.uint8)
        _P2_CLEAN_CACHE = _clean_slate_bg(a2)
    return _P2_CLEAN_CACHE


def _p3_clean_array():
    """Load p3.png with a completely uniform base_bg() dark-slate background."""
    global _P3_CLEAN_CACHE
    if _P3_CLEAN_CACHE is None:
        a3 = np.array(ImageMobject(str(IMG_DIR / "p3.png")).pixel_array, dtype=np.uint8)
        _P3_CLEAN_CACHE = _clean_slate_bg(a3)
    return _P3_CLEAN_CACHE


def _paste_rgba(dst_rgb, src_rgba, dx0, dy0):
    """Alpha-composite an RGBA sprite onto an RGB array with safe bounds clipping."""
    H, W = dst_rgb.shape[:2]
    sh, sw = src_rgba.shape[:2]
    x0, y0 = max(0, int(dx0)), max(0, int(dy0))
    x1, y1 = min(W, int(dx0) + sw), min(H, int(dy0) + sh)
    if x1 <= x0 or y1 <= y0:
        return
    sx0, sy0 = x0 - int(dx0), y0 - int(dy0)
    sx1, sy1 = sx0 + (x1 - x0), sy0 + (y1 - y0)
    sub = src_rgba[sy0:sy1, sx0:sx1]
    a = sub[:, :, 3:4].astype(np.float32) / 255.0
    roi = dst_rgb[y0:y1, x0:x1].astype(np.float32)
    blended = sub[:, :, :3].astype(np.float32) * a + roi * (1.0 - a)
    dst_rgb[y0:y1, x0:x1] = np.clip(np.round(blended), 0, 255).astype(np.uint8)


def _p2_refuse_array():
    """Composite p3's calm-refusal Person A (left) with p2's pressuring Person B + peer (right)."""
    global _P2_REFUSE_CACHE
    if _P2_REFUSE_CACHE is None:
        a3 = _p3_clean_array()
        a2 = _p2_clean_array()
        H, W = a3.shape[:2]
        C = min(a3.shape[2], a2.shape[2])
        out = a3[:, :, :C].copy()
        mid = W // 2
        half = 12
        out[:, mid + half :, :] = a2[:, mid + half :, :C]
        ramp = np.linspace(0.0, 1.0, 2 * half, dtype=np.float32)[None, :, None]
        seam = (
            a3[:, mid - half : mid + half, :C].astype(np.float32) * (1.0 - ramp)
            + a2[:, mid - half : mid + half, :C].astype(np.float32) * ramp
        )
        out[:, mid - half : mid + half, :] = np.clip(np.round(seam), 0, 255).astype(np.uint8)
        _P2_REFUSE_CACHE = out
    return _P2_REFUSE_CACHE


def _p3_push_array():
    """Composite p3's calm-refusal Person A (left) with p2's leaning-forward pushing Person B alone (peer erased)."""
    global _P3_PUSH_CACHE
    if _P3_PUSH_CACHE is None:
        a3 = _p3_clean_array()
        a2 = _p2_clean_array()
        H, W = a3.shape[:2]
        C = min(a3.shape[2], a2.shape[2])
        bg2 = np.median(a2[:24, :24, :C].reshape(-1, C), axis=0).astype(np.uint8)
        right = a2[:, :, :C].copy()

        p2l = L["p2"]
        y_mid = min(H, max(0, p2l["peer_ankle_right"][1] - 11))
        y_bot = min(H, max(y_mid, p2l["peer_feet_center"][1] + 1))
        cut_upper = min(W, max(0, min(p2l["peer_elbow_right"][0] - 6, p2l["peer_hip_right"][0] - 16)))
        cut_mid = min(W, max(cut_upper, max(p2l["friend_shoes_right"][0] + 6, p2l["peer_foot_right"][0] - 16)))
        cut_bot = min(W, max(cut_mid, p2l["friend_shoes_right"][0] + 10))
        right[:y_mid, cut_upper:, :] = bg2
        right[y_mid:y_bot, cut_mid:, :] = bg2
        right[y_bot:, cut_bot:, :] = bg2

        out = a3[:, :, :C].copy()
        mid = W // 2
        half = 12
        out[:, mid + half :, :] = right[:, mid + half :, :]
        ramp = np.linspace(0.0, 1.0, 2 * half, dtype=np.float32)[None, :, None]
        seam = (
            a3[:, mid - half : mid + half, :C].astype(np.float32) * (1.0 - ramp)
            + right[:, mid - half : mid + half, :].astype(np.float32) * ramp
        )
        out[:, mid - half : mid + half, :] = np.clip(np.round(seam), 0, 255).astype(np.uint8)
        _P3_PUSH_CACHE = out
    return _P3_PUSH_CACHE


def _p4_tall_adult_array():
    """Rebuild p4's right figure as a clearly taller, visibly older adult in a calm, open, attentive posture."""
    global _P4_ADULT_CACHE
    if _P4_ADULT_CACHE is None:
        arr4 = np.array(ImageMobject(str(IMG_DIR / "p4.png")).pixel_array, dtype=np.uint8)
        arr1 = np.array(ImageMobject(str(IMG_DIR / "p1.png")).pixel_array, dtype=np.uint8)
        H, W, C = arr4.shape
        bg4 = np.median(arr4[:24, :24, :3].reshape(-1, 3), axis=0).astype(np.uint8)
        bg1 = np.median(arr1[:24, :24, :3].reshape(-1, 3), axis=0).astype(np.uint8)
        resample = getattr(Image, "Resampling", Image).LANCZOS
        bicubic = getattr(Image, "Resampling", Image).BICUBIC

        out = arr4[:, :, :3].copy()
        # Keep the teen Person A on the left untouched; clear the original hunched right figure.
        out[:, 715:, :] = bg4

        ax = 935
        y_foot = L["p4"]["adult_feet_center"][1]  # 806

        # Sample the adult's exact cheek/jaw skin tone from p4.png so hands and neck match seamlessly.
        adult_skin = np.median(arr4[248:284, 848:876, :3].reshape(-1, 3), axis=0).astype(np.float32)
        skin_rgb = tuple(int(round(v)) for v in adult_skin)

        # 1. Scale the clean lower trousers and shoes from p4.png (below clasped hands y=544..822) by 1.18x.
        leg_y0, leg_y1 = 544, min(H, 822)
        leg_x0, leg_x1 = 748, min(W, 996)
        leg_crop = arr4[leg_y0:leg_y1, leg_x0:leg_x1, :3].copy()
        leg_dist = np.max(np.abs(leg_crop.astype(int) - bg4.astype(int)), axis=2)
        leg_a = np.where(leg_dist > 10, 255, 0).astype(np.uint8)
        # Preserve soft contact shadow under the shoes.
        shadow_row = max(0, 785 - leg_y0)
        leg_a[shadow_row:, :] = np.where(leg_dist[shadow_row:, :] > 4, 255, 0).astype(np.uint8)
        leg_rgba = np.dstack([leg_crop, leg_a])
        leg_scale = 1.18
        leg_nw = int(round(leg_rgba.shape[1] * leg_scale))
        leg_nh = int(round(leg_rgba.shape[0] * leg_scale))
        leg_scaled = np.array(Image.fromarray(leg_rgba, mode="RGBA").resize((leg_nw, leg_nh), resample), dtype=np.uint8)
        hip_cx_in_crop = (L["p4"]["adult_hip_right"][0] + L["p4"]["adult_hip_left"][0]) / 2.0 - leg_x0
        leg_dx0 = int(round(ax - hip_cx_in_crop * leg_scale))
        leg_dy0 = int(round(y_foot - (y_foot - leg_y0) * leg_scale))

        # 2. Extract the open welcoming listening hand from p1.png (isolated on dark slate) and match skin tone.
        h_x0, h_x1, h_y0, h_y1 = 1086, 1152, 408, 452
        hand_crop = arr1[h_y0:h_y1, h_x0:h_x1, :3].copy()
        hand_dist = np.max(np.abs(hand_crop.astype(int) - bg1.astype(int)), axis=2)
        hand_fg = hand_dist > 14
        hand_luma = 0.299 * hand_crop[:, :, 0] + 0.587 * hand_crop[:, :, 1] + 0.114 * hand_crop[:, :, 2]
        hand_skin = hand_fg & (hand_luma > 105.0)
        if np.any(hand_skin):
            delta_rgb = adult_skin - np.median(hand_crop[hand_skin].astype(np.float32), axis=0)
            shifted_hand = hand_crop.astype(np.float32)
            shifted_hand[hand_skin] = np.clip(shifted_hand[hand_skin] + delta_rgb, 0.0, 255.0)
            hand_crop = np.round(shifted_hand).astype(np.uint8)
        hand_a = np.where(hand_fg, 255, 0).astype(np.uint8)
        hand_rgba = np.dstack([hand_crop, hand_a])
        hand_scale = 1.08
        hand_scaled = np.array(
            Image.fromarray(hand_rgba, mode="RGBA").resize(
                (int(round(hand_rgba.shape[1] * hand_scale)), int(round(hand_rgba.shape[0] * hand_scale))),
                resample,
            ),
            dtype=np.uint8,
        )

        # 3. Draw upright tailored counselor blazer/cardigan over ivory blouse + open arms at 4x supersampling.
        bx0, by0, bx1, by1 = 740, 210, 1070, 580
        bw, bh = bx1 - bx0, by1 - by0
        S = 4

        def pt4(x, y):
            return ((x - bx0) * S, (y - by0) * S)

        ink = (37, 32, 36, 255)
        blazer = (59, 92, 110, 255)
        blazer_dark = (45, 72, 87, 255)
        blazer_lapel = (73, 108, 128, 255)
        blouse = (235, 227, 215, 255)
        blouse_shade = (218, 208, 194, 255)
        belt = (77, 66, 60, 255)
        skin_rgba = (*skin_rgb, 255)
        skin_shade = (max(0, skin_rgb[0] - 20), max(0, skin_rgb[1] - 18), max(0, skin_rgb[2] - 16), 255)
        ow = 11  # 2.75 px at 1x

        # Far sleeve layer (behind torso).
        far_img = Image.new("RGBA", (bw * S, bh * S), (0, 0, 0, 0))
        fd = ImageDraw.Draw(far_img)
        far_arm_poly = [
            pt4(860, 250), pt4(828, 372), pt4(774, 412), pt4(786, 444),
            pt4(862, 404), pt4(892, 274),
        ]
        fd.polygon(far_arm_poly, fill=blazer, outline=ink)
        far_shade_poly = [pt4(834, 378), pt4(780, 428), pt4(786, 444), pt4(862, 404), pt4(872, 344)]
        fd.polygon(far_shade_poly, fill=blazer_dark)
        fd.line(far_arm_poly + [far_arm_poly[0]], fill=ink, width=ow, joint="curve")
        far_layer = np.array(far_img.resize((bw, bh), resample), dtype=np.uint8)

        # Torso + near arm layer (in front of trousers).
        body_img = Image.new("RGBA", (bw * S, bh * S), (0, 0, 0, 0))
        bd = ImageDraw.Draw(body_img)

        # Neck column bridging head cleanly into blouse collar.
        neck_poly = [pt4(908, 214), pt4(948, 214), pt4(952, 252), pt4(904, 252)]
        bd.polygon(neck_poly, fill=skin_rgba)
        bd.polygon([pt4(928, 214), pt4(948, 214), pt4(952, 252), pt4(934, 252)], fill=skin_shade)
        bd.line([pt4(908, 216), pt4(905, 246)], fill=ink, width=ow)
        bd.line([pt4(948, 216), pt4(951, 246)], fill=ink, width=ow)

        # Inner ivory blouse.
        blouse_poly = [pt4(892, 236), pt4(962, 236), pt4(974, 504), pt4(880, 504)]
        bd.polygon(blouse_poly, fill=blouse)
        bd.polygon([pt4(938, 240), pt4(962, 236), pt4(974, 504), pt4(944, 504)], fill=blouse_shade)
        bd.line([pt4(896, 240), pt4(926, 258), pt4(958, 240)], fill=ink, width=ow, joint="curve")

        # Subtle waist belt across the blouse opening.
        bd.rectangle([pt4(888, 494), pt4(968, 508)], fill=belt, outline=ink, width=8)

        # Tailored blazer left & right panels.
        left_panel = [
            pt4(854, 248), pt4(898, 236), pt4(912, 376), pt4(910, 526),
            pt4(848, 524), pt4(854, 424), pt4(846, 318),
        ]
        bd.polygon(left_panel, fill=blazer)
        bd.polygon([pt4(854, 248), pt4(872, 244), pt4(874, 524), pt4(848, 524), pt4(854, 424)], fill=blazer_dark)
        bd.line(left_panel + [left_panel[0]], fill=ink, width=ow, joint="curve")

        right_panel = [
            pt4(956, 236), pt4(1014, 248), pt4(1022, 326), pt4(1014, 424),
            pt4(1020, 524), pt4(950, 526), pt4(944, 376),
        ]
        bd.polygon(right_panel, fill=blazer)
        bd.polygon([pt4(994, 244), pt4(1014, 248), pt4(1022, 326), pt4(1014, 424), pt4(1020, 524), pt4(994, 524)], fill=blazer_dark)
        bd.line(right_panel + [right_panel[0]], fill=ink, width=ow, joint="curve")

        # Crisp tailored lapels.
        lapel_l = [pt4(898, 236), pt4(878, 314), pt4(912, 376)]
        bd.polygon(lapel_l, fill=blazer_lapel)
        bd.line(lapel_l + [lapel_l[0]], fill=ink, width=9, joint="curve")
        lapel_r = [pt4(956, 236), pt4(978, 314), pt4(944, 376)]
        bd.polygon(lapel_r, fill=blazer_lapel)
        bd.line(lapel_r + [lapel_r[0]], fill=ink, width=9, joint="curve")

        # Relaxed near hand resting naturally at hip/thigh.
        hand_r_poly = [
            pt4(1004, 492), pt4(1032, 494), pt4(1036, 532), pt4(1026, 554),
            pt4(1010, 552), pt4(1002, 524), pt4(998, 506),
        ]
        bd.polygon(hand_r_poly, fill=skin_rgba)
        bd.polygon([pt4(1022, 494), pt4(1032, 494), pt4(1036, 532), pt4(1026, 554), pt4(1020, 550)], fill=skin_shade)
        bd.line(hand_r_poly + [hand_r_poly[0]], fill=ink, width=ow, joint="curve")

        # Near arm sleeve hanging calmly and openly at side.
        near_arm_poly = [
            pt4(1006, 250), pt4(1024, 260), pt4(1044, 384), pt4(1034, 496),
            pt4(1002, 494), pt4(1006, 386), pt4(990, 272),
        ]
        bd.polygon(near_arm_poly, fill=blazer)
        bd.polygon([pt4(1022, 262), pt4(1044, 384), pt4(1034, 496), pt4(1020, 495), pt4(1026, 384), pt4(1010, 274)], fill=blazer_dark)
        bd.line(near_arm_poly + [near_arm_poly[0]], fill=ink, width=ow, joint="curve")
        bd.line([pt4(1002, 494), pt4(1034, 496)], fill=ink, width=ow)

        body_layer = np.array(body_img.resize((bw, bh), resample), dtype=np.uint8)

        # 4. Extract adult head from p4.png, add distinguished silver hair highlights (hair-only mask),
        #    tilt warmly downward toward the shorter teen, and scale for true adult head-to-body ratio.
        hy0, hy1, hx0, hx1 = 168, 300, 804, 930
        head_crop = arr4[hy0:hy1, hx0:hx1, :3].copy()
        head_dist = np.max(np.abs(head_crop.astype(int) - bg4.astype(int)), axis=2)
        head_fg = head_dist > 14
        hluma = 0.299 * head_crop[:, :, 0] + 0.587 * head_crop[:, :, 1] + 0.114 * head_crop[:, :, 2]
        yy_h, xx_h = np.mgrid[0 : head_crop.shape[0], 0 : head_crop.shape[1]]

        # Strip any coral-red sweater collar/shoulder pixels (and their dark outline) from the lower head crop
        # so no stray coral-red spike protrudes behind the adult's neck above the blazer collar.
        sweater_rgb = np.median(arr4[360:440, 845:915, :3].reshape(-1, 3), axis=0).astype(np.float32)
        hc_raw = head_crop.astype(np.float32)
        dist_sw = np.linalg.norm(hc_raw - sweater_rgb, axis=2)
        dist_sk = np.linalg.norm(hc_raw - adult_skin, axis=2)
        skin_rg = float(adult_skin[0] - adult_skin[1])
        skin_gb = float(adult_skin[1] - adult_skin[2])
        lower_collar_zone = ((yy_h >= 100) & (xx_h >= 60)) | (yy_h >= 112)
        sw_hue = (
            (hc_raw[:, :, 0] > 105.0)
            & ((hc_raw[:, :, 0] - hc_raw[:, :, 1]) > skin_rg + 18.0)
            & ((hc_raw[:, :, 1] - hc_raw[:, :, 2]) < max(24.0, skin_gb - 12.0))
        )
        sweater_core = head_fg & lower_collar_zone & (((dist_sw < 95.0) & (dist_sw < dist_sk)) | sw_hue)
        is_skin = (dist_sk < 52.0) & (dist_sk < dist_sw)
        near_sweater = sweater_core.copy()
        for _ in range(5):
            p = np.pad(near_sweater, 1, mode="constant", constant_values=False)
            near_sweater = (
                p[:-2, :-2] | p[:-2, 1:-1] | p[:-2, 2:]
                | p[1:-1, :-2] | p[1:-1, 1:-1] | p[1:-1, 2:]
                | p[2:, :-2] | p[2:, 1:-1] | p[2:, 2:]
            )
        behind_neck_trim = (yy_h >= 110) & (xx_h >= 90)
        head_fg = head_fg & (~sweater_core) & (~(near_sweater & (~is_skin) & (yy_h >= 100))) & (~behind_neck_trim)

        # Strictly crown & temple/back hair (never eyes, brows, nose, mouth, cheeks, or forehead).
        hair_zone = head_fg & (hluma < 68.0) & ((yy_h < 48) | (xx_h > 62)) & (yy_h < 96)
        if np.any(hair_zone):
            streak = (0.5 + 0.5 * np.sin(xx_h * 0.22 + yy_h * 0.15)) ** 2
            temple_boost = np.exp(-(((xx_h - 74.0) / 16.0) ** 2 + ((yy_h - 66.0) / 18.0) ** 2))
            silver_a = np.clip(0.32 * streak + 0.42 * temple_boost, 0.0, 0.62) * hair_zone
            silver_rgb = np.array([196.0, 200.0, 208.0], dtype=np.float32)
            hc_f = head_crop.astype(np.float32)
            hc_f = hc_f * (1.0 - silver_a[:, :, None]) + silver_rgb * silver_a[:, :, None]
            head_crop = np.clip(np.round(hc_f), 0, 255).astype(np.uint8)

        head_crop[~head_fg] = bg4
        head_a = np.where(head_fg, 255, 0).astype(np.uint8)
        # Soft feather along the very bottom of the neck crop so it blends invisibly into the neck column.
        neck_fade = np.linspace(1.0, 0.0, 12, dtype=np.float32)[:, None]
        head_a[-12:, :] = np.round(head_a[-12:, :].astype(np.float32) * neck_fade).astype(np.uint8)
        head_rgba = np.dstack([head_crop, head_a])
        head_pil = Image.fromarray(head_rgba, mode="RGBA").rotate(5.5, resample=bicubic, expand=True)
        head_scale = 1.05
        head_scaled = np.array(
            head_pil.resize(
                (int(round(head_pil.width * head_scale)), int(round(head_pil.height * head_scale))),
                resample,
            ),
            dtype=np.uint8,
        )
        # Place head so crown sits near y=96 (a full ~100 px taller than teen's y=198) centered over spine.
        ys_hs, xs_hs = np.where(head_scaled[:, :, 3] > 60)
        head_top_in = int(ys_hs.min()) if ys_hs.size > 0 else 0
        head_cx_in = int(round((xs_hs.min() + xs_hs.max()) / 2.0)) if xs_hs.size > 0 else head_scaled.shape[1] // 2
        head_dx0 = (ax - 12) - head_cx_in
        head_dy0 = 96 - head_top_in

        # Composite layers cleanly back-to-front.
        _paste_rgba(out, far_layer, bx0, by0)
        _paste_rgba(out, hand_scaled, 720, 404)
        _paste_rgba(out, leg_scaled, leg_dx0, leg_dy0)
        _paste_rgba(out, body_layer, bx0, by0)
        _paste_rgba(out, head_scaled, head_dx0, head_dy0)

        if C == 4:
            out = np.dstack([out, np.full((H, W, 1), 255, dtype=np.uint8)])
        _P4_ADULT_CACHE = out
    return _P4_ADULT_CACHE


def _p5_shifted_array():
    global _P5_ARRAY_CACHE
    if _P5_ARRAY_CACHE is None:
        arr = np.array(ImageMobject(str(IMG_DIR / "p5.png")).pixel_array, dtype=np.uint8)
        H = arr.shape[0]
        dy = int(round(P5_SHIFT_V * H))
        shifted = np.empty_like(arr)
        shifted[:H - dy] = arr[dy:]
        shifted[H - dy:] = arr[-1:]
        _P5_ARRAY_CACHE = shifted
    return _P5_ARRAY_CACHE


def _p6_clean_array():
    """Remove the static wooden pencil from the lower-right margin of p6.png using landmarks."""
    global _P6_ARRAY_CACHE
    if _P6_ARRAY_CACHE is None:
        arr = np.array(ImageMobject(str(IMG_DIR / "p6.png")).pixel_array, dtype=np.uint8)
        H, W = arr.shape[:2]
        out = arr.copy()
        tl_x, tl_y = L["p6"]["pencil_bbox_top_left"]
        br_x, br_y = L["p6"]["pencil_bbox_bottom_right"]
        x0, x1 = max(0, tl_x - 14), min(W, br_x + 14)
        y0, y1 = max(0, tl_y - 12), min(H, br_y + 14)
        card_l = L["p6"]["card_top_left"][0]
        rx0, rx1 = card_l + 180, min(x0 - 24, card_l + 680)
        ref_col = np.median(arr[y0:y1, rx0:rx1], axis=1, keepdims=True).astype(np.float32)
        roi = out[y0:y1, x0:x1].astype(np.float32)
        nh, nw = y1 - y0, x1 - x0
        mask = np.ones((nh, nw, 1), dtype=np.float32)
        f = 5
        ramp = np.linspace(0.0, 1.0, f, dtype=np.float32)
        mask[:f, :, 0] *= ramp[:, None]
        mask[-f:, :, 0] *= ramp[::-1, None]
        mask[:, :f, 0] *= ramp[None, :]
        mask[:, -f:, 0] *= ramp[None, ::-1]
        blended = ref_col * mask + roi * (1.0 - mask)
        out[y0:y1, x0:x1] = np.clip(np.round(blended), 0, 255).astype(np.uint8)
        _P6_ARRAY_CACHE = out
    return _P6_ARRAY_CACHE


def _p7_g2_pyramid_bbox():
    """Pixel bounding box ((x0, y0), (x1, y1)) for Group 2 right's matched 6-block (3-2-1) pyramid."""
    p7l = L["p7"]
    p1_tl_x, p1_tl_y = p7l["blocks_g1_right_pyramid_top_left"]
    p1_br_x, p1_br_y = p7l["blocks_g1_right_pyramid_bottom_right"]
    pyr_w = p1_br_x - p1_tl_x  # 102 px, identical to Group 1 right's 3-2-1 pyramid
    pyr_h = p1_br_y - p1_tl_y  # 113 px, identical to Group 1 right's 3-2-1 pyramid
    cw_pyr = max(24, int(round(pyr_w / 3.0)))
    ch_pyr = max(26, int(round(pyr_h / 3.0)))
    step_y = int(round(ch_pyr * 0.96))
    # Centered neatly in the open desktop space between classmate's resting right hand and raised left arm.
    center_x = p7l["blocks_g2_right_center"][0] + 34  # 1468
    base_y = p7l["blocks_g2_right_bottom_right"][1] + 2  # 666
    x0 = center_x - pyr_w // 2
    x1 = x0 + pyr_w
    y0 = base_y - pyr_h
    y1 = base_y
    return (x0, y0), (x1, y1), cw_pyr, ch_pyr, step_y, center_x, base_y


def _p7_six_blocks_array():
    """Ensure all four workspaces in p7.png show matched 6-block kits (two 6-block loose sets, two identical 3-2-1 pyramids)."""
    global _P7_ARRAY_CACHE
    if _P7_ARRAY_CACHE is None:
        arr = np.array(ImageMobject(str(IMG_DIR / "p7.png")).pixel_array, dtype=np.uint8)
        H, W = arr.shape[:2]
        C = arr.shape[2]
        out = arr.copy()
        p7l = L["p7"]

        def _wood_mask(patch_rgb):
            r = patch_rgb[:, :, 0].astype(np.float32)
            g = patch_rgb[:, :, 1].astype(np.float32)
            b = patch_rgb[:, :, 2].astype(np.float32)
            luma = 0.299 * r + 0.587 * g + 0.114 * b
            # Light tan wooden cubes: warm (R > B + 20), high blue (rejecting orange/yellow shirts), low R - G.
            wood = (r > 155.0) & (g > 130.0) & (b > 100.0) & ((r - b) > 20.0) & ((r - g) < 55.0)
            near_wood = wood.copy()
            for _ in range(2):
                p = np.pad(near_wood, 1, mode="constant", constant_values=False)
                near_wood = (
                    p[:-2, :-2] | p[:-2, 1:-1] | p[:-2, 2:]
                    | p[1:-1, :-2] | p[1:-1, 1:-1] | p[1:-1, 2:]
                    | p[2:, :-2] | p[2:, 1:-1] | p[2:, 2:]
                )
            mask = wood | (near_wood & (luma < 140.0))
            for row in range(mask.shape[0]):
                cols = np.where(mask[row])[0]
                if cols.size > 0:
                    mask[row, cols.min() : cols.max() + 1] = True
            return mask

        # 1. Extract a clean single wooden cube sprite from the isolated rightmost loose block of Group 1 right.
        g1r_br_x, g1r_br_y = p7l["blocks_g1_right_bottom_right"]
        desk_y = p7l["desk_left_top_right"][1]
        cx0 = max(0, g1r_br_x - 39)
        cx1 = min(W, g1r_br_x + 4)
        cy0 = max(0, desk_y - 4)
        cy1 = min(H, g1r_br_y + 4)
        cube_raw = arr[cy0:cy1, cx0:cx1].copy()
        is_cube = _wood_mask(cube_raw[:, :, :3])
        ys_c, xs_c = np.where(is_cube)
        if ys_c.size > 0:
            ty0, ty1 = int(ys_c.min()), int(ys_c.max()) + 1
            tx0, tx1 = int(xs_c.min()), int(xs_c.max()) + 1
            cube_rgba = np.zeros((ty1 - ty0, tx1 - tx0, 4), dtype=np.uint8)
            cube_rgba[:, :, :3] = cube_raw[ty0:ty1, tx0:tx1, :3]
            cube_rgba[:, :, 3] = (is_cube[ty0:ty1, tx0:tx1].astype(np.uint8)) * 255
        else:
            cube_rgba = None

        # Extract the unobstructed 5-cube base (bottom 3 + middle 2) of Group 1 right's 3-2-1 pyramid
        # so Group 2 right's 3-2-1 pyramid matches Group 1 right's width, height, and crisp cube edges identically.
        p1_tl_x, p1_tl_y = p7l["blocks_g1_right_pyramid_top_left"]
        p1_br_x, p1_br_y = p7l["blocks_g1_right_pyramid_bottom_right"]
        base_y0 = max(0, p1_tl_y + int(round((p1_br_y - p1_tl_y) * 0.32)))
        base_y1 = min(H, p1_br_y + 4)
        base_x0 = max(0, p1_tl_x - 6)
        base_x1 = min(W, p1_br_x + 6)
        base_raw = arr[base_y0:base_y1, base_x0:base_x1].copy()
        is_base = _wood_mask(base_raw[:, :, :3])
        ys_b, xs_b = np.where(is_base)
        if ys_b.size > 0:
            by0, by1 = int(ys_b.min()), int(ys_b.max()) + 1
            bx0, bx1 = int(xs_b.min()), int(xs_b.max()) + 1
            pyr_base_rgba = np.zeros((by1 - by0, bx1 - bx0, 4), dtype=np.uint8)
            pyr_base_rgba[:, :, :3] = base_raw[by0:by1, bx0:bx1, :3]
            pyr_base_rgba[:, :, 3] = (is_base[by0:by1, bx0:bx1].astype(np.uint8)) * 255
        else:
            pyr_base_rgba = None

        def _stamp_cube(dst_arr, sprite_rgba, dx0, y_bot):
            sh, sw = sprite_rgba.shape[:2]
            dy0 = y_bot - sh
            dy1 = y_bot
            dx1 = dx0 + sw
            if dy0 < 0 or dy1 > H or dx0 < 0 or dx1 > W:
                return
            alpha = sprite_rgba[:, :, 3:4].astype(np.float32) / 255.0
            roi = dst_arr[dy0:dy1, dx0:dx1, :3].astype(np.float32)
            blended = sprite_rgba[:, :, :3].astype(np.float32) * alpha + roi * (1.0 - alpha)
            dst_arr[dy0:dy1, dx0:dx1, :3] = np.clip(np.round(blended), 0, 255).astype(np.uint8)

        # 2. Group 1 right: erase the two extra loose cubes beside the 6-block (3+2+1) pyramid.
        ex0 = p7l["blocks_g1_right_pyramid_bottom_right"][0] + 16
        ex1 = min(p7l["desk_left_top_right"][0] - 8, g1r_br_x + 8)
        ey0 = desk_y + 1
        ey1 = min(H, g1r_br_y + 6)
        rx0 = min(W - 4, ex1 + 2)
        rx1 = min(W, p7l["desk_left_top_right"][0] - 2)
        if rx1 > rx0:
            g1_ref = np.median(arr[ey0:ey1, rx0:rx1, :3], axis=1, keepdims=True).astype(np.uint8)
            out[ey0:ey1, ex0:ex1, :3] = g1_ref
        top_y0 = max(3, desk_y - 8)
        top_patch = out[top_y0 : desk_y + 1, ex0:ex1, :3]
        top_wood = _wood_mask(top_patch)
        if np.any(top_wood):
            above_row = out[top_y0 - 3, ex0:ex1, :3]
            for c_idx in range(top_patch.shape[1]):
                rows_on = np.where(top_wood[:, c_idx])[0]
                if rows_on.size > 0:
                    top_patch[rows_on, c_idx] = above_row[c_idx]
            out[top_y0 : desk_y + 1, ex0:ex1, :3] = top_patch

        if cube_rgba is not None:
            resample = getattr(Image, "Resampling", Image).LANCZOS
            sw_c = cube_rgba.shape[1]
            # 3. Group 1 left & Group 2 left: add a matching 6th wooden cube beside the 5 loose cubes.
            g1l_br_x, g1l_br_y = p7l["blocks_g1_left_bottom_right"]
            g2l_br_x, g2l_br_y = p7l["blocks_g2_left_bottom_right"]
            div_l_x = p7l["divider_left_bbox_top_left"][0]
            div_r_x = p7l["divider_right_bbox_top_left"][0]
            g1l_dx = min(g1l_br_x + 12, div_l_x - sw_c - 8)
            g2l_dx = min(g2l_br_x + 12, div_r_x - sw_c - 8)
            _stamp_cube(out, cube_rgba, g1l_dx, g1l_br_y)
            _stamp_cube(out, cube_rgba, g2l_dx, g2l_br_y)

            # 4. Group 2 right: erase the 5 loose cubes and stamp an identical 6-block (3-2-1) pyramid.
            g2r_tl_x, g2r_tl_y = p7l["blocks_g2_right_top_left"]
            g2r_br_x, g2r_br_y = p7l["blocks_g2_right_bottom_right"]
            g2_desk_y = p7l["desk_right_top_left"][1]
            gx0 = max(p7l["divider_right_bbox_bottom_right"][0] + 10, g2r_tl_x - 8)
            gx1 = min(p7l["desk_right_top_right"][0] - 8, g2r_br_x + 8)
            gy0 = g2_desk_y + 1
            gy1 = min(H, g2r_br_y + 6)
            grx0 = p7l["divider_right_bbox_bottom_right"][0] + 16
            grx1 = max(grx0 + 8, g2r_tl_x - 16)
            g2_ref = np.median(arr[gy0:gy1, grx0:grx1, :3], axis=1, keepdims=True).astype(np.uint8)
            out[gy0:gy1, gx0:gx1, :3] = g2_ref
            g2_top_y0 = max(3, g2r_tl_y - 4)
            g2_top_patch = out[g2_top_y0 : g2_desk_y + 1, gx0:gx1, :3]
            g2_top_wood = _wood_mask(g2_top_patch)
            if np.any(g2_top_wood):
                above_row = out[g2_top_y0 - 3, gx0:gx1, :3]
                for c_idx in range(g2_top_patch.shape[1]):
                    rows_on = np.where(g2_top_wood[:, c_idx])[0]
                    if rows_on.size > 0:
                        g2_top_patch[rows_on, c_idx] = above_row[c_idx]
                out[g2_top_y0 : g2_desk_y + 1, gx0:gx1, :3] = g2_top_patch

            (g2p_x0, g2p_y0), (g2p_x1, g2p_y1), cw_pyr, ch_pyr, step_y, center_x, base_y = _p7_g2_pyramid_bbox()
            if pyr_base_rgba is not None:
                bh_p, bw_p = pyr_base_rgba.shape[:2]
                _stamp_cube(out, pyr_base_rgba, center_x - bw_p // 2, base_y)
                top_w = max(24, int(round(bw_p / 3.0)))
                top_h = max(26, int(round((g2p_y1 - g2p_y0) - bh_p + 3)))
                top_sprite = np.array(
                    Image.fromarray(cube_rgba, mode="RGBA").resize((top_w, top_h), resample),
                    dtype=np.uint8,
                )
                _stamp_cube(out, top_sprite, center_x - top_w // 2, base_y - bh_p + 3)
            else:
                pyr_sprite = np.array(
                    Image.fromarray(cube_rgba, mode="RGBA").resize((cw_pyr, ch_pyr), resample),
                    dtype=np.uint8,
                )
                step_x = cw_pyr
                pyramid_rows = [
                    (base_y, [center_x - (3 * step_x) // 2, center_x - step_x // 2, center_x + step_x // 2]),
                    (base_y - step_y, [center_x - step_x, center_x]),
                    (base_y - 2 * step_y, [center_x - step_x // 2]),
                ]
                for y_bot, xs_row in pyramid_rows:
                    for dx0 in xs_row:
                        _stamp_cube(out, pyr_sprite, dx0, y_bot)

        _P7_ARRAY_CACHE = out[:, :, :C]
    return _P7_ARRAY_CACHE


def split_p3_step_away():
    """Return (right_full, turned_student) with a calm non-smiling mid-stride Person A turned purposefully left."""
    arr_push = _p3_push_array()
    arr3 = _p3_clean_array()
    arr5 = np.array(ImageMobject(str(IMG_DIR / "p5.png")).pixel_array, dtype=np.uint8)
    H, W = arr3.shape[:2]
    C3 = arr_push.shape[2]
    mid = W // 2
    bg3 = np.median(arr3[:24, :24, :3].reshape(-1, 3), axis=0).astype(np.uint8)
    bg5 = np.median(arr5[:24, :24, :3].reshape(-1, 3), axis=0).astype(np.uint8)
    bg_push = np.median(arr_push[:24, :24].reshape(-1, C3), axis=0).astype(np.uint8)

    right_arr = arr_push.copy()
    right_arr[:, :mid] = bg_push
    right_im = ImageMobject(right_arr)
    right_im.scale_to_fit_width(config.frame_width)
    if right_im.height < config.frame_height:
        right_im.scale_to_fit_height(config.frame_height)
    right_im.move_to(ORIGIN).set_z_index(-5)

    # Assemble right-facing Person A in p3 coordinates:
    # - p3's wide mid-stride cargo pants and shoes (natural walking stride, not planted feet),
    # - p5's calm relaxed torso and arms at sides (shifted to align waist/shoulders),
    # - p3's calm, non-smiling closed-mouth head.
    canvas = np.broadcast_to(bg3, (H, W, 3)).copy()
    fg_mask = np.zeros((H, W), dtype=bool)

    # 1. Lower body (wide stride legs & shoes) from p3.
    fg3_all = np.max(np.abs(arr3[:, :mid, :3].astype(int) - bg3.astype(int)), axis=2) > 14
    leg_y = L["p3"]["student_waist_right"][1] - 4  # 512
    leg_mask = np.zeros((H, W), dtype=bool)
    leg_mask[leg_y:, :mid] = fg3_all[leg_y:, :]
    canvas[leg_mask] = arr3[:, :, :3][leg_mask]
    fg_mask |= leg_mask

    # 2. Calm relaxed torso & arms from p5, shifted horizontally to align with p3's waist.
    dx_torso = int(round(
        (L["p3"]["student_waist_right"][0] + L["p3"]["student_waist_left"][0]) / 2.0
        - (L["p5"]["student_waist_right"][0] + L["p5"]["student_waist_left"][0]) / 2.0
    ))  # ~140 px
    p5_w_lim = int(round(0.36 * W))
    fg5_src = np.max(np.abs(arr5[:, :p5_w_lim, :3].astype(int) - bg5.astype(int)), axis=2) > 15
    y_neck = L["p3"]["student_neck_midline_top"][1] + 6  # 306
    y_hem = L["p3"]["student_waist_right"][1] + 4  # 520
    y_hands_bot = min(H, L["p5"]["student_fingertips_right"][1] + 10)  # 588
    for y_start, y_end, hands_only in ((y_neck, y_hem, False), (y_hem, y_hands_bot, True)):
        src_x0 = max(0, -dx_torso)
        src_x1 = min(p5_w_lim, W - dx_torso)
        dst_x0, dst_x1 = src_x0 + dx_torso, src_x1 + dx_torso
        if src_x1 <= src_x0:
            continue
        sub_rgb = arr5[y_start:y_end, src_x0:src_x1, :3]
        sub_fg = fg5_src[y_start:y_end, src_x0:src_x1]
        if hands_only:
            r = sub_rgb[:, :, 0].astype(np.float32)
            g = sub_rgb[:, :, 1].astype(np.float32)
            b = sub_rgb[:, :, 2].astype(np.float32)
            # Warm skin tones of relaxed hands hanging beside the hips (rejecting olive pants).
            skin = sub_fg & (r > 150.0) & (g > 92.0) & ((r - b) > 28.0) & ((r - g) > 15.0)
            near_skin = skin.copy()
            for _ in range(2):
                p = np.pad(near_skin, 1, mode="constant", constant_values=False)
                near_skin = (
                    p[:-2, :-2] | p[:-2, 1:-1] | p[:-2, 2:]
                    | p[1:-1, :-2] | p[1:-1, 1:-1] | p[1:-1, 2:]
                    | p[2:, :-2] | p[2:, 1:-1] | p[2:, 2:]
                )
            luma = 0.299 * r + 0.587 * g + 0.114 * b
            use_m = skin | (near_skin & sub_fg & (luma < 110.0))
        else:
            use_m = sub_fg
        dst_slice = canvas[y_start:y_end, dst_x0:dst_x1]
        dst_slice[use_m] = sub_rgb[use_m]
        canvas[y_start:y_end, dst_x0:dst_x1] = dst_slice
        fg_mask[y_start:y_end, dst_x0:dst_x1] |= use_m

    # 3. Calm, composed, non-smiling head from p3.
    y_head_bot = L["p3"]["student_neck_midline_bottom"][1] - 4  # 318
    head_mask = np.zeros((H, W), dtype=bool)
    head_mask[:y_head_bot, :mid] = fg3_all[:y_head_bot, :]
    canvas[head_mask] = arr3[:, :, :3][head_mask]
    fg_mask |= head_mask

    ys, xs = np.where(fg_mask)
    y_min, y_max = max(0, int(ys.min()) - 6), min(H, int(ys.max()) + 8)
    x_min, x_max = max(0, int(xs.min()) - 8), min(W, int(xs.max()) + 8)
    patch_rgb = canvas[y_min:y_max, x_min:x_max].copy()
    patch_a = np.where(fg_mask[y_min:y_max, x_min:x_max], 255, 0).astype(np.uint8)

    # Mirror horizontally so Person A faces purposefully LEFT, stepping away.
    patch_rgb = patch_rgb[:, ::-1, :]
    patch_a = patch_a[:, ::-1]
    patch_rgba = np.dstack([patch_rgb, patch_a])

    turned_im = ImageMobject(patch_rgba)
    px_to_scene = right_im.height / float(H)
    nh, nw = patch_rgba.shape[:2]
    turned_im.scale_to_fit_height(nh * px_to_scene)

    p3_cx, p3_bot = L["p3"]["student_feet_center"]
    u_orig = p3_cx - x_min
    u_flip = (nw - 1) - u_orig
    dx_px = u_flip - nw / 2.0
    pad_bot_px = y_max - p3_bot
    anchor = px(right_im, p3_cx, p3_bot)
    bot_y = anchor[1] - pad_bot_px * px_to_scene
    turned_im.move_to(point(anchor[0] - dx_px * px_to_scene, bot_y + turned_im.height / 2.0)).set_z_index(-4)
    return right_im, turned_im


def load_pic(pic_id):
    if pic_id == "p2":
        im = ImageMobject(_p2_clean_array())
    elif pic_id == "p3":
        im = ImageMobject(_p3_clean_array())
    elif pic_id == "p2_refuse":
        im = ImageMobject(_p2_refuse_array())
    elif pic_id == "p3_push":
        im = ImageMobject(_p3_push_array())
    elif pic_id == "p4":
        im = ImageMobject(_p4_tall_adult_array())
    elif pic_id == "p5":
        im = ImageMobject(_p5_shifted_array())
    elif pic_id == "p6":
        im = ImageMobject(_p6_clean_array())
    elif pic_id == "p7":
        im = ImageMobject(_p7_six_blocks_array())
    else:
        im = picture(str(IMG_DIR / f"{pic_id}.png"))
        im.move_to(ORIGIN)
        im.set_z_index(-5)
        return im
    im.scale_to_fit_width(config.frame_width)
    if im.height < config.frame_height:
        im.scale_to_fit_height(config.frame_height)
    im.move_to(ORIGIN)
    im.set_z_index(-5)
    return im


def swap_pose(scene, old_pic, new_id, swap_extra=(), extra=(), run_time=0.70, swap_rt=0.14):
    """Clean pose cut with zero overlapping double-exposure ghost frames."""
    new_pic = load_pic(new_id).set_z_index(-5)
    scene.remove(old_pic)
    scene.add(new_pic)
    scene.bring_to_back(new_pic)
    pose_rt = min(float(swap_rt), 0.16, float(run_time))
    if swap_extra:
        scene.play(*swap_extra, run_time=pose_rt)
    rem_rt = max(0.18, float(run_time) - (pose_rt if swap_extra else 0.0))
    if extra:
        scene.play(*extra, run_time=rem_rt)
    return new_pic


def fade_swap_pic(scene, old_pic, new_id, out_anims=(), in_anims=(), out_time=0.30, in_time=0.45):
    """Fade out the old picture and overlays completely before fading in the new picture."""
    scene.play(FadeOut(old_pic), *out_anims, run_time=out_time)
    scene.remove(old_pic)
    new_pic = load_pic(new_id).set_z_index(-5)
    scene.play(FadeIn(new_pic), *in_anims, run_time=in_time)
    scene.bring_to_back(new_pic)
    return new_pic


def point(x, y):
    return np.array([x, y, 0.0])


def feet_pos(im, pic_id, who):
    return px(im, *L[pic_id][f"{who}_feet_center"])


def floor_y_for(im, pic_id="p1"):
    return float(feet_pos(im, pic_id, "student")[1]) - 0.09


def pressure_y(im, pic_id="p3"):
    """Mid-body waist height calibrated from landmarks so pressure arrows hit the shield center."""
    return float(px(im, *L[pic_id]["student_waist_left"])[1]) - 0.04


def title(text, color=TEXT, size=38, y=3.26, x=0.0):
    return fit_text(text, max_w=11.0, size=size, min_size=28, color=color).move_to(point(x, y)).set_z_index(12)


def tag(text="schematic"):
    return scope_tag(text, size=28, color=TEXT).shift(LEFT * 0.18).set_z_index(20)


def floor_track(im=None, pic_id="p1"):
    fy = floor_y_for(im, pic_id) if im is not None else FLOOR_Y
    return Line(
        point(-6.50, fy), point(6.50, fy),
        color=TRACK, stroke_width=2.2, stroke_opacity=0.28,
    ).set_z_index(1)


def boundary(x, width=RING_W, opacity=0.18, y=-2.84, height=RING_H):
    return Ellipse(
        width=width, height=height, color=GREEN, stroke_width=4.8,
        stroke_opacity=0.90, fill_color=GREEN, fill_opacity=opacity,
    ).move_to(point(x, y)).set_z_index(2)


def boundary_for(im, pic_id, who, width=None, height=None, opacity=0.18):
    feet = feet_pos(im, pic_id, who)
    is_p2_friend = who == "friend" and pic_id in ("p2", "p2_refuse", "p3_push")
    w = width if width is not None else (RING_W_P2 if is_p2_friend else RING_W)
    h = height if height is not None else (RING_P2_H if is_p2_friend else RING_H)
    return boundary(feet[0], width=w, opacity=opacity, y=feet[1] + 0.03, height=h)


def word_tile(at=(-0.20, 0.45)):
    box = RoundedRectangle(
        width=2.16, height=1.08, corner_radius=0.18,
        color=BLUE, stroke_width=3.5, fill_color=BLUE, fill_opacity=0.34,
    )
    lines = VGroup(
        Line(point(-0.70, 0.19), point(0.72, 0.19), color=BLUE, stroke_width=6.5).set_cap_style(CapStyleType.ROUND),
        Line(point(-0.70, -0.19), point(0.34, -0.19), color=BLUE, stroke_width=6.5).set_cap_style(CapStyleType.ROUND),
    )
    return VGroup(box, lines).move_to(point(*at)).set_z_index(6)


def pressure(tip_x=-1.86, y=PRESSURE_Y, start_x=1.65):
    return Arrow(
        point(start_x, y), point(tip_x, y), buff=0, color=RED, stroke_width=14,
        tip_length=0.42, max_stroke_width_to_length_ratio=12,
    ).set_z_index(7)


def refusal_arc(im=None, pic_id="p3"):
    """Curved TEAL shield anchored from student landmarks along the student's right edge."""
    if im is not None:
        lm = L[pic_id]
        front_key = "student_chest_front" if "student_chest_front" in lm else "student_fingertips_left"
        front_x = max(
            float(px(im, *lm[front_key])[0]),
            float(px(im, *lm["student_shoes_right"])[0]),
        )
        top_y = float(px(im, *lm["student_shoulder_left"])[1]) + 0.10
        bot_y = float(px(im, *lm["student_feet_center"])[1]) + 0.25
        span_y = top_y - bot_y
        p0 = point(front_x + 0.44, top_y)
        c1 = point(front_x + 1.46, top_y - 0.14 * span_y)
        c2 = point(front_x + 1.46, bot_y + 0.33 * span_y)
        p3 = point(front_x + 0.69, bot_y)
        ic1 = point(front_x + 1.02, bot_y + 0.36 * span_y)
        ic2 = point(front_x + 0.96, top_y - 0.22 * span_y)
    else:
        p0, c1, c2, p3 = point(-2.70, 1.20), point(-1.68, 0.65), point(-1.68, -1.35), point(-2.45, -2.62)
        ic1, ic2 = point(-2.12, -1.25), point(-2.18, 0.35)

    shield = VMobject(fill_color=TEAL, fill_opacity=0.38, stroke_width=0)
    shield.start_new_path(p0)
    shield.add_cubic_bezier_curve_to(c1, c2, p3)
    shield.add_cubic_bezier_curve_to(ic1, ic2, p0)
    rim = CubicBezier(p0, c1, c2, p3, color=TEAL, stroke_width=7.5)
    return VGroup(shield, rim).set_z_index(6)


def check_arc():
    return CurvedArrow(
        point(-2.45, 1.40), point(2.15, 1.40), angle=-0.62,
        color=TEAL, stroke_width=7, tip_length=0.28,
    ).set_z_index(6)


def permission_arc():
    return ArcBetweenPoints(
        point(-2.45, -0.58), point(2.15, -0.58), angle=0.58,
        color=TEAL, stroke_width=6,
    ).set_z_index(6)


def limit_bar():
    return Line(point(-2.10, 0.35), point(1.95, 0.35), color=BLUE, stroke_width=12).set_z_index(6)


def voice_tone_arcs(p3_img):
    """Three smooth GOLD arcs originating cleanly in front of the student's mouth landmark in p3.png."""
    mouth = px(p3_img, *L["p3"]["student_mouth_front"]) + RIGHT * 0.14
    return VGroup(*[
        Arc(
            radius=r, start_angle=-0.56, angle=1.12, arc_center=mouth,
            color=GOLD, stroke_width=4.5,
        )
        for r in (0.28, 0.48, 0.68)
    ]).set_z_index(7)


def posture_arrow(p3_img):
    """Upright GOLD posture arrow along the clear strip directly behind the student's straight spine."""
    back_x = float(px(p3_img, *L["p3"]["student_back_outer"])[0]) - 0.56
    bot_y = float(px(p3_img, *L["p3"]["student_knee_right"])[1])
    top_y = float(px(p3_img, *L["p3"]["student_ear"])[1])
    return Arrow(point(back_x, bot_y), point(back_x, top_y), color=GOLD, buff=0, stroke_width=6.5, tip_length=0.32).set_z_index(7)


def adult_callout(p4_img):
    """Label in the empty right third of p4 tied cleanly by a horizontal leader to the taller adult's head."""
    anchor = px(p4_img, *P4_ADULT_HEAD_RIGHT) + RIGHT * 0.24
    lbl = T("trusted adult", 34, TEXT, weight=SEMIBOLD).move_to(point(4.30, anchor[1]))
    rule = Line(LEFT * 0.72, RIGHT * 0.72, color=TEXT, stroke_width=2.8, stroke_opacity=0.60)
    rule.next_to(lbl, DOWN, buff=0.16)
    leader = Line(anchor, point(lbl.get_left()[0] - 0.24, anchor[1]), color=TEXT, stroke_width=2.4, stroke_opacity=0.65)
    dot = Dot(anchor, radius=0.06, color=TEXT)
    return VGroup(dot, leader, lbl, rule).set_z_index(10)


def survey_ruler(p5_img=None):
    """Computed 0 to 220 cm axis anchored directly under the student's feet on shifted p5."""
    if p5_img is not None:
        feet = px(p5_img, *L["p5"]["student_feet_center"]) + UP * (P5_SHIFT_V * p5_img.height)
        x0 = float(feet[0])
        y0 = float(feet[1]) + 0.03
    else:
        x0, y0 = SCALE_LEFT, RULER_Y
    ticks = [(0, "0 cm"), (50, "50"), (100, "100"), (150, "150"), (200, "200")]
    axis = Plot(
        box=(x0, SCALE_RIGHT, y0, y0 + 1.0),
        xr=(0, 220), yr=(0, 1), xticks=ticks, size=28, color=TRACK, stroke=4,
    )
    axis.remove(axis.axes)
    axis.main = axis.axes[0]
    axis.add_to_back(axis.main)
    axis.tick_labels.shift(DOWN * 0.08)
    endpoint = axis.pt(220, 0)
    axis.ticks.add(Line(endpoint, endpoint + DOWN * 0.10, color=TRACK, stroke_width=4))
    axis.tick_labels.add(
        T("220 cm", 28, TRACK).next_to(endpoint, DOWN, buff=0.22).shift(RIGHT * 0.34)
    )
    axis.set_z_index(5)
    return axis


def ruler_x(axis, distance):
    return axis.pt(distance, 0)[0]


def average_marker(axis, distance):
    x = ruler_x(axis, distance)
    y0 = axis.pt(0, 0)[1]
    shaft = Rectangle(width=0.48, height=1.06, stroke_width=0, fill_color=GOLD, fill_opacity=0.78)
    shaft.move_to(point(x, y0 + 0.72))
    pin = Triangle(fill_color=GOLD, fill_opacity=1.0, stroke_width=0).scale(0.25).rotate(PI)
    pin.move_to(point(x, y0 + 0.21))
    return VGroup(shaft, pin).set_z_index(6)


def marker_label(axis, distance, text, y):
    x = ruler_x(axis, distance)
    return chip(text, GOLD, 28, pad=0.14, fill_opacity=0.28).move_to(point(x, y)).set_z_index(10)


def measure_bar(x0, x1, y, color=TEAL, opacity=0.70, height=0.28):
    bar = Rectangle(width=x1 - x0, height=height, stroke_width=0, fill_color=color, fill_opacity=opacity)
    return bar.move_to(point((x0 + x1) / 2, y)).set_z_index(7)


def known_gap(axis):
    a, b = (ruler_x(axis, d) for d in (ARGENTINA_CM, SAUDI_ARABIA_CM))
    beam = measure_bar(a, b, -0.62)
    label = M(f"{GAP_CM:.1f} cm", 30, TEAL).move_to(point((a + b) / 2, -0.14)).set_z_index(12)
    return beam, label


def prediction_world():
    p5 = load_pic("p5")
    axis = survey_ruler(p5)
    first = average_marker(axis, ARGENTINA_CM)
    second = average_marker(axis, SAUDI_ARABIA_CM)
    beam, gap_label = known_gap(axis)
    computed = tag("computed")
    return p5, axis, first, second, beam, gap_label, computed


def prediction_card():
    card = question_card(QUESTION, ("○  yes", "○  no"), y=2.65, size=40, chip_size=32, color=TEXT)
    card.question.move_to(point(1.15, 2.65))
    for choice, x in zip(card.chips, (-0.35, 2.65)):
        choice[0].stretch_to_fit_width(2.45)
        choice[0].stretch_to_fit_height(0.88)
        choice[0].set_fill(TRACK, 0.45)
        choice.move_to(point(x, 1.48))
    card.set_z_index(11)
    return card


def p6_line_endpoints(p6_img):
    """Exact left and right ends of the printed horizontal scale line on p6.png from landmarks."""
    return px(p6_img, *L["p6"]["scale_line_left"]), px(p6_img, *L["p6"]["scale_line_right"])


def p6_end_labels(p6_img):
    """Consistent 0 cm / 220 cm endpoint labels aligned below the paper card scale line."""
    p_left, p_right = p6_line_endpoints(p6_img)
    return VGroup(
        T("0 cm", 28, TRACK).move_to(point(p_left[0], -2.92)),
        T("220 cm", 28, TRACK).move_to(point(p_right[0], -2.92)),
    ).set_z_index(10)


def p6_stop_marker(at_pt):
    """Crisp unnumbered vertical stop-mark tick for the off-white paper survey card."""
    tick = Line(at_pt + DOWN * 0.04, at_pt + UP * 0.68, color=PAPER_TEAL, stroke_width=7.5)
    cap = Triangle(fill_color=PAPER_TEAL, fill_opacity=1.0, stroke_width=0).scale(0.16).rotate(PI)
    cap.move_to(at_pt + UP * 0.76)
    return VGroup(tick, cap).set_z_index(8)


def p6_card_frame(p6_img):
    tl = px(p6_img, *L["p6"]["card_top_left"])
    br = px(p6_img, *L["p6"]["card_bottom_right"])
    return Rectangle(
        width=br[0] - tl[0], height=tl[1] - br[1],
        color=TRACK, stroke_width=4.5, stroke_opacity=0.85, fill_opacity=0,
    ).move_to((tl + br) / 2.0).set_z_index(6)


def station_headers(p7_img):
    """Group 1 and Group 2 headers centered above the two desk dividers in p7.png from landmarks."""
    xs = [
        float(px(p7_img, *L["p7"]["divider_left_top"])[0]),
        float(px(p7_img, *L["p7"]["divider_right_top"])[0]),
    ]
    headers = VGroup()
    for name, x in zip(("Group 1", "Group 2"), xs):
        lbl = T(name, 32, TEXT, weight=SEMIBOLD).move_to(point(x, 2.74))
        rule = Line(
            point(x - 2.45, 2.46), point(x + 2.45, 2.46),
            color=TRACK, stroke_width=2.8, stroke_opacity=0.65,
        )
        headers.add(VGroup(lbl, rule))
    headers.set_z_index(10)
    return headers, xs


def p7_divider_highlights(p7_img):
    """Crisp outlines aligned directly along the two upright privacy dividers in p7.png from landmarks."""
    p7l = L["p7"]
    outlines = VGroup()
    for tl_k, br_k in (
        ("divider_left_bbox_top_left", "divider_left_bbox_bottom_right"),
        ("divider_right_bbox_top_left", "divider_right_bbox_bottom_right"),
    ):
        tl = px(p7_img, *p7l[tl_k])
        br = px(p7_img, *p7l[br_k])
        rect = RoundedRectangle(
            width=br[0] - tl[0], height=tl[1] - br[1], corner_radius=0.05,
            color=WHITE, stroke_width=4.0, stroke_opacity=0.90, fill_opacity=0.0,
        ).move_to((tl + br) / 2.0)
        outlines.add(rect)
    return outlines.set_z_index(7)


def p7_block_highlights(p7_img):
    """Matching highlight frames around all four 6-block sets cleanly clear of the builders' hands."""
    p7l = L["p7"]
    g1l_tl, g1l_br = p7l["blocks_g1_left_top_left"], p7l["blocks_g1_left_bottom_right"]
    g1r_tl, g1r_br = p7l["blocks_g1_right_pyramid_top_left"], p7l["blocks_g1_right_pyramid_bottom_right"]
    g2l_tl, g2l_br = p7l["blocks_g2_left_top_left"], p7l["blocks_g2_left_bottom_right"]
    (g2p_x0, g2p_y0), (g2p_x1, g2p_y1), *_ = _p7_g2_pyramid_bbox()

    div_l_x = p7l["divider_left_bbox_top_left"][0]
    div_r_x = p7l["divider_right_bbox_top_left"][0]

    def _rect_box(x0, y0, x1, y1):
        tl = px(p7_img, x0, y0)
        br = px(p7_img, x1, y1)
        return RoundedRectangle(
            width=br[0] - tl[0], height=tl[1] - br[1], corner_radius=0.10,
            color=WHITE, stroke_width=4.5, stroke_opacity=0.95, fill_color=WHITE, fill_opacity=0.12,
        ).move_to((tl + br) / 2.0).set_z_index(9)

    def _pyramid_box(x0, y0, x1, y1):
        # Tapered pyramid-hugging trapezoid stays cleanly around the 3-2-1 stack without clipping hands.
        cx = (x0 + x1) / 2.0
        top_half = 23.0
        pts = [
            px(p7_img, x0 - 6, y1 + 6),
            px(p7_img, x1 + 6, y1 + 6),
            px(p7_img, cx + top_half, y0 - 2),
            px(p7_img, cx - top_half, y0 - 2),
        ]
        poly = Polygon(
            *pts, color=WHITE, stroke_width=4.5, stroke_opacity=0.95,
            fill_color=WHITE, fill_opacity=0.12,
        )
        poly.round_corners(0.08)
        return poly.set_z_index(9)

    box_g1l = _rect_box(g1l_tl[0] - 10, g1l_tl[1] - 6, min(div_l_x - 6, g1l_br[0] + 54), g1l_br[1] + 8)
    box_g1r = _pyramid_box(g1r_tl[0], g1r_tl[1], g1r_br[0], g1r_br[1])
    box_g2l = _rect_box(g2l_tl[0] - 10, g2l_tl[1] - 6, min(div_r_x - 4, g2l_br[0] + 56), g2l_br[1] + 8)
    box_g2r = _pyramid_box(g2p_x0, g2p_y0, g2p_x1, g2p_y1)
    return VGroup(box_g1l, box_g1r, box_g2l, box_g2r).set_z_index(9)


def talk_arcs(x, color=BLUE):
    """Two-way curved arcs spanning cleanly between partners' faces above each divider in p7.png."""
    return VGroup(
        CurvedArrow(
            point(x - 0.95, 1.48), point(x + 0.95, 1.48),
            angle=-0.52, color=color, stroke_width=7.5, tip_length=0.26,
        ).set_z_index(8),
        CurvedArrow(
            point(x + 0.95, 1.10), point(x - 0.95, 1.10),
            angle=-0.45, color=color, stroke_width=7.5, tip_length=0.26,
        ).set_z_index(8),
    ).set_z_index(8)


def check_loop(x):
    """Distinct TEAL check-loop arrows enclosing a crisp checkmark medallion for Group 2."""
    top_arc = CurvedArrow(
        point(x - 0.90, 1.28), point(x + 0.90, 1.28),
        angle=-0.95, color=TEAL, stroke_width=8.0, tip_length=0.28,
    ).set_z_index(8)
    bot_arc = CurvedArrow(
        point(x + 0.90, 1.04), point(x - 0.90, 1.04),
        angle=-0.95, color=TEAL, stroke_width=8.0, tip_length=0.28,
    ).set_z_index(8)
    medallion = Circle(
        radius=0.25, color=TEAL, stroke_width=3.8,
        fill_color=PAPER_TEAL, fill_opacity=0.95,
    ).move_to(point(x, 1.16)).set_z_index(9)
    tick = VMobject(color=WHITE, stroke_width=5.0)
    tick.set_points_as_corners([
        point(x - 0.11, 1.16), point(x - 0.02, 1.07), point(x + 0.12, 1.26),
    ])
    tick.set_cap_style(CapStyleType.ROUND)
    tick.joint_type = LineJointType.ROUND
    tick.set_z_index(10)
    return VGroup(top_arc, VGroup(bot_arc, medallion, tick))


def error_fields(xs):
    fields = VGroup()
    for x in xs:
        box = RoundedRectangle(
            width=2.42, height=0.78, corner_radius=0.15, color=TRACK,
            stroke_width=3, fill_color=PAPER, fill_opacity=1,
        ).move_to(point(x, -2.52))
        label = T("Errors:", 28, TEXT).move_to(point(x - 0.46, -2.52))
        blank = Line(point(x + 0.24, -2.65), point(x + 0.94, -2.65), color=TRACK, stroke_width=3)
        fields.add(VGroup(box, label, blank))
    return fields.set_z_index(9)


def restatement_badge(x):
    label = T("restate + check", 26, WHITE, weight=SEMIBOLD)
    box = RoundedRectangle(
        corner_radius=0.14, width=label.width + 0.36, height=label.height + 0.26,
        stroke_color=TEAL, stroke_width=3.2, fill_color=PAPER_TEAL, fill_opacity=0.95,
    )
    box.move_to(point(x, 2.02)).set_z_index(9)
    label.move_to(box).set_z_index(10)
    return VGroup(box, label)


def table_preview():
    """Four lesson rows, with numbers exposed only where this film has already shown them."""
    left, right = -5.46, 5.46
    xs = [-3.92, -1.09, 1.74, 4.24]
    top, row_height = 2.36, 0.81
    bottom = top - 5 * row_height
    frame = RoundedRectangle(
        width=right - left, height=top - bottom, corner_radius=0.18,
        fill_color=PAPER, fill_opacity=1, stroke_color=TRACK, stroke_width=3,
    )
    frame.move_to(point(0, (top + bottom) / 2))
    grid = VGroup(
        *[Line(point(left + 0.06, top - i * row_height), point(right - 0.06, top - i * row_height),
               color=TRACK, stroke_width=1.5, stroke_opacity=0.47) for i in range(1, 5)],
        *[Line(point(x, bottom + 0.07), point(x, top - 0.07), color=TRACK, stroke_width=1.5,
               stroke_opacity=0.47) for x in (-2.42, 0.26, 3.02)],
    )
    headings = VGroup(*[
        T(v, 28, TEXT, weight=BOLD).move_to(point(x, top - 0.40))
        for x, v in zip(xs, ("Country", "Stranger", "Know a little", "Close"))
    ])
    values = VGroup()
    for i, (country, stranger) in enumerate(
        (("Argentina", "76.5 cm"), ("United States", "?"), ("Saudi Arabia", "126.9 cm"), ("Romania", "?")),
        start=1,
    ):
        y = top - (i + 0.5) * row_height
        values.add(VGroup(
            T(country, 28, TEXT).move_to(point(xs[0], y)),
            *[T(v, 28, TRACK if v == "?" else GOLD).move_to(point(x, y))
              for x, v in zip(xs[1:], (stranger, "?", "?"))],
        ))
    return frame, grid, headings, values


class S00LinkAndQuestion(SpokenScene):
    def construct(self):
        self.camera.background_color = base_bg()
        bg = load_pic("p1")
        track = floor_track(bg, "p1")
        ra = boundary_for(bg, "p1", "student", opacity=0.26)
        rb = boundary_for(bg, "p1", "friend", opacity=0.26)
        scope = tag()
        question = title("What if friends keep asking?", GREEN)
        words = word_tile(at=(-0.20, 0.45))
        check = check_arc()
        permission = permission_arc()
        py = pressure_y(bg, "p3")
        self.add(bg, track, ra, rb, question)
        self.add_foreground_mobject(scope)

        self.at("clear words")
        self.play(FadeIn(words, shift=LEFT * 0.40), run_time=0.80)

        self.at("checking meaning")
        self.play(Create(check), run_time=0.95)

        self.at("asking permission")
        self.play(Create(permission), run_time=1.40)

        self.at("yet why")
        p2_ref = load_pic("p2")
        request = pressure(tip_x=0.10, y=py, start_x=1.65)
        self.play(FadeOut(words), FadeOut(check), FadeOut(permission), run_time=0.25)
        bg = swap_pose(
            self, bg, "p2",
            swap_extra=(
                Transform(ra, boundary_for(p2_ref, "p2", "student", opacity=0.26)),
                Transform(rb, boundary_for(p2_ref, "p2", "friend", opacity=0.26)),
            ),
            extra=(GrowArrow(request),),
            run_time=0.75,
        )
        self.play(Transform(request, pressure(tip_x=-2.25, y=py, start_x=1.65)), run_time=0.72)

        self.at("friends keep asking")
        self.play(
            Transform(request, pressure(tip_x=-0.95, y=py, start_x=1.65), rate_func=there_and_back),
            ra.animate(rate_func=there_and_back).set_stroke(width=7.5),
            run_time=1.40,
        )

        self.at("and why did")
        p1_ref = load_pic("p1")
        ax = float(feet_pos(p1_ref, "p1", "student")[0])
        bx = float(feet_pos(p1_ref, "p1", "friend")[0])
        fy = floor_y_for(p1_ref, "p1")
        span = measure_bar(ax, bx, -3.40, color=TEAL, opacity=0.72, height=0.22)
        guides = VGroup(*[
            Line(point(x, fy), point(x, -3.54), color=TEAL, stroke_width=4.5)
            for x in (ax, bx)
        ]).set_z_index(7)
        unknown = chip("?", TEAL, 44, fill_opacity=0.40).move_to(point((ax + bx) / 2.0, -1.10)).set_z_index(9)
        self.play(FadeOut(question), FadeOut(request), run_time=0.25)
        bg = swap_pose(
            self, bg, "p1",
            swap_extra=(
                Transform(ra, boundary_for(p1_ref, "p1", "student", opacity=0.26)),
                Transform(rb, boundary_for(p1_ref, "p1", "friend", opacity=0.26)),
            ),
            extra=(GrowFromEdge(guides, UP),),
            run_time=0.85,
        )

        self.at("about half a meter")
        self.play(GrowFromCenter(span), FadeIn(unknown), run_time=1.60)
        self.finish()


class S01Title(TitleCard):
    TITLE = "Holding Boundaries and Measuring Personal Space"
    LESSON = "Communication, Boundaries and Consent"

    def construct(self):
        self.camera.background_color = base_bg()
        bg = load_pic("p1")
        track = floor_track(bg, "p1")
        ra = boundary_for(bg, "p1", "student", opacity=0.26)
        rb = boundary_for(bg, "p1", "friend", opacity=0.26)
        scope = tag()
        ax = float(feet_pos(bg, "p1", "student")[0])
        bx = float(feet_pos(bg, "p1", "friend")[0])
        fy = floor_y_for(bg, "p1")
        span = measure_bar(ax, bx, -3.40, color=TEAL, opacity=0.72, height=0.22)
        guides = VGroup(*[
            Line(point(x, fy), point(x, -3.54), color=TEAL, stroke_width=4.5)
            for x in (ax, bx)
        ]).set_z_index(7)
        unknown = chip("?", TEAL, 44, fill_opacity=0.40).move_to(point((ax + bx) / 2.0, -1.10)).set_z_index(9)

        # Center both lines of the main title and both lines of the subtitle horizontally in the upper gap.
        left_head_r = float(px(bg, *L["p1"]["student_forehead"])[0])
        right_head_l = float(px(bg, *L["p1"]["friend_forehead"])[0])
        gap_cx = (left_head_r + right_head_l) / 2.0
        gap_w = (right_head_l - left_head_r) - 1.10

        heading = VGroup(
            T("Holding Boundaries and", 36, TEXT, font=TITLE_FONT),
            T("Measuring Personal Space", 36, TEXT, font=TITLE_FONT),
        ).arrange(DOWN, buff=0.14)
        fit(heading, max_w=min(6.0, gap_w))
        lesson = VGroup(
            T("Communication, Boundaries", 26, TRACK),
            T("and Consent", 26, TRACK),
        ).arrange(DOWN, buff=0.12)
        fit(lesson, max_w=min(5.8, gap_w))

        title_block = VGroup(heading, lesson).arrange(DOWN, buff=0.24)
        title_block.move_to(point(gap_cx, 2.52)).set_z_index(12)
        top_limit = config.frame_height / 2.0 - 0.42
        if title_block.get_top()[1] > top_limit:
            title_block.shift(DOWN * (title_block.get_top()[1] - top_limit))

        self.add(bg, track, ra, rb, guides, span, unknown)
        self.add_foreground_mobject(scope)
        fade_rt = min(0.40, self.narration_s * 0.25)
        hold_rt = max(0.20, self.narration_s - fade_rt)
        self.play(
            FadeOut(guides), FadeOut(span), FadeOut(unknown),
            FadeIn(heading, shift=UP * 0.08), FadeIn(lesson, shift=UP * 0.08),
            run_time=fade_rt,
        )
        self.play(
            ra.animate(rate_func=there_and_back).set_stroke(width=7.8).set_fill(GREEN, 0.36),
            run_time=hold_rt,
        )


class S02PressureAndRefusal(SpokenScene):
    def construct(self):
        self.camera.background_color = base_bg()
        bg = load_pic("p1")
        track = floor_track(bg, "p1")
        ra = boundary_for(bg, "p1", "student", opacity=0.26)
        rb = boundary_for(bg, "p1", "friend", opacity=0.26)
        scope = tag()
        py = pressure_y(bg, "p3")
        request = pressure(tip_x=-1.45, y=py, start_x=1.65)
        p2_refuse_ref = load_pic("p2_refuse")
        shield = refusal_arc(p2_refuse_ref, "p2_refuse")
        skill = T("refusal skill", 32, TEAL).move_to(point(-0.45, 0.92)).set_z_index(10)
        no = chip("No", TEAL, 36).move_to(point(-0.55, 0.88)).set_z_index(10)
        self.add(bg, track, ra, rb)
        self.add_foreground_mobject(scope)

        self.at("peer pressure")
        p2_ref = load_pic("p2")
        bg = swap_pose(
            self, bg, "p2",
            swap_extra=(
                Transform(ra, boundary_for(p2_ref, "p2", "student", opacity=0.26)),
                Transform(rb, boundary_for(p2_ref, "p2", "friend", opacity=0.18)),
            ),
            extra=(GrowArrow(request),),
            run_time=0.62,
        )
        self.play(
            Transform(request, pressure(-2.45, y=py, start_x=1.65)),
            ra.animate(rate_func=there_and_back).set_stroke(width=8.8).set_fill(GREEN, 0.40),
            run_time=0.92,
        )

        self.at("friends expect")
        self.play(Transform(request, pressure(-1.35, y=py, start_x=1.65)), run_time=0.38)
        self.play(
            Transform(request, pressure(-2.48, y=py, start_x=1.65)),
            ra.animate(rate_func=there_and_back).set_stroke(width=9.5).set_fill(GREEN, 0.42),
            run_time=0.58,
        )
        self.play(Transform(request, pressure(-1.55, y=py, start_x=1.65)), run_time=0.32)
        self.play(
            Transform(request, pressure(-2.20, y=py, start_x=1.65)),
            ra.animate(rate_func=there_and_back).set_stroke(width=8.5).set_fill(GREEN, 0.36),
            run_time=0.48,
        )

        self.at("a refusal skill", lead=0.45)
        # Keep Person B and the peer-pressure friend in the active pressuring pose while pressure pushes;
        # only Person A shifts into the tall calm refusal stance behind the teal shield.
        bg = swap_pose(
            self, bg, "p2_refuse",
            swap_extra=(
                Transform(ra, boundary_for(p2_refuse_ref, "p2_refuse", "student", opacity=0.26)),
            ),
            extra=(
                DrawBorderThenFill(shield),
                Transform(request, pressure(-1.86, y=py, start_x=1.65)),
            ),
            run_time=1.05,
        )
        self.play(FadeIn(skill), run_time=0.58)

        self.at("to decline")
        self.play(shield[0].animate.set_fill(TEAL, 0.64), request.animate.shift(RIGHT * 0.50), run_time=1.25)

        self.at("holding your limit")
        self.play(ra.animate.set_fill(GREEN, 0.36).set_stroke(width=6.5), run_time=1.20)

        self.at("saying no")
        self.play(swap(skill, no, run_time=1.00))

        self.at("a calm no")
        # Deflect the mid-body pressure arrow cleanly downward above the floor line, then relax Person B.
        self.play(
            request.animate.rotate(0.42, about_point=request.get_center()).scale(0.62).shift(DOWN * 0.45),
            run_time=0.85,
        )
        path = CubicBezier(
            request.get_center(),
            point(-0.30, -1.55),
            point(0.15, -2.08),
            point(0.55, -2.38),
        )
        self.play(MoveAlongPath(request, path), run_time=0.80)
        self.play(FadeOut(request), run_time=0.35)
        p3_ref = load_pic("p3")
        bg = swap_pose(
            self, bg, "p3",
            swap_extra=(Transform(rb, boundary_for(p3_ref, "p3", "friend", opacity=0.18)),),
            run_time=0.14,
            swap_rt=0.10,
        )
        self.finish()


class S03HabitsWordsAndTone(SpokenScene):
    def construct(self):
        self.camera.background_color = base_bg()
        bg = load_pic("p3")
        p3_ref = load_pic("p3")
        p3_push_ref = load_pic("p3_push")
        track = floor_track(bg, "p3")
        ra = boundary_for(bg, "p3", "student")
        rb = boundary_for(bg, "p3", "friend")
        shield = refusal_arc(bg, "p3")
        scope = tag()
        count = title("Four habits for calm refusal", TEAL)
        reaction = boxed_label("?", TRACK, size=56, box=(1.32, 1.28), fill_opacity=0.36)
        rx = float(px(bg, *L["p3"]["friend_hair_right"])[0]) + 0.85
        ry = float(px(bg, *L["p3"]["friend_head_top"])[1]) + 0.08
        reaction.move_to(point(rx, ry)).set_z_index(10)
        bar = limit_bar()
        plain = T("state limit plainly", 34, BLUE).move_to(point(-0.08, 0.92)).set_z_index(10)
        plain_return = T("state limit plainly", 34, BLUE).move_to(plain).set_z_index(10)
        habit2 = VGroup(
            T("even voice &", 32, GOLD),
            T("steady posture", 32, GOLD),
        ).arrange(DOWN, buff=0.12).move_to(point(-0.08, 1.18)).set_z_index(10)
        vague = DashedVMobject(
            CubicBezier(
                point(-2.10, 0.35), point(-1.05, 0.92),
                point(0.25, -0.22), point(1.95, 0.35),
                color=RED, stroke_width=8,
            ),
            num_dashes=11,
        ).set_z_index(6)
        delay = T("“maybe later”", 34, RED).move_to(plain).set_z_index(10)
        delay_strike = Line(
            delay.get_left() + LEFT * 0.14 + DOWN * 0.02,
            delay.get_right() + RIGHT * 0.14 + UP * 0.02,
            color=RED, stroke_width=5.5,
        ).set_z_index(11)
        delay_strike.layout_ok = {"covered", "near"}
        py = pressure_y(bg, "p3")
        request = pressure(tip_x=-0.35, y=py, start_x=1.65)
        tone = voice_tone_arcs(bg)
        posture = posture_arrow(bg)
        self.add(bg, track, ra, rb, shield)
        self.add_foreground_mobject(scope)

        self.at("calm refusal")
        self.play(FadeIn(count, shift=UP * 0.12), run_time=1.20)

        self.at("no words can guarantee")
        self.play(GrowFromCenter(reaction.box), run_time=0.68)
        self.play(FadeIn(reaction.label), run_time=0.48)

        self.at("first")
        self.play(FadeOut(shield), GrowFromPoint(bar, bar.get_start()), run_time=0.72)
        self.play(FadeIn(plain), run_time=0.52)

        self.at("skipping vague delays")
        self.play(FadeOut(bar), Create(vague), swap(plain, delay, run_time=0.95))
        self.play(Create(delay_strike), run_time=0.30)

        self.at("invite repeat asking")
        bg = swap_pose(
            self, bg, "p3_push",
            swap_extra=(Transform(rb, boundary_for(p3_push_ref, "p3_push", "friend", opacity=0.18)),),
            extra=(GrowArrow(request),),
            run_time=0.52,
            swap_rt=0.12,
        )
        self.play(Transform(request, pressure(-1.75, y=py, start_x=1.65), rate_func=there_and_back), run_time=0.68)
        # Crossed-out delay gives way back to the solid BLUE habit bar as the final visual takeaway of Habit 1.
        bar = limit_bar()
        bg = swap_pose(
            self, bg, "p3",
            swap_extra=(Transform(rb, boundary_for(p3_ref, "p3", "friend")),),
            extra=(
                FadeOut(request), FadeOut(vague), FadeOut(delay_strike),
                GrowFromPoint(bar, bar.get_start()),
                swap(delay, plain_return, run_time=0.58),
            ),
            run_time=0.70,
            swap_rt=0.12,
        )

        self.at("second")
        self.play(swap(plain_return, habit2, run_time=0.68))

        self.at("an even voice", lead=0.05)
        self.play(LaggedStart(*[Create(ring) for ring in tone], lag_ratio=0.22), run_time=0.82)

        self.at("steady posture", lead=0.05)
        self.play(GrowArrow(posture), run_time=0.82)

        self.at("reinforce your words")
        self.play(
            bar.animate.set_stroke(width=16),
            tone.animate.set_stroke(width=6.5),
            posture.animate.set_color(GOLD).set_stroke(width=8.5),
            run_time=1.05,
        )
        self.finish()


class S04HabitsShiftAndGuiding(SpokenScene):
    def construct(self):
        self.camera.background_color = base_bg()
        bg = load_pic("p3")
        p3_push_ref = load_pic("p3_push")
        track = floor_track(bg, "p3")
        ra = boundary_for(bg, "p3", "student")
        rb = boundary_for(bg, "p3", "friend")
        shield = refusal_arc(bg, "p3")
        scope = tag()
        count = title("Four habits for calm refusal", TEAL)
        branch = CurvedArrow(
            point(-2.15, 0.25), point(-0.15, 1.38), angle=-0.55,
            color=TEAL, stroke_width=7, tip_length=0.28,
        ).set_z_index(7)
        option = RoundedRectangle(
            width=1.42, height=1.08, corner_radius=0.20, color=GREEN,
            stroke_width=5, fill_color=GREEN, fill_opacity=0.24,
        ).move_to(point(0.75, 1.38)).set_z_index(7)
        option_icon = VGroup(
            Line(point(-0.46, 0.0), point(-0.08, 0.0), color=GREEN, stroke_width=5.5),
            Arrow(
                point(-0.10, 0.0), point(0.46, 0.28), buff=0, color=GREEN,
                stroke_width=5.5, tip_length=0.18, max_stroke_width_to_length_ratio=10,
            ),
            Arrow(
                point(-0.10, 0.0), point(0.46, -0.28), buff=0, color=GREEN,
                stroke_width=5.5, tip_length=0.18, max_stroke_width_to_length_ratio=10,
            ),
            Dot(point(-0.08, 0.0), radius=0.065, color=GREEN),
        ).move_to(option.get_center()).set_z_index(8)
        label = T("shift or alternative", 32, GREEN).move_to(point(0.30, 2.38)).set_z_index(10)
        py = pressure_y(bg, "p3")
        request = pressure(tip_x=-1.86, y=py, start_x=1.65)
        checking = check_arc()
        guide = title("Comfortable limits vary widely", GREEN)
        self.add(bg, track, ra, rb, shield, count)
        self.add_foreground_mobject(scope)

        self.at("third")
        self.play(Create(branch), run_time=1.18)

        self.at("suggest an alternative")
        self.play(DrawBorderThenFill(option), FadeIn(option_icon), run_time=0.85)
        self.play(FadeIn(label), run_time=0.62)

        self.at("fourth")
        self.play(FadeOut(branch), FadeOut(option), FadeOut(option_icon), FadeOut(label), run_time=0.28)
        bg = swap_pose(
            self, bg, "p3_push",
            swap_extra=(Transform(rb, boundary_for(p3_push_ref, "p3_push", "friend", opacity=0.18)),),
            extra=(GrowArrow(request),),
            run_time=0.72,
            swap_rt=0.12,
        )

        self.at("repeat the limit")
        student_x = float(feet_pos(bg, "p3_push", "student")[0])
        echo = shield[1].copy().set_stroke(TEAL, width=11, opacity=0.95).set_z_index(7)
        pulse_origin = point(student_x, py)
        self.add(echo)
        self.play(
            shield[0].animate(rate_func=there_and_back).scale(1.16, about_point=pulse_origin).set_fill(TEAL, 0.90),
            shield[1].animate(rate_func=there_and_back).scale(1.16, about_point=pulse_origin).set_stroke(WHITE, width=14),
            echo.animate.shift(RIGHT * 0.95).scale(1.12, about_point=pulse_origin).set_stroke(opacity=0.0),
            request.animate(rate_func=there_and_back).shift(RIGHT * 0.65),
            run_time=0.82,
        )
        self.remove(echo)

        self.at("step away")
        p3_right, p3_turned = split_p3_step_away()
        step_dx = 1.45
        fy = floor_y_for(bg, "p3_push")
        origin_x = float(ra.get_right()[0])

        def _make_step_trail():
            cur_r = float(ra.get_right()[0]) + 0.16
            g = VGroup()
            if origin_x - cur_r > 0.18:
                g.add(Dot(point(origin_x, fy), radius=0.06, color=TEAL))
                g.add(DashedLine(
                    point(origin_x, fy), point(cur_r, fy),
                    color=TEAL, stroke_width=5.0, dash_length=0.18,
                ))
            return g.set_z_index(4)

        step_trail = always_redraw(_make_step_trail)
        self.add(p3_right, p3_turned, step_trail)
        self.remove(bg)
        self.bring_to_back(p3_right)
        self.play(FadeOut(request), FadeOut(shield), run_time=0.16)
        self.play(
            p3_turned.animate.shift(LEFT * (step_dx * 0.50) + UP * 0.06),
            ra.animate.shift(LEFT * (step_dx * 0.50)).stretch_to_fit_width(2.75),
            run_time=0.40,
            rate_func=smooth,
        )
        self.play(
            p3_turned.animate.shift(LEFT * (step_dx * 0.50) + DOWN * 0.06),
            ra.animate.shift(LEFT * (step_dx * 0.50)).stretch_to_fit_width(2.35),
            run_time=0.42,
            rate_func=smooth,
        )

        self.at("tell a trusted adult")
        step_trail.clear_updaters()
        self.play(
            FadeOut(p3_right), FadeOut(p3_turned), FadeOut(ra), FadeOut(rb),
            FadeOut(step_trail), FadeOut(track), FadeOut(count),
            run_time=0.22,
        )
        self.remove(p3_right, p3_turned)
        bg = load_pic("p4")
        callout = adult_callout(bg)
        p4_track = floor_track(bg, "p4")
        bg.scale(1.04)
        self.play(
            FadeIn(bg), bg.animate.scale(1.0 / 1.04), FadeIn(p4_track),
            run_time=0.55,
            rate_func=smooth,
        )
        self.bring_to_back(bg)
        self.play(
            FadeIn(callout[0]), Create(callout[1]),
            FadeIn(callout[2], shift=UP * 0.10), GrowFromCenter(callout[3]),
            run_time=0.78,
        )

        self.at("feel unsafe")
        self.play(callout[3].animate(rate_func=there_and_back).set_stroke(TEAL, width=5.5), run_time=0.90)

        self.at("here is the rule")
        p3_ref = load_pic("p3")
        ra_new = boundary_for(p3_ref, "p3", "student")
        rb_new = boundary_for(p3_ref, "p3", "friend")
        bg = fade_swap_pic(
            self, bg, "p3",
            out_anims=(FadeOut(callout), FadeOut(p4_track)),
            in_anims=(FadeIn(track), FadeIn(ra_new), FadeIn(rb_new)),
            out_time=0.22,
            in_time=0.50,
        )

        self.at("limits vary widely", lead=0.40)
        self.play(
            Transform(ra_new, boundary_for(bg, "p3", "student", width=RING_W_WIDE, height=RING_H_WIDE, opacity=0.22)),
            Transform(rb_new, boundary_for(bg, "p3", "friend", width=RING_W_NARROW, height=RING_H_NARROW, opacity=0.22)),
            FadeIn(guide),
            run_time=1.05,
        )

        self.at("hold yours calmly")
        shield_new = refusal_arc(bg, "p3")
        self.play(DrawBorderThenFill(shield_new), run_time=0.88)

        self.at("check others directly")
        self.play(Create(checking), run_time=1.10)
        self.finish()


class S05GlobalScale(SpokenScene):
    def construct(self):
        self.camera.background_color = base_bg()
        bg = load_pic("p3")
        track = floor_track(bg, "p3")
        ra = boundary_for(bg, "p3", "student", width=RING_W_WIDE, height=RING_H_WIDE, opacity=0.22)
        rb = boundary_for(bg, "p3", "friend", width=RING_W_NARROW, height=RING_H_NARROW, opacity=0.22)
        prior_cues = VGroup(refusal_arc(bg, "p3"), check_arc())
        schematic, computed = tag("schematic"), tag("computed")
        p5_ref = load_pic("p5")
        ruler = survey_ruler(p5_ref)
        badges = [
            chip(label, TEXT, 36).move_to(point(1.15, 2.75)).set_z_index(10)
            for label in ("Nearly 9,000 people", "53 sites", "42 countries")
        ]
        self.add(bg, track, ra, rb, prior_cues)
        self.add_foreground_mobject(schematic)

        self.at("just how widely")
        self.play(FadeOut(prior_cues), FadeOut(ra), FadeOut(rb), FadeOut(track), run_time=0.25)
        bg = swap_pose(self, bg, "p5", run_time=0.14, swap_rt=0.12)
        self.play(Create(ruler.main), run_time=0.60)
        self.remove_foreground_mobject(schematic)
        self.play(
            LaggedStart(*[Create(tk) for tk in ruler.ticks], lag_ratio=0.12),
            FadeIn(ruler.tick_labels),
            swap(schematic, computed, run_time=0.95),
            run_time=1.00,
        )
        self.add_foreground_mobject(computed)

        self.at("researchers surveyed")
        self.play(FadeIn(badges[0], shift=UP * 0.12), run_time=0.80)

        self.at("53 sites")
        self.play(swap(badges[0], badges[1], run_time=0.75))

        self.at("42 countries")
        self.play(swap(badges[1], badges[2], run_time=0.75))

        self.at("each marked", lead=0.35)
        p6_preview = load_pic("p6")
        p_left, p_right = p6_line_endpoints(p6_preview)
        ends = p6_end_labels(p6_preview)
        start_pt = p_left + 0.88 * (p_right - p_left)
        stop_pt = p_left + 0.56 * (p_right - p_left)
        stop_mark = p6_stop_marker(start_pt)
        full_line = Rectangle(
            width=p_right[0] - p_left[0], height=0.10, stroke_width=0,
            fill_color=TRACK, fill_opacity=0.35,
        ).move_to((p_left + p_right) / 2.0).set_z_index(6)
        stop_span = Rectangle(
            width=stop_pt[0] - p_left[0], height=0.18, stroke_width=0,
            fill_color=PAPER_TEAL, fill_opacity=0.58,
        ).move_to((p_left + stop_pt) / 2.0).set_z_index(7)
        card_border = p6_card_frame(p6_preview)
        shared_picture = title("A shared picture", TEXT, 36, y=2.82)

        self.remove_foreground_mobject(computed)
        bg = fade_swap_pic(
            self, bg, "p6",
            out_anims=(FadeOut(badges[2]), FadeOut(ruler), FadeOut(computed)),
            in_anims=(FadeIn(ends), FadeIn(schematic)),
            out_time=0.30,
            in_time=0.45,
        )
        self.add_foreground_mobject(schematic)

        self.at("figure should stop", lead=0.20)
        self.play(FadeIn(stop_mark), run_time=0.32)
        self.play(stop_mark.animate.shift(stop_pt - start_pt), run_time=1.05, rate_func=smooth)

        self.at("scale from zero")
        self.play(
            GrowFromEdge(full_line, LEFT),
            GrowFromEdge(stop_span, LEFT),
            ends[0].animate.set_color(TEXT),
            ends[1].animate.set_color(TEXT),
            run_time=1.35,
        )

        self.at("the shared picture")
        self.play(FadeIn(shared_picture), Create(card_border), run_time=0.95)

        self.at("words", lead=-0.10)
        self.remove_foreground_mobject(schematic)
        bg = fade_swap_pic(
            self, bg, "p5",
            out_anims=(
                FadeOut(shared_picture), FadeOut(stop_mark),
                FadeOut(full_line), FadeOut(stop_span),
                FadeOut(ends), FadeOut(card_border), FadeOut(schematic),
            ),
            in_anims=(FadeIn(ruler), FadeIn(computed)),
            out_time=0.30,
            in_time=0.45,
        )
        self.add_foreground_mobject(computed)
        self.finish()


class S06CompareMath(SpokenScene):
    def construct(self):
        self.camera.background_color = base_bg()
        bg = load_pic("p5")
        axis = survey_ruler(bg)
        head = title("Surveyed groups: stranger averages", size=34, y=3.30, x=0.85)
        first = average_marker(axis, ARGENTINA_CM)
        second = average_marker(axis, SAUDI_ARABIA_CM)
        first_label = marker_label(axis, ARGENTINA_CM, "Argentina: 76.5 cm", -0.44)
        second_label = marker_label(axis, SAUDI_ARABIA_CM, "Saudi Arabia: 126.9 cm", 0.36)
        formula = M("gap = larger − smaller", 34, TEXT).move_to(point(1.15, 1.85)).set_z_index(10)
        calculation = RoundedRectangle(
            width=7.80, height=1.04, corner_radius=0.17, stroke_width=0,
            fill_color=PAPER, fill_opacity=1,
        ).move_to(point(1.15, 1.85)).set_z_index(9)
        terms = VGroup(
            M("126.9", 36, GOLD), M("− 76.5", 36, GOLD), M("= 50.4 cm", 36, TEAL),
        ).arrange(RIGHT, buff=0.25).move_to(point(1.15, 1.85)).set_z_index(10)
        beam, value = known_gap(axis)
        computed = tag("computed")
        self.add(bg, axis)
        self.add_foreground_mobject(computed)

        self.at("for talking with strangers")
        self.play(FadeIn(head), run_time=1.00)

        self.at("argentina", lead=0.50)
        self.play(GrowFromEdge(first, DOWN), run_time=1.35)

        self.at("76 5")
        self.play(FadeIn(first_label), run_time=0.85)

        self.at("saudi arabia", lead=0.45)
        self.play(GrowFromEdge(second, DOWN), run_time=1.40)

        self.at("126 9")
        self.play(FadeIn(second_label), run_time=0.95)

        self.at("subtract smaller")
        self.play(GrowFromCenter(calculation), FadeIn(formula), run_time=1.05)

        self.at("to find the gap")
        self.play(first[0].animate.set_fill(GOLD, 1.0), second[0].animate.set_fill(GOLD, 1.0), run_time=1.00)

        self.at("126 9 minus")
        self.play(swap(formula, terms[0], run_time=0.72), calculation.animate.set_fill("#405166", 1.0))

        self.at("minus 76 5", lead=0.06)
        self.play(FadeIn(terms[1]), run_time=0.70)

        self.at("equals 50 4")
        self.play(FadeOut(first_label), FadeOut(second_label), run_time=0.35)
        self.play(FadeIn(terms[2]), GrowFromEdge(beam, LEFT), run_time=0.92)
        self.play(FadeIn(value), run_time=0.50)
        self.finish()


class S07Predict(SpokenScene):
    def construct(self):
        self.camera.background_color = base_bg()
        p5, axis, first, second, beam, gap_label, computed = prediction_world()
        left = ruler_x(axis, ARGENTINA_CM)
        right = ruler_x(axis, ARGENTINA_CM + 50)
        reference = measure_bar(left, right, 1.12, TRACK, 0.84, height=0.48)
        label = T("50 cm · half a meter", 32, TEXT).move_to(point((left + right) / 2, 1.75)).set_z_index(10)
        card = prediction_card()
        head = title("Surveyed groups: stranger averages", size=34, y=3.30, x=0.85)
        result = VGroup(
            M("126.9", 36, GOLD), M("− 76.5", 36, GOLD), M("= 50.4 cm", 36, TEAL),
        ).arrange(RIGHT, buff=0.25).move_to(point(1.15, 1.85)).set_z_index(10)
        calculation = RoundedRectangle(
            width=7.80, height=1.04, corner_radius=0.17, stroke_width=0,
            fill_color="#405166", fill_opacity=1,
        ).move_to(point(1.15, 1.85)).set_z_index(9)
        self.add(p5, axis, first, second, beam, gap_label, head, calculation, result)
        self.add_foreground_mobject(computed)

        self.at("half a meter")
        self.play(FadeOut(head), FadeOut(result), FadeOut(calculation), GrowFromEdge(reference, LEFT), run_time=0.85)

        self.at("50 centimeters", lead=0.14)
        self.play(FadeIn(label), run_time=0.65)

        self.at("our gap")
        overlay = measure_bar(left, ruler_x(axis, SAUDI_ARABIA_CM), 0.45, TEAL, 0.96, height=0.48)
        self.play(GrowFromEdge(overlay, LEFT), run_time=1.30)

        self.at("just over")
        self.play(overlay.animate.set_fill(TEAL, 0.68), reference.animate.set_fill(TRACK, 0.56), run_time=1.05)

        self.at("does this survey prove")
        self.play(FadeOut(reference), FadeOut(label), FadeOut(overlay), run_time=0.48)
        self.play(FadeIn(card.question), run_time=0.68)

        self.at("national culture")
        self.play(FadeIn(card.chips[0], shift=RIGHT * 0.35), run_time=0.85)

        self.at("caused that difference", lead=0.09)
        self.play(FadeIn(card.chips[1], shift=LEFT * 0.35), run_time=1.05)
        self.finish()


class S08PredictPause(Scene):
    def construct(self):
        self.camera.background_color = base_bg()
        p5, axis, first, second, beam, gap_label, computed = prediction_world()
        card = prediction_card()
        self.add(p5, axis, first, second, beam, gap_label, card)
        self.add_foreground_mobject(computed)
        # Gentle slow shimmer on the 50.4 cm span keeps the pause alive without hinting at yes/no.
        for _ in range(2):
            self.play(beam.animate.set_fill(TEAL, 0.96), rate_func=there_and_back, run_time=2.25)


class S09RevealAndLimits(SpokenScene):
    def construct(self):
        self.camera.background_color = base_bg()
        p5, axis, first, second, beam, gap_label, computed = prediction_world()
        question = prediction_card()
        no = question.chips[1]
        schematic = tag("schematic")
        paper_label = title("Stated preferences", TEXT, 36, y=2.82)
        surveyed = title("Surveyed groups", size=38, y=3.30, x=0.85)
        first_label = marker_label(axis, ARGENTINA_CM, "Argentina: 76.5 cm", -0.44)
        second_label = marker_label(axis, SAUDI_ARABIA_CM, "Saudi Arabia: 126.9 cm", 0.36)

        self.add(p5, axis, first, second, beam, gap_label, question)
        self.add_foreground_mobject(computed)

        self.at("now")
        neutral_label = no[1]
        no[0].set_z_index(11)
        filled_label = T("●  no", 32, WHITE, weight=SEMIBOLD).move_to(neutral_label).set_z_index(13)
        self.play(
            no[0].animate.set_stroke(TEAL, width=6).set_fill(PAPER_TEAL, opacity=0.92),
            swap(neutral_label, filled_label, run_time=0.45),
            run_time=0.45,
        )
        no.remove(neutral_label)
        no.add(filled_label)

        self.at("survey compared groups")
        self.play(FadeOut(question), FadeOut(gap_label), FadeOut(beam), run_time=0.75)
        self.play(first[0].animate.set_fill(GOLD, 1.0), second[0].animate.set_fill(GOLD, 1.0), run_time=0.60)

        self.at("without testing")
        self.play(FadeIn(first_label), FadeIn(second_label), run_time=0.95)

        self.at("paper drawings", lead=0.65)
        p6_preview = load_pic("p6")
        p_left, p_right = p6_line_endpoints(p6_preview)
        ends = p6_end_labels(p6_preview)
        start_pt = p_left + 0.85 * (p_right - p_left)
        stop_pt = p_left + 0.52 * (p_right - p_left)
        mark = p6_stop_marker(start_pt)
        card_border = p6_card_frame(p6_preview)
        self.remove_foreground_mobject(computed)
        bg = fade_swap_pic(
            self, p5, "p6",
            out_anims=(
                FadeOut(first_label), FadeOut(second_label),
                FadeOut(first), FadeOut(second), FadeOut(axis), FadeOut(computed),
            ),
            in_anims=(FadeIn(ends), FadeIn(schematic)),
            out_time=0.35,
            in_time=0.45,
        )
        self.add_foreground_mobject(schematic)

        self.at("recorded stated preferences")
        self.play(FadeIn(mark), FadeIn(paper_label), run_time=0.48)
        self.play(mark.animate.shift(stop_pt - start_pt), run_time=0.88, rate_func=smooth)

        self.at("real hallway spacing")
        self.play(Create(card_border), run_time=0.95)

        self.at("each average", lead=0.35)
        first[0].set_fill(GOLD, 0.78)
        second[0].set_fill(GOLD, 0.78)
        self.remove_foreground_mobject(schematic)
        bg = fade_swap_pic(
            self, bg, "p5",
            out_anims=(
                FadeOut(mark), FadeOut(card_border), FadeOut(ends),
                FadeOut(paper_label), FadeOut(schematic),
            ),
            in_anims=(
                FadeIn(axis), FadeIn(first), FadeIn(second),
                FadeIn(surveyed), FadeIn(computed),
            ),
            out_time=0.32,
            in_time=0.45,
        )
        self.add_foreground_mobject(computed)

        self.at("preferences marked")
        self.play(
            LaggedStart(FadeIn(first_label), FadeIn(second_label), lag_ratio=0.32),
            first[0].animate(rate_func=there_and_back).set_fill(GOLD, 1.0),
            second[0].animate(rate_func=there_and_back).set_fill(GOLD, 1.0),
            run_time=1.15,
        )

        self.at("people surveyed")
        self.play(
            first_label[0].animate(rate_func=there_and_back).set_stroke(width=5.5),
            second_label[0].animate(rate_func=there_and_back).set_stroke(width=5.5),
            run_time=1.00,
        )
        self.finish()


class S10FairTest(SpokenScene):
    def construct(self):
        self.camera.background_color = base_bg()
        bg = load_pic("p5")
        axis = survey_ruler(bg)
        old = VGroup(
            axis,
            average_marker(axis, ARGENTINA_CM),
            average_marker(axis, SAUDI_ARABIA_CM),
            title("Surveyed groups", size=38, y=3.30, x=0.85),
            marker_label(axis, ARGENTINA_CM, "Argentina: 76.5 cm", -0.44),
            marker_label(axis, SAUDI_ARABIA_CM, "Saudi Arabia: 126.9 cm", 0.36),
        )
        computed, schematic = tag("computed"), tag("schematic")
        p7_preview = load_pic("p7")
        headers, xs = station_headers(p7_preview)
        dividers = p7_divider_highlights(p7_preview)
        block_boxes = p7_block_highlights(p7_preview)
        fair = title("A fair test", size=36, y=3.40)
        timers = VGroup(*[chip("2 min", TEXT, 30).move_to(point(x, -2.52)) for x in xs]).set_z_index(9)
        g1_talk = talk_arcs(xs[0])
        g2_talk = talk_arcs(xs[1])
        check = check_loop(xs[1])
        errors = error_fields(xs)
        restatement = restatement_badge(xs[1])
        self.add(bg, old)
        self.add_foreground_mobject(computed)

        # Bring in the two desk stations right as narration opens with a brisk swap and zero blank frame.
        self.at("a fair test", lead=0.35)
        self.remove_foreground_mobject(computed)
        p7 = load_pic("p7").set_z_index(-4)
        self.play(
            FadeOut(old), FadeOut(computed),
            FadeIn(p7), FadeIn(schematic),
            run_time=0.14,
        )
        self.remove(bg, old, computed)
        p7.set_z_index(-5)
        self.bring_to_back(p7)
        self.add_foreground_mobject(schematic)
        bg = p7
        self.play(FadeIn(fair), FadeIn(headers), run_time=0.60)

        self.at("across a divider", lead=0.40)
        self.play(Create(dividers), run_time=0.95)

        self.at("separate pairs", lead=0.10)
        self.play(
            headers[0][1].animate(rate_func=there_and_back).set_stroke(TEXT, width=5.0),
            headers[1][1].animate(rate_func=there_and_back).set_stroke(TEXT, width=5.0),
            run_time=0.72,
        )

        self.at("six block shapes", lead=0.12)
        self.play(
            Create(block_boxes[0]),
            Create(block_boxes[1]),
            Create(block_boxes[2]),
            Create(block_boxes[3]),
            run_time=0.90,
        )

        self.at("ask questions", lead=0.05)
        self.play(
            Create(g1_talk[0]), Create(g1_talk[1]),
            Create(g2_talk[0]), Create(g2_talk[1]),
            run_time=1.00,
        )

        self.at("match")
        self.play(
            *[b.animate(rate_func=there_and_back).set_stroke(GOLD, width=5.5) for b in block_boxes],
            run_time=1.05,
        )
        self.play(FadeOut(dividers), *[FadeOut(b) for b in block_boxes], run_time=0.42)

        self.at("two minute limit")
        self.play(FadeIn(timers), run_time=0.85)

        self.at("only one group")
        self.play(FadeOut(timers), FadeOut(g2_talk[0]), FadeOut(g2_talk[1]), run_time=0.60)

        self.at("restate directions")
        self.play(Create(check[0]), FadeIn(restatement), run_time=1.05)

        self.at("check they understood")
        self.play(Create(check[1][0]), FadeIn(check[1][1]), FadeIn(check[1][2]), run_time=0.95)

        self.at("fewer errors")
        self.play(FadeIn(errors), run_time=1.25)
        self.finish()


class S11ReturnAndHandoff(SpokenScene):
    def construct(self):
        self.camera.background_color = base_bg()
        bg = load_pic("p7")
        headers, xs = station_headers(bg)
        fair = title("A fair test", size=36, y=3.40)
        talking = talk_arcs(xs[0])
        checking = check_loop(xs[1])
        errors = error_fields(xs)
        restatement = restatement_badge(xs[1])
        prior_ui = VGroup(fair, headers, talking, checking, errors, restatement)
        scope = tag("schematic")

        p3_ref = load_pic("p3")
        track = floor_track(p3_ref, "p3")
        ra = boundary_for(p3_ref, "p3", "student")
        rb = boundary_for(p3_ref, "p3", "friend")
        shield = refusal_arc(p3_ref, "p3")
        check = check_arc()
        frame, grid, heads, entries = table_preview()
        self.add(bg, prior_ui)
        self.add_foreground_mobject(scope)

        self.at("calm refusal")
        self.play(FadeOut(prior_ui), run_time=0.40)
        bg = swap_pose(
            self, bg, "p3",
            extra=(FadeIn(track), FadeIn(ra), FadeIn(rb)),
            run_time=0.60,
            swap_rt=0.12,
        )
        self.play(DrawBorderThenFill(shield), run_time=0.85)

        self.at("direct checking")
        p1_ref = load_pic("p1")
        self.play(FadeOut(shield), run_time=0.30)
        bg = swap_pose(
            self, bg, "p1",
            swap_extra=(
                Transform(ra, boundary_for(p1_ref, "p1", "student")),
                Transform(rb, boundary_for(p1_ref, "p1", "friend")),
            ),
            extra=(Create(check),),
            run_time=0.95,
            swap_rt=0.10,
        )

        self.at("how widely", lead=0.25)
        self.play(
            Transform(ra, boundary_for(bg, "p1", "student", width=RING_W_WIDE, height=RING_H_WIDE, opacity=0.22)),
            Transform(rb, boundary_for(bg, "p1", "friend", width=RING_W_NARROW, height=RING_H_NARROW, opacity=0.22)),
            run_time=1.05,
        )

        self.at("next")
        self.play(
            FadeOut(bg), FadeOut(track), FadeOut(ra), FadeOut(rb),
            FadeOut(check),
            FadeIn(frame), Create(grid),
            run_time=1.00,
        )

        self.at("compare space", lead=-0.25)
        self.play(LaggedStart(*[FadeIn(h) for h in heads], lag_ratio=0.28), run_time=1.15)

        self.at("people you know", lead=-0.10)
        self.play(LaggedStart(*[FadeIn(row) for row in entries], lag_ratio=0.28), run_time=1.35)

        self.at("then plan your")
        self.play(frame.animate(rate_func=there_and_back).set_stroke(TEAL, width=4.5), run_time=1.00)
        self.finish()


class S12End(EndCard):
    LINE = "Comfortable limits vary widely, so hold boundaries calmly and check directly."
