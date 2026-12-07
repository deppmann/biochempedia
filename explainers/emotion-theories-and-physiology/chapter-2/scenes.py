"""Emotion Networks and Social Context.

Color map: TEXT white for events, context, and gaze; GOLD for bodily arousal;
TEAL for appraisal; VIOLET for felt emotion; CORAL for outward expression.
Finished house-style illustrations carry all figures and settings, with minimal
vector overlays animated on top.
"""
import json
import sys
from pathlib import Path

# head_overlays lives in explainers/_pipeline (render.py runs with PYTHONPATH=_pipeline)
from head_overlays import brain_shape, body_brain_path

from bp_parts import *

CORAL = RED
VIOLET = "#A888E0"
PARA_BLUE = "#82C8F0"
SLATE = "#29303C"
INK = "#1B222D"
PANEL_STROKE = "#556378"
STEP_FILL = "#2E3A4C"

_HERE = Path(__file__).resolve().parent
IMG_DIR = _HERE / "img"
L = json.load(open(_HERE / "redo" / "landmarks.json"))

# Calm push-in transform for the p3 anatomical side profile (head & upper chest).
P3_ZOOM = 1.18
P3_ZOOM_PIVOT = np.array([-5.8, 3.85, 0.0])

# Shared push-in zoom for p5 across s00_wide_eyes -> s01_title.
P5_TITLE_ZOOM = 1.12

# Anatomical left-chest / upper-chest anchor points clear of raised hands and gift box.
P1_HEART_PX = (802, 524)
P1_HEART_SCALE = 0.74
P1_CHEST_GLOW_PX = (786, 526)
P5_HEART_PX = (1212, 508)
P5_HEART_SCALE = 0.80
P8_CHEST_PX = (332, 608)

# Verified eye centers on p1 and p5 so eye highlights and gaze edits align directly on both eyes.
P1_EYE_RIGHT_PX = (718, 289)
P1_EYE_LEFT_PX = (792, 300)
P5_EYE_RIGHT_PX = (1088, 216)
P5_EYE_LEFT_PX = (1182, 230)

# Classmate gaze arrow origin cleanly outside the front edge of her face, nose, and cheek.
CM_GAZE_ORIGIN_PX = (292, 368)

# Corrected anatomical landmarks on p3 (ear opening, deep midline hypothalamus, spinal cord path).
P3_EAR_CANAL_PX = (354, 236)
P3_HYPO_PX = (388, 166)
L_P3_BODY = dict(L["p3"])
L_P3_BODY.update({
    "ear": [390, 212],
    "neck_midline_top": [400, 286],
    "neck_midline_bottom": [386, 362],
    "sternum_top": [390, 465],
})

# Anchoring transform for p2's relaxed student so standing position and scale match p1.
P2_ALIGN_PIVOT = (0.382, 0.619)
P2_ALIGN_SCALE = 0.955
P2_ALIGN_DU = 0.041
P2_ALIGN_DV = 0.020

_CORRIDOR_EXTEND_NAMES = {"p1", "p2", "p4"}
_P6_CARDS = ("fear", "surprise", "happy")
_PROCESSED_PIC_CACHE = {}

config.background_color = SLATE


def p(x, y):
    return np.array([float(x), float(y), 0.0])


def _extend_corridor_array(arr):
    """Extend the clipped stairwell/corridor artwork past the ~72% vertical seam to fill 16:9."""
    arr = arr.copy()
    H, W = arr.shape[:2]
    bg_rgb = arr[int(0.05 * H), int(0.95 * W), :3].astype(np.float32)
    dist = np.linalg.norm(arr[:, :, :3].astype(np.float32) - bg_rgb, axis=-1)

    x_lo, x_hi = int(0.66 * W), int(0.80 * W)
    floor_dist = dist[int(0.90 * H):, x_lo:x_hi].mean(axis=0)
    cand = np.where(floor_dist > 18.0)[0]
    if len(cand) == 0:
        return arr
    seam_x = x_lo + int(cand[-1]) + 1
    if seam_x >= W - 8:
        return arr

    # Find a clean dark-wall column between balusters just left of the seam.
    gx0 = max(0, seam_x - int(0.035 * W))
    gx1 = max(gx0 + 1, seam_x - 3)
    mid_band = dist[int(0.45 * H):int(0.54 * H), gx0:gx1].mean(axis=0)
    x_gap = gx0 + int(np.argmin(mid_band))

    r_lo, r_hi = int(0.24 * H), int(0.50 * H)
    rail_rows = np.where(dist[r_lo:r_hi, x_gap] > 14.0)[0]
    if len(rail_rows) < 2:
        return arr
    y_rail_top_gap = r_lo + int(rail_rows[0])
    y_rail_bot_gap = y_rail_top_gap
    max_rail_bot = min(H - 1, y_rail_top_gap + int(0.06 * H))
    while y_rail_bot_gap < max_rail_bot and dist[y_rail_bot_gap + 1, x_gap] > 10.0:
        y_rail_bot_gap += 1
    rail_h = max(4, y_rail_bot_gap - y_rail_top_gap + 1)
    rail_slice = arr[y_rail_top_gap:y_rail_bot_gap + 1, x_gap].copy()

    x_seam_ref = max(0, seam_x - 3)
    seam_rail_rows = np.where(dist[r_lo:r_hi, x_seam_ref] > 14.0)[0]
    y_rail_top_seam = r_lo + int(seam_rail_rows[0]) if len(seam_rail_rows) else y_rail_top_gap

    # Locate the top of the stairs at the seam column.
    stair_search_lo = min(H - 2, y_rail_top_seam + rail_h + int(0.04 * H))
    stair_search_hi = int(0.75 * H)
    if dist[int(0.45 * H):int(0.54 * H), x_seam_ref].mean() < 12.0:
        st_rows = np.where(dist[stair_search_lo:stair_search_hi, x_seam_ref] > 14.0)[0]
        y_stair_top = stair_search_lo + int(st_rows[0]) if len(st_rows) else int(0.565 * H)
    else:
        st_gap_lo = min(H - 2, y_rail_bot_gap + int(0.04 * H))
        st_rows = np.where(dist[st_gap_lo:stair_search_hi, x_gap] > 14.0)[0]
        y_st_gap = st_gap_lo + int(st_rows[0]) if len(st_rows) else int(0.585 * H)
        slope = (y_rail_top_seam - y_rail_top_gap) / max(1.0, float(x_seam_ref - x_gap))
        y_stair_top = int(np.clip(y_st_gap + slope * (x_seam_ref - x_gap), stair_search_lo, stair_search_hi))

    # Measure the rightmost baluster width, shading profile, and horizontal spacing.
    y_mid = int((y_rail_top_seam + rail_h + y_stair_top) // 2)
    scan_lo = max(0, seam_x - int(0.09 * W))
    bal_mask = dist[y_mid, scan_lo:seam_x - 1] > 12.0
    runs = []
    in_run = False
    rs = 0
    for i, val in enumerate(bal_mask):
        if val and not in_run:
            in_run = True
            rs = scan_lo + i
        elif not val and in_run:
            in_run = False
            if (scan_lo + i) - rs >= 2:
                runs.append((rs, scan_lo + i - 1))
    if in_run and (seam_x - 1) - rs >= 2:
        runs.append((rs, seam_x - 2))

    x_start = max(0, seam_x - 2)
    wall_col = arr[:y_stair_top, min(W - 1, seam_x + 12):min(W - 1, seam_x + 12) + 1].copy()
    arr[:y_stair_top, x_start:] = wall_col

    # Continue evenly spaced vertical balusters under the upper-landing handrail.
    if runs:
        bx0, bx1 = runs[-1]
        bal_w = bx1 - bx0 + 1
        bal_prof = arr[y_mid, bx0:bx1 + 1].copy()
        if len(runs) >= 2:
            bal_step = max(bal_w * 3, runs[-1][0] - runs[-2][0])
        else:
            bal_step = max(bal_w * 3, int(0.027 * W))
        by0 = min(H - 1, y_rail_top_seam + rail_h - 2)
        by1 = min(H, y_stair_top + 2)
        bx = bx0 + bal_step
        while bx < W:
            ex = min(W, bx + bal_w)
            arr[by0:by1, bx:ex] = bal_prof[:ex - bx]
            bx += bal_step

    # Continue the handrail cleanly into a horizontal upper-landing rail across the right side.
    ry0 = max(0, y_rail_top_seam)
    ry1 = min(H, ry0 + rail_h)
    arr[ry0:ry1, x_start:] = rail_slice[:ry1 - ry0, None, :]

    # Perspective-continue the landing, steps, and corridor floor cleanly to the right edge.
    col_seam = arr[:, x_seam_ref].astype(np.float32)
    dx = np.arange(W - x_start, dtype=np.float32)[None, :]
    ys = np.arange(y_stair_top, H, dtype=np.float32)[:, None]
    frac = (ys - float(y_stair_top)) / max(1.0, float(H - y_stair_top))
    y_src = np.clip(ys - 0.16 * frac * dx, float(y_stair_top), float(H - 1))
    y0 = np.floor(y_src).astype(np.int32)
    y1 = np.minimum(y0 + 1, H - 1)
    t = (y_src - y0)[..., None]
    patch = (1.0 - t) * col_seam[y0] + t * col_seam[y1]
    arr[y_stair_top:, x_start:] = np.clip(patch, 0, 255).astype(np.uint8)
    return arr


def _make_p1_looking_books_array(p1_ext_arr):
    """Shift the startled student's irises down-right toward the fallen books while keeping shoulders braced."""
    arr = p1_ext_arr.copy()
    H, W = arr.shape[:2]
    rgb = arr[:, :, :3].astype(np.float32)
    iris_rgb = np.array([52.0, 33.0, 24.0], dtype=np.float32)
    pupil_rgb = np.array([20.0, 14.0, 12.0], dtype=np.float32)
    catch_rgb = np.array([248.0, 246.0, 242.0], dtype=np.float32)

    for ex, ey in (P1_EYE_RIGHT_PX, P1_EYE_LEFT_PX):
        x0_roi = max(0, int(ex) - 34)
        x1_roi = min(W, int(ex) + 34)
        y0_roi = max(0, int(ey) - 24)
        y1_roi = min(H, int(ey) + 24)
        sub = rgb[y0_roi:y1_roi, x0_roi:x1_roi].copy()
        sh, sw = sub.shape[:2]
        is_sclera = (sub[:, :, 0] > 188.0) & (sub[:, :, 1] > 178.0) & (sub[:, :, 2] > 168.0)
        ys_s, xs_s = np.where(is_sclera)
        if len(ys_s) < 12:
            continue
        ys0, ys1 = int(ys_s.min()), int(ys_s.max())
        eh = max(10.0, float(ys1 - ys0))
        sclera_rgb = np.median(sub[is_sclera], axis=0)
        luma = 0.299 * sub[:, :, 0] + 0.587 * sub[:, :, 1] + 0.114 * sub[:, :, 2]
        skin_like = ((sub[:, :, 0] - sub[:, :, 2]) > 42.0) & (luma > 92.0)

        eye_open = np.zeros((sh, sw), dtype=bool)
        y_top_cut = int(np.ceil(ys0 + 0.12 * eh))
        y_bot_cut = int(np.floor(ys1 - 0.04 * eh))
        c_left_all = []
        c_right_all = []
        for r in range(max(0, y_top_cut), min(sh, y_bot_cut + 1)):
            cols_s = np.where(is_sclera[r])[0]
            if len(cols_s) < 2:
                continue
            c0 = int(cols_s.min())
            c1 = int(cols_s.max())
            walk = c0
            while walk > 0 and (c0 - walk) < 15 and luma[r, walk - 1] < 140.0 and not skin_like[r, walk - 1]:
                walk -= 1
            if walk < c0:
                c0 = min(c0, walk + 1)
            eye_open[r, c0:c1 + 1] = True
            c_left_all.append(c0)
            c_right_all.append(c1)

        if not c_left_all:
            continue
        eye_x0 = float(min(c_left_all))
        eye_x1 = float(max(c_right_all))
        ew = max(14.0, eye_x1 - eye_x0)

        old_iris = eye_open & (luma < 165.0)
        sub[old_iris] = sclera_rgb

        yy = np.arange(sh, dtype=np.float32)[:, None]
        xx = np.arange(sw, dtype=np.float32)[None, :]
        nx = eye_x0 + 0.74 * ew
        ny = float(ys0) + 0.58 * eh
        r_iris = max(4.4, 0.34 * eh)
        r_pupil = max(2.1, 0.17 * eh)
        dist_i = np.hypot(xx - nx, yy - ny)
        a_iris = np.clip((r_iris - dist_i) / 1.2, 0.0, 1.0) * eye_open.astype(np.float32)
        sub = (1.0 - a_iris[:, :, None]) * sub + a_iris[:, :, None] * iris_rgb[None, None, :]

        a_pupil = np.clip((r_pupil - dist_i) / 1.0, 0.0, 1.0) * eye_open.astype(np.float32)
        sub = (1.0 - a_pupil[:, :, None]) * sub + a_pupil[:, :, None] * pupil_rgb[None, None, :]

        dist_c = np.hypot(xx - (nx - 0.11 * eh), yy - (ny - 0.11 * eh))
        a_catch = np.clip((max(1.3, 0.09 * eh) - dist_c) / 0.9, 0.0, 1.0) * eye_open.astype(np.float32)
        sub = (1.0 - a_catch[:, :, None]) * sub + a_catch[:, :, None] * catch_rgb[None, None, :]
        rgb[y0_roi:y1_roi, x0_roi:x1_roi] = sub

    arr[:, :, :3] = np.clip(rgb, 0, 255).astype(np.uint8)
    return arr


def _build_p2_aligned_and_precrash_arrays(p1_ext_arr, p2_ext_arr):
    """Anchor p2's relaxed student to p1's standing spot, lock classmate/notebook, and make a book-free pre-crash frame."""
    H, W = p1_ext_arr.shape[:2]
    p1_rgb = p1_ext_arr[:, :, :3].astype(np.float32)
    p2_rgb = p2_ext_arr[:, :, :3].astype(np.float32)

    def make_wall_floor_strip(src_rgb, x_ref, x_lo, x_hi):
        wall_rgb = src_rgb[int(0.08 * H), x_ref]
        d_l = np.linalg.norm(src_rgb[int(0.75 * H):, x_ref] - wall_rgb, axis=-1)
        y_fl = int(0.75 * H) + (int(np.where(d_l > 12.0)[0][0]) if np.any(d_l > 12.0) else int(0.085 * H))
        x_r_ref = min(W - 1, x_hi)
        d_r = np.linalg.norm(src_rgb[int(0.75 * H):, x_r_ref] - wall_rgb, axis=-1)
        y_fr = int(0.75 * H) + (int(np.where(d_r > 12.0)[0][0]) if np.any(d_r > 12.0) else y_fl - int(0.014 * H))
        col_l = src_rgb[:, x_ref]
        xs = np.arange(x_lo, x_hi, dtype=np.float32)
        frac = (xs - float(x_ref)) / max(1.0, float(x_r_ref - x_ref))
        ys = np.arange(H, dtype=np.float32)[:, None]
        y_src = np.clip(np.round(ys - float(y_fr - y_fl) * frac[None, :]).astype(np.int32), 0, H - 1)
        return col_l[y_src]

    # 1. Clean corridor background from p1 (student erased, classmate + books + stairwell preserved).
    bg_clean = p1_ext_arr.copy()
    x_ref = int(round(0.218 * W))
    x_er_l = int(round(0.226 * W))
    x_er_mid = int(round(0.495 * W))
    x_er_r = int(round(0.568 * W))
    y_arm_cut = int(round(0.822 * H))
    bg_clean[:, x_er_l:x_er_mid, :3] = np.clip(
        make_wall_floor_strip(p1_rgb, x_ref, x_er_l, x_er_mid), 0, 255
    ).astype(np.uint8)
    bg_clean[:y_arm_cut, x_er_mid:x_er_r, :3] = p1_ext_arr[:y_arm_cut, x_ref:x_ref + 1, :3]

    # 2. Keep p1's classmate body, head outline, and notebook locked; softly blend p2's relaxed smile inside her face.
    fx0, fx1 = int(round(0.105 * W)), int(round(0.162 * W))
    fy0, fy1 = int(round(0.355 * H)), int(round(0.458 * H))
    eye_h = max(8, int(round(0.040 * H)))
    best_dx, best_dy, best_err = 0, 0, 1e18
    ref_eye = p1_rgb[fy0:fy0 + eye_h, fx0:fx1]
    for dy in range(-4, 5):
        for dx in range(-4, 5):
            cand = p2_rgb[fy0 + dy:fy0 + eye_h + dy, fx0 + dx:fx1 + dx]
            err = float(np.abs(cand - ref_eye).mean())
            if err < best_err:
                best_err, best_dx, best_dy = err, dx, dy
    p1_face = p1_rgb[fy0:fy1, fx0:fx1]
    p2_face = p2_rgb[fy0 + best_dy:fy1 + best_dy, fx0 + best_dx:fx1 + best_dx]
    wall_c = p1_rgb[int(0.08 * H), x_ref]
    is_fg_face = np.linalg.norm(p1_face - wall_c, axis=-1) > 18.0
    fh, fw = fy1 - fy0, fx1 - fx0
    yy_f = (np.arange(fh, dtype=np.float32)[:, None] - 0.50 * fh) / max(1.0, 0.44 * fh)
    xx_f = (np.arange(fw, dtype=np.float32)[None, :] - 0.50 * fw) / max(1.0, 0.44 * fw)
    r_f = np.hypot(xx_f, yy_f)
    a_face = np.clip((1.0 - r_f) / 0.35, 0.0, 1.0) * is_fg_face.astype(np.float32)
    blended_face = (1.0 - a_face[:, :, None]) * p1_face + a_face[:, :, None] * p2_face
    bg_clean[fy0:fy1, fx0:fx1, :3] = np.clip(blended_face, 0, 255).astype(np.uint8)

    # 3. Segment p2's relaxed student cleanly from p2's own corridor wall+floor.
    rx0, rx1 = int(round(0.224 * W)), int(round(0.502 * W))
    ry0, ry1 = int(round(0.112 * H)), H
    rh, rw = ry1 - ry0, rx1 - rx0
    p2_clean_strip = make_wall_floor_strip(p2_rgb, x_ref, rx0, rx1)
    dist_roi = np.linalg.norm(p2_rgb[ry0:ry1, rx0:rx1] - p2_clean_strip[ry0:ry1, :], axis=-1)

    step = 4
    d_sub = dist_roi[::step, ::step]
    can_bg = d_sub < 14.0
    hs, ws = can_bg.shape
    outside = np.zeros_like(can_bg, dtype=bool)
    outside[0, :] = can_bg[0, :]
    outside[:, 0] = can_bg[:, 0]
    outside[:, -1] = can_bg[:, -1]
    outside[-1, :] = can_bg[-1, :] & (d_sub[-1, :] < 9.5)
    for _ in range(max(hs, ws) * 2):
        nxt = outside.copy()
        nxt[1:, :] |= outside[:-1, :]
        nxt[:-1, :] |= outside[1:, :]
        nxt[:, 1:] |= outside[:, :-1]
        nxt[:, :-1] |= outside[:, 1:]
        nxt &= can_bg
        if np.array_equal(nxt, outside):
            break
        outside = nxt

    fg_coarse = np.repeat(np.repeat(~outside, step, axis=0), step, axis=1)[:rh, :rw]
    eroded = fg_coarse.copy()
    dilated = fg_coarse.copy()
    for _ in range(3):
        e_n = eroded.copy()
        e_n[1:, :] &= eroded[:-1, :]
        e_n[:-1, :] &= eroded[1:, :]
        e_n[:, 1:] &= eroded[:, :-1]
        e_n[:, :-1] &= eroded[:, 1:]
        eroded = e_n
        d_n = dilated.copy()
        d_n[1:, :] |= dilated[:-1, :]
        d_n[:-1, :] |= dilated[1:, :]
        d_n[:, 1:] |= dilated[:, :-1]
        d_n[:, :-1] |= dilated[:, 1:]
        dilated = d_n

    alpha_roi = np.where(eroded, 1.0, 0.0).astype(np.float32)
    band = dilated & ~eroded
    alpha_roi[band] = np.clip((dist_roi[band] - 8.5) / 10.5, 0.0, 1.0)

    # Gently open p2's crew neckline by ~18 px into a scoop neck matching p1 (only on orange shirt pixels).
    p2_mod = p2_rgb.copy()
    neck_skin = np.median(
        p2_mod[int(0.422 * H):int(0.444 * H), int(0.382 * W):int(0.402 * W)], axis=(0, 1)
    )
    nx0, nx1 = int(round(0.368 * W)), int(round(0.416 * W))
    ny0, ny1 = int(round(0.448 * H)), int(round(0.494 * H))
    sub_n = p2_mod[ny0:ny1, nx0:nx1]
    is_orange = (sub_n[:, :, 0] > 155.0) & ((sub_n[:, :, 0] - sub_n[:, :, 1]) > 40.0)
    us_n = (np.arange(nx0, nx1, dtype=np.float32) / float(W))[None, :]
    vs_n = (np.arange(ny0, ny1, dtype=np.float32) / float(H))[:, None]
    t_n = np.clip((us_n - 0.368) / (0.416 - 0.368), 0.0, 1.0)
    v_scoop = 0.452 + 0.024 * np.sin(np.pi * t_n)
    a_skin = np.clip((v_scoop - vs_n) * float(H) / 1.5, 0.0, 1.0) * is_orange.astype(np.float32)
    sub_n = (1.0 - a_skin[:, :, None]) * sub_n + a_skin[:, :, None] * neck_skin[None, None, :]
    seam_rgb = np.array([150.0, 68.0, 28.0], dtype=np.float32)
    a_seam = np.clip((1.6 - np.abs((vs_n - v_scoop) * float(H))) / 1.2, 0.0, 1.0) * is_orange.astype(np.float32)
    sub_n = (1.0 - a_seam[:, :, None]) * sub_n + a_seam[:, :, None] * seam_rgb[None, None, :]
    p2_mod[ny0:ny1, nx0:nx1] = sub_n

    full_alpha = np.zeros((H, W), dtype=np.float32)
    full_alpha[ry0:ry1, rx0:rx1] = alpha_roi

    # 4. Bilinearly warp p2's student (scale + shift) to match p1's anchored position and proportions.
    u_piv, v_piv = P2_ALIGN_PIVOT
    s = P2_ALIGN_SCALE
    du, dv = P2_ALIGN_DU, P2_ALIGN_DV
    dx0 = max(0, int(np.floor((u_piv + s * (0.220 - u_piv) + du) * W)))
    dx1 = min(W, int(np.ceil((u_piv + s * (0.506 - u_piv) + du) * W)))
    dy0 = max(0, int(np.floor((v_piv + s * (0.108 - v_piv) + dv) * H)))
    dy1 = H

    u_dst = np.arange(dx0, dx1, dtype=np.float32) / float(W)
    v_dst = np.arange(dy0, dy1, dtype=np.float32) / float(H)
    u_src = u_piv + (u_dst - u_piv - du) / s
    v_src = v_piv + (v_dst - v_piv - dv) / s
    in_bounds = (
        (u_src[None, :] >= 0.0) & (u_src[None, :] <= 1.0)
        & (v_src[:, None] >= 0.0) & (v_src[:, None] <= 1.0)
    )
    fx = np.clip(u_src * float(W - 1), 0.0, float(W - 1))
    fy = np.clip(v_src * float(H - 1), 0.0, float(H - 1))
    x0 = np.floor(fx).astype(np.int32)
    x1 = np.minimum(x0 + 1, W - 1)
    y0 = np.floor(fy).astype(np.int32)
    y1 = np.minimum(y0 + 1, H - 1)
    wx = (fx - x0)[None, :]
    wy = (fy - y0)[:, None]

    def bilerp(img):
        p00 = img[y0[:, None], x0[None, :]]
        p01 = img[y0[:, None], x1[None, :]]
        p10 = img[y1[:, None], x0[None, :]]
        p11 = img[y1[:, None], x1[None, :]]
        if img.ndim == 3:
            return (1.0 - wy[:, :, None]) * ((1.0 - wx[:, :, None]) * p00 + wx[:, :, None] * p01) + wy[:, :, None] * ((1.0 - wx[:, :, None]) * p10 + wx[:, :, None] * p11)
        return (1.0 - wy) * ((1.0 - wx) * p00 + wx * p01) + wy * ((1.0 - wx) * p10 + wx * p11)

    samp_rgb = bilerp(p2_mod)
    samp_a = np.where(in_bounds, bilerp(full_alpha), 0.0)

    # 5. Composite onto bg_clean (with fallen books) -> aligned p2.
    p2_aligned = bg_clean.copy()
    dst_patch = p2_aligned[dy0:dy1, dx0:dx1, :3].astype(np.float32)
    comp = (1.0 - samp_a[:, :, None]) * dst_patch + samp_a[:, :, None] * samp_rgb
    p2_aligned[dy0:dy1, dx0:dx1, :3] = np.clip(comp, 0, 255).astype(np.uint8)

    # 6. Build book-free corridor background for neutral pre-crash opening (s00_wide_eyes).
    bg_precrash = bg_clean.copy()
    bx0, bx1 = int(round(0.492 * W)), int(round(0.710 * W))
    by0, by1 = int(round(0.818 * H)), min(H, int(round(0.996 * H)))
    b_sub = bg_precrash[by0:by1, bx0:bx1, :3].astype(np.float32)
    is_book = (b_sub[:, :, 0] > 128.0) & (b_sub[:, :, 0] >= b_sub[:, :, 2] - 6.0)
    mask_b = is_book.copy()
    for _ in range(6):
        m_n = mask_b.copy()
        m_n[1:, :] |= mask_b[:-1, :]
        m_n[:-1, :] |= mask_b[1:, :]
        m_n[:, 1:] |= mask_b[:, :-1]
        m_n[:, :-1] |= mask_b[:, 1:]
        mask_b = m_n
    floor_ref_lo, floor_ref_hi = int(round(0.32 * W)), int(round(0.46 * W))
    for r in range(by1 - by0):
        row_mask = mask_b[r]
        if not np.any(row_mask):
            continue
        clean_cols = (~row_mask) & (b_sub[r, :, 0] < 126.0) & ((b_sub[r, :, 2] - b_sub[r, :, 0]) >= 6.0)
        if np.sum(clean_cols) >= 12:
            fill_rgb = np.median(b_sub[r, clean_cols], axis=0)
        else:
            fill_rgb = np.median(bg_precrash[by0 + r, floor_ref_lo:floor_ref_hi, :3].astype(np.float32), axis=0)
        b_sub[r, row_mask] = fill_rgb
    bg_precrash[by0:by1, bx0:bx1, :3] = np.clip(b_sub, 0, 255).astype(np.uint8)

    p2_precrash = bg_precrash.copy()
    dst_pre = p2_precrash[dy0:dy1, dx0:dx1, :3].astype(np.float32)
    comp_pre = (1.0 - samp_a[:, :, None]) * dst_pre + samp_a[:, :, None] * samp_rgb
    p2_precrash[dy0:dy1, dx0:dx1, :3] = np.clip(comp_pre, 0, 255).astype(np.uint8)

    return p2_aligned, p2_precrash


def _make_p3_thoughtful_array(arr):
    """Adjust p3's startled side-profile face to a calm, mildly furrowed thoughtful expression."""
    arr = arr.copy()
    H, W = arr.shape[:2]
    rgb = arr[:, :, :3].astype(np.float32)
    bg_rgb = rgb[int(0.05 * H), int(0.90 * W)]
    dist_bg = np.linalg.norm(rgb - bg_rgb, axis=-1)

    forehead_skin = np.median(
        rgb[int(0.165 * H):int(0.174 * H), int(0.278 * W):int(0.292 * W)], axis=(0, 1)
    )
    cheek_skin = np.median(
        rgb[int(0.264 * H):int(0.296 * H), int(0.272 * W):int(0.289 * W)], axis=(0, 1)
    )
    line_rgb = np.array([48.0, 30.0, 22.0], dtype=np.float32)
    brow_rgb = np.array([44.0, 29.0, 22.0], dtype=np.float32)
    lip_rgb = cheek_skin * np.array([0.86, 0.68, 0.62], dtype=np.float32)

    # 1. Eyebrow: remove the high startled arch and paint a lower, gently furrowed thoughtful brow.
    bx0, bx1 = int(0.270 * W), int(0.308 * W)
    by0, by1 = int(0.132 * H), int(0.175 * H)
    sub_b = rgb[by0:by1, bx0:bx1]
    sub_dbg = dist_bg[by0:by1, bx0:bx1]
    luma_b = 0.299 * sub_b[:, :, 0] + 0.587 * sub_b[:, :, 1] + 0.114 * sub_b[:, :, 2]
    skin_luma_f = float(0.299 * forehead_skin[0] + 0.587 * forehead_skin[1] + 0.114 * forehead_skin[2])
    is_brow = (sub_dbg > 18.0) & (luma_b < skin_luma_f - 24.0) & (sub_b[:, :, 0] >= sub_b[:, :, 2] - 4.0)
    is_brow_pad = is_brow.copy()
    is_brow_pad[1:, :] |= is_brow[:-1, :]
    is_brow_pad[:-1, :] |= is_brow[1:, :]
    is_brow_pad[:, 1:] |= is_brow[:, :-1]
    is_brow_pad[:, :-1] |= is_brow[:, 1:]
    is_brow_pad &= (sub_dbg > 18.0) & (sub_b[:, :, 0] >= sub_b[:, :, 2] - 8.0)
    sub_b[is_brow_pad] = forehead_skin

    xs_b = np.arange(bx0, bx1, dtype=np.float32)[None, :]
    ys_b = np.arange(by0, by1, dtype=np.float32)[:, None]
    u_b = xs_b / float(W)
    t_b = (u_b - 0.273) / max(1e-4, (0.303 - 0.273))
    in_span = (t_b >= 0.0) & (t_b <= 1.0)
    t_clip = np.clip(t_b, 0.0, 1.0)
    y_brow_c = (0.159 + 0.006 * t_clip - 0.005 * np.sin(np.pi * t_clip)) * float(H)
    hw_b = (0.0042 + 0.0028 * np.sin(np.pi * t_clip)) * float(H)
    end_taper = np.clip(np.minimum(t_b / 0.10, (1.0 - t_b) / 0.10), 0.0, 1.0)
    a_brow = np.clip((hw_b - np.abs(ys_b - y_brow_c)) / 1.4, 0.0, 1.0) * end_taper
    a_brow = np.where(in_span & (sub_dbg > 18.0), a_brow, 0.0)
    sub_b[:, :, :] = (1.0 - a_brow[:, :, None]) * sub_b + a_brow[:, :, None] * brow_rgb[None, None, :]
    rgb[by0:by1, bx0:bx1] = sub_b

    # 2. Eye: gently lower the upper eyelid so the wide-eyed stare becomes a calm, thoughtful gaze.
    ex0, ex1 = int(0.276 * W), int(0.306 * W)
    ey0, ey1 = int(0.172 * H), int(0.224 * H)
    sub_e = rgb[ey0:ey1, ex0:ex1]
    is_sclera = (sub_e[:, :, 0] > 190.0) & (sub_e[:, :, 1] > 180.0) & (sub_e[:, :, 2] > 170.0)
    ys_s, xs_s = np.where(is_sclera)
    if len(ys_s) >= 8:
        y_s0 = ey0 + int(ys_s.min())
        y_s1 = ey0 + int(ys_s.max())
        x_el = max(ex0, ex0 + int(xs_s.min()) - int(0.003 * W))
        x_er = min(ex1 - 1, ex0 + int(xs_s.max()) + int(0.005 * W))
        eye_h = max(8.0, float(y_s1 - y_s0))
        lid_skin = np.median(
            rgb[y_s0:max(y_s0 + 2, y_s1), max(0, x_el - 8):max(1, x_el - 2)], axis=(0, 1)
        )
        px0 = max(ex0, x_el - 4)
        px1 = min(ex1, x_er + 4)
        py0 = max(ey0, y_s0 - int(0.013 * H))
        py1 = min(ey1, y_s1 + 2)
        patch_e = rgb[py0:py1, px0:px1]
        patch_dbg = dist_bg[py0:py1, px0:px1]
        xs_e = np.arange(px0, px1, dtype=np.float32)[None, :]
        ys_e = np.arange(py0, py1, dtype=np.float32)[:, None]
        t_e = np.clip((xs_e - float(x_el)) / max(1.0, float(x_er - x_el)), 0.0, 1.0)
        y_lid = float(y_s0) + eye_h * (0.37 - 0.09 * np.sin(np.pi * t_e) + 0.04 * (1.0 - t_e))
        in_x = (xs_e >= float(x_el - 3)) & (xs_e <= float(x_er + 3))
        a_lid = np.clip((y_lid - ys_e + 0.8) / 1.4, 0.0, 1.0) * np.where(in_x & (patch_dbg > 16.0), 1.0, 0.0)
        patch_e = (1.0 - a_lid[:, :, None]) * patch_e + a_lid[:, :, None] * lid_skin[None, None, :]

        lash_hw = max(1.3, 0.0024 * H)
        a_lash = np.clip((lash_hw - np.abs(ys_e - y_lid)) / 1.1, 0.0, 1.0) * np.where(
            (xs_e >= float(x_el - 1)) & (xs_e <= float(x_er + 2)) & (patch_dbg > 16.0), 1.0, 0.0
        )
        patch_e = (1.0 - a_lash[:, :, None]) * patch_e + a_lash[:, :, None] * line_rgb[None, None, :]

        y_crease = y_lid - 0.0085 * H - 0.002 * H * np.sin(np.pi * t_e)
        a_crease = 0.34 * np.clip((1.0 - np.abs(ys_e - y_crease)) / 1.0, 0.0, 1.0) * np.where(
            (xs_e >= float(x_el + 1)) & (xs_e <= float(x_er - 1)) & (patch_dbg > 16.0), 1.0, 0.0
        )
        patch_e = (1.0 - a_crease[:, :, None]) * patch_e + a_crease[:, :, None] * line_rgb[None, None, :]
        rgb[py0:py1, px0:px1] = patch_e

    # 3. Mouth: close the startled open gasp into a composed neutral/thoughtful closed mouth.
    mx0, mx1 = int(0.292 * W), int(0.326 * W)
    my0, my1 = int(0.270 * H), int(0.328 * H)
    sub_m = rgb[my0:my1, mx0:mx1]
    sub_mdbg = dist_bg[my0:my1, mx0:mx1]
    mh, mw = sub_m.shape[:2]

    x_edge = np.full(mh, mw - 1, dtype=np.float32)
    for r in range(mh):
        fg_cols = np.where(sub_mdbg[r] > 16.0)[0]
        x_edge[r] = float(fg_cols[-1]) if len(fg_cols) else 0.0

    luma_m = 0.299 * sub_m[:, :, 0] + 0.587 * sub_m[:, :, 1] + 0.114 * sub_m[:, :, 2]
    cols_grid = np.arange(mw, dtype=np.float32)[None, :]
    inside_face = cols_grid <= (x_edge[:, None] - 1.0)
    open_cav = inside_face & (cols_grid >= int(0.004 * W)) & (
        (luma_m < 112.0)
        | ((sub_m[:, :, 0] > 180.0) & (sub_m[:, :, 1] > 165.0) & (sub_m[:, :, 2] > 155.0))
    )
    ys_o, xs_o = np.where(open_cav)
    if len(ys_o) >= 6:
        r0 = max(3, int(ys_o.min()) - 3)
        r1 = min(mh - 4, int(ys_o.max()) + 4)
        c_left = max(2, int(xs_o.min()) - 3)
    else:
        r0, r1 = int(0.012 * H), int(0.040 * H)
        c_left = int(0.006 * W)

    ra = max(0, r0 - 3)
    rb = min(mh - 1, r1 + 3)
    ea = float(x_edge[ra])
    eb = float(x_edge[rb])
    r_mid = 0.50 * (r0 + r1)
    for r in range(ra, rb + 1):
        f = (r - ra) / max(1.0, float(rb - ra))
        edge_r = (1.0 - f) * ea + f * eb - 0.0018 * W * np.sin(np.pi * f)
        for c in range(c_left - 2, mw):
            if c > edge_r + 1.0:
                sub_m[r, c] = bg_rgb
            elif abs(c - edge_r) <= 1.2:
                w_line = float(np.clip(1.2 - abs(c - edge_r), 0.0, 1.0))
                base_c = cheek_skin if c < edge_r else bg_rgb
                sub_m[r, c] = (1.0 - w_line) * base_c + w_line * line_rgb
            elif c >= c_left - 1:
                lip_w = float(np.clip((c - (edge_r - 0.011 * W)) / max(1.0, 0.008 * W), 0.0, 1.0))
                lip_v = float(np.exp(-((r - r_mid) / max(1.0, 0.008 * H)) ** 2))
                mix = 0.45 * lip_w * lip_v
                sub_m[r, c] = (1.0 - mix) * cheek_skin + mix * lip_rgb

    rows_m = np.arange(mh, dtype=np.float32)[:, None]
    cols_m = np.arange(mw, dtype=np.float32)[None, :]
    edge_mid = 0.5 * (ea + eb) - 0.0018 * W
    t_m = np.clip((cols_m - float(c_left)) / max(1.0, edge_mid - float(c_left)), 0.0, 1.0)
    y_mouth = r_mid + 0.0012 * H * (1.0 - t_m)
    in_m = (cols_m >= float(c_left - 1)) & (cols_m <= edge_mid - 0.5)
    a_m = np.clip((max(1.1, 0.0017 * H) - np.abs(rows_m - y_mouth)) / 1.0, 0.0, 1.0) * np.where(in_m, 1.0, 0.0)
    sub_m = (1.0 - a_m[:, :, None]) * sub_m + a_m[:, :, None] * line_rgb[None, None, :]

    y_shad = r_mid + 0.0095 * H
    a_shad = 0.25 * np.clip((1.0 - np.abs(rows_m - y_shad)) / 1.0, 0.0, 1.0) * np.where(
        (cols_m >= float(c_left + 3)) & (cols_m <= edge_mid - 2.5), 1.0, 0.0
    )
    sub_m = (1.0 - a_shad[:, :, None]) * sub_m + a_shad[:, :, None] * line_rgb[None, None, :]

    rgb[my0:my1, mx0:mx1] = sub_m
    arr[:, :, :3] = np.clip(rgb, 0, 255).astype(np.uint8)
    return arr


def _split_p4_walk_arrays(p4_ext_arr, p1_ext_arr):
    """Separate p4 into (corridor+student background without classmate, RGBA classmate sprite)."""
    bg = p4_ext_arr.copy()
    H, W = bg.shape[:2]
    src = p4_ext_arr[:, :, :3].astype(np.float32)

    x_l = int(round(0.376 * W))
    x_st = int(round(0.574 * W))
    x_r = int(round(0.688 * W))

    bg_slate = src[int(0.05 * H), int(0.05 * W)]
    d_l = np.linalg.norm(src[int(0.75 * H):, x_l] - bg_slate, axis=-1)
    y_fl = int(0.75 * H) + (int(np.where(d_l > 12.0)[0][0]) if np.any(d_l > 12.0) else int(0.08 * H))
    y_fr = int(round(0.840 * H))

    col_l = src[:, x_l]
    xs_left = np.arange(x_l, x_r, dtype=np.float32)
    frac_l = (xs_left - float(x_l)) / max(1.0, float(x_r - x_l))
    ys_all = np.arange(H, dtype=np.float32)[:, None]
    dy_l = float(y_fr - y_fl) * frac_l[None, :]
    y_src_l = np.clip(np.round(ys_all - dy_l).astype(np.int32), 0, H - 1)
    floor_wall_patch = col_l[y_src_l]
    bg[:, x_l:x_r, :3] = np.clip(floor_wall_patch, 0, 255).astype(np.uint8)

    if p1_ext_arr.shape[:2] == (H, W):
        p1_rgb = p1_ext_arr[:, :, :3].astype(np.float32)
        ref_y0, ref_y1 = int(0.42 * H), int(0.56 * H)
        ref_x0, ref_x1 = int(0.65 * W), int(0.71 * W)
        gain = (src[ref_y0:ref_y1, ref_x0:ref_x1].mean(axis=(0, 1)) + 1.0) / (
            p1_rgb[ref_y0:ref_y1, ref_x0:ref_x1].mean(axis=(0, 1)) + 1.0
        )
        y_stair_bot = int(round(0.836 * H))
        stairs_patch = np.clip(p1_rgb[:y_stair_bot, x_st:x_r] * gain[None, None, :], 0, 255).astype(np.uint8)
        bg[:y_stair_bot, x_st:x_r, :3] = stairs_patch

    rx0, rx1 = int(round(0.388 * W)), int(round(0.680 * W))
    ry0, ry1 = int(round(0.260 * H)), H
    rh, rw = ry1 - ry0, rx1 - rx0
    dist_roi = np.linalg.norm(src[ry0:ry1, rx0:rx1] - bg[ry0:ry1, rx0:rx1, :3].astype(np.float32), axis=-1)

    step = 4
    d_sub = dist_roi[::step, ::step]
    can_bg = d_sub < 14.0
    hs, ws = can_bg.shape
    outside = np.zeros_like(can_bg, dtype=bool)
    outside[0, :] = can_bg[0, :]
    outside[:, 0] = can_bg[:, 0]
    outside[:, -1] = can_bg[:, -1]
    u_sub = (rx0 + np.arange(ws) * step) / float(W)
    bot_seed = (u_sub < 0.415) | (u_sub > 0.595) | (d_sub[-1, :] < 9.5)
    outside[-1, :] = can_bg[-1, :] & bot_seed

    for _ in range(max(hs, ws) * 2):
        nxt = outside.copy()
        nxt[1:, :] |= outside[:-1, :]
        nxt[:-1, :] |= outside[1:, :]
        nxt[:, 1:] |= outside[:, :-1]
        nxt[:, :-1] |= outside[:, 1:]
        nxt &= can_bg
        if np.array_equal(nxt, outside):
            break
        outside = nxt

    fg_coarse = np.repeat(np.repeat(~outside, step, axis=0), step, axis=1)[:rh, :rw]
    eroded = fg_coarse.copy()
    dilated = fg_coarse.copy()
    for _ in range(4):
        e_next = eroded.copy()
        e_next[1:, :] &= eroded[:-1, :]
        e_next[:-1, :] &= eroded[1:, :]
        e_next[:, 1:] &= eroded[:, :-1]
        e_next[:, :-1] &= eroded[:, 1:]
        eroded = e_next

        d_next = dilated.copy()
        d_next[1:, :] |= dilated[:-1, :]
        d_next[:-1, :] |= dilated[1:, :]
        d_next[:, 1:] |= dilated[:, :-1]
        d_next[:, :-1] |= dilated[:, 1:]
        dilated = d_next

    alpha = np.where(eroded, 1.0, 0.0).astype(np.float32)
    band = dilated & ~eroded
    alpha[band] = np.clip((dist_roi[band] - 9.0) / 10.0, 0.0, 1.0)

    classmate_rgba = np.zeros((H, W, 4), dtype=np.uint8)
    classmate_rgba[ry0:ry1, rx0:rx1, :3] = p4_ext_arr[ry0:ry1, rx0:rx1, :3]
    classmate_rgba[ry0:ry1, rx0:rx1, 3] = np.clip(alpha * 255.0, 0, 255).astype(np.uint8)
    return bg, classmate_rgba


def _make_p4_relaxed_array(p4_bg_arr, p2_arr):
    """Ease p4's student IN PLACE: keep exact head height & classmate-directed gaze, lower waving arm, soften brows & mouth."""
    arr = p4_bg_arr.copy()
    H, W = arr.shape[:2]
    H2, W2 = p2_arr.shape[:2]
    rgb = arr[:, :, :3].astype(np.float32)
    wall_rgb = rgb[int(0.45 * H), int(0.365 * W)].copy()

    # 1. Remove the raised waving forearm & hand in the clean dark-slate wall zone.
    wx0, wx1 = int(round(0.289 * W)), int(round(0.358 * W))
    wy0, wy1 = int(round(0.368 * H)), int(round(0.670 * H))
    rgb[wy0:wy1, wx0:wx1] = wall_rgb

    ex0, ex1 = int(round(0.274 * W)), int(round(0.292 * W))
    ey0, ey1 = int(round(0.562 * H)), int(round(0.670 * H))
    sub_el = rgb[ey0:ey1, ex0:ex1]
    is_orange_shirt = (sub_el[:, :, 0] > 160.0) & ((sub_el[:, :, 0] - sub_el[:, :, 1]) > 50.0)
    sub_el[~is_orange_shirt] = wall_rgb
    rgb[ey0:ey1, ex0:ex1] = sub_el

    # 2. Composite p2's relaxed lowered right-side arm directly beneath p4's right orange short sleeve.
    s = 0.84
    u_src_ref, v_src_ref = 0.456, 0.560
    u_dst_ref, v_dst_ref = 0.278, 0.556
    x_dst_lo = max(0, int(np.floor((u_dst_ref + s * (0.440 - u_src_ref)) * W)))
    x_dst_hi = min(W, int(np.ceil((u_dst_ref + s * (0.496 - u_src_ref)) * W)))
    y_dst_lo = max(0, int(np.floor((v_dst_ref + s * (0.555 - v_src_ref)) * H)))
    y_dst_hi = min(H, int(np.ceil((v_dst_ref + s * (0.995 - v_src_ref)) * H)))

    xs_dst = np.arange(x_dst_lo, x_dst_hi, dtype=np.float32)
    ys_dst = np.arange(y_dst_lo, y_dst_hi, dtype=np.float32)
    u_src = u_src_ref + ((xs_dst / float(W)) - u_dst_ref) / s
    v_src = v_src_ref + ((ys_dst / float(H)) - v_dst_ref) / s

    fx = np.clip(u_src * float(W2 - 1), 0.0, float(W2 - 1))
    fy = np.clip(v_src * float(H2 - 1), 0.0, float(H2 - 1))
    x0 = np.floor(fx).astype(np.int32)
    x1 = np.minimum(x0 + 1, W2 - 1)
    y0 = np.floor(fy).astype(np.int32)
    y1 = np.minimum(y0 + 1, H2 - 1)
    wx = (fx - x0)[None, :, None]
    wy = (fy - y0)[:, None, None]

    src_rgb = p2_arr[:, :, :3].astype(np.float32)
    p00 = src_rgb[y0[:, None], x0[None, :]]
    p01 = src_rgb[y0[:, None], x1[None, :]]
    p10 = src_rgb[y1[:, None], x0[None, :]]
    p11 = src_rgb[y1[:, None], x1[None, :]]
    samp = (1.0 - wy) * ((1.0 - wx) * p00 + wx * p01) + wy * ((1.0 - wx) * p10 + wx * p11)

    p2_wall = p2_arr[int(0.05 * H2), int(0.215 * W2), :3].astype(np.float32)
    p2_floor = p2_arr[int(0.92 * H2), int(0.215 * W2), :3].astype(np.float32)
    d_w = np.linalg.norm(samp - p2_wall, axis=-1)
    d_f = np.linalg.norm(samp - p2_floor, axis=-1)
    fg_arm = np.clip((np.minimum(d_w, d_f) - 14.0) / 10.0, 0.0, 1.0)

    u_arm_left = 0.442 + 0.020 * np.clip((v_src[:, None] - 0.560) / 0.440, 0.0, 1.0)
    edge_l = np.clip((u_src[None, :] - u_arm_left) / 0.005, 0.0, 1.0)
    edge_r = np.clip((0.495 - u_src[None, :]) / 0.005, 0.0, 1.0)
    edge_t = np.clip((v_src[:, None] - 0.556) / 0.016, 0.0, 1.0)
    edge_b = np.clip((0.994 - v_src[:, None]) / 0.012, 0.0, 1.0)
    a_arm = fg_arm * edge_l * edge_r * edge_t * edge_b

    dst_patch = rgb[y_dst_lo:y_dst_hi, x_dst_lo:x_dst_hi]
    vs_dst_grid = (ys_dst / float(H))[:, None]
    keep_shirt = (dst_patch[:, :, 0] > 160.0) & ((dst_patch[:, :, 0] - dst_patch[:, :, 1]) > 50.0) & (vs_dst_grid < 0.72)
    keep_braid = (vs_dst_grid < 0.566) & (dst_patch[:, :, 0] < 95.0)
    a_arm = np.where(keep_shirt | keep_braid, 0.0, a_arm)
    rgb[y_dst_lo:y_dst_hi, x_dst_lo:x_dst_hi] = (1.0 - a_arm[:, :, None]) * dst_patch + a_arm[:, :, None] * samp

    # 3. Soften knitted irritated brows & downturned frown right on p4's own face (gaze toward classmate stays intact).
    forehead_skin = np.median(
        rgb[int(0.228 * H):int(0.242 * H), int(0.222 * W):int(0.254 * W)], axis=(0, 1)
    )
    cheek_skin = np.median(
        rgb[int(0.320 * H):int(0.346 * H), int(0.220 * W):int(0.236 * W)], axis=(0, 1)
    )
    skin_luma_f = float(0.299 * forehead_skin[0] + 0.587 * forehead_skin[1] + 0.114 * forehead_skin[2])
    brow_rgb = np.array([44.0, 29.0, 22.0], dtype=np.float32)
    line_rgb = np.array([58.0, 36.0, 26.0], dtype=np.float32)
    lip_rgb = cheek_skin * np.array([0.88, 0.68, 0.62], dtype=np.float32)

    for (u0, u1, v0, v1, p_l, p_m, p_r) in (
        (0.210, 0.244, 0.244, 0.269, (0.213, 0.256), (0.227, 0.248), (0.242, 0.253)),
        (0.250, 0.273, 0.236, 0.260, (0.251, 0.246), (0.262, 0.240), (0.271, 0.245)),
    ):
        bx0, bx1 = int(u0 * W), int(u1 * W)
        by0, by1 = int(v0 * H), int(v1 * H)
        sub = rgb[by0:by1, bx0:bx1]
        luma = 0.299 * sub[:, :, 0] + 0.587 * sub[:, :, 1] + 0.114 * sub[:, :, 2]
        dbg = np.linalg.norm(sub - wall_rgb, axis=-1)
        old_b = (dbg > 18.0) & (luma < skin_luma_f - 24.0)
        old_pad = old_b.copy()
        old_pad[1:, :] |= old_b[:-1, :]
        old_pad[:-1, :] |= old_b[1:, :]
        old_pad[:, 1:] |= old_b[:, :-1]
        old_pad[:, :-1] |= old_b[:, 1:]
        sub[old_pad & (dbg > 18.0)] = forehead_skin

        xs_g = (np.arange(bx0, bx1, dtype=np.float32) / float(W))[None, :]
        ys_g = np.arange(by0, by1, dtype=np.float32)[:, None]
        t = (xs_g - p_l[0]) / max(1e-4, (p_r[0] - p_l[0]))
        t_c = np.clip(t, 0.0, 1.0)
        v_curve = (1.0 - t_c) ** 2 * p_l[1] + 2.0 * (1.0 - t_c) * t_c * p_m[1] + t_c ** 2 * p_r[1]
        hw = (0.0030 + 0.0020 * np.sin(np.pi * t_c)) * float(H)
        taper = np.clip(np.minimum(t / 0.12, (1.0 - t) / 0.12), 0.0, 1.0)
        a_b = np.clip((hw - np.abs(ys_g - v_curve * float(H))) / 1.2, 0.0, 1.0) * taper
        a_b = np.where((t >= 0.0) & (t <= 1.0) & (dbg > 18.0), a_b, 0.0)
        rgb[by0:by1, bx0:bx1] = (1.0 - a_b[:, :, None]) * sub + a_b[:, :, None] * brow_rgb[None, None, :]

    mx0, mx1 = int(0.238 * W), int(0.271 * W)
    my0, my1 = int(0.323 * H), int(0.356 * H)
    sub_m = rgb[my0:my1, mx0:mx1]
    dbg_m = np.linalg.norm(sub_m - wall_rgb, axis=-1)
    luma_m = 0.299 * sub_m[:, :, 0] + 0.587 * sub_m[:, :, 1] + 0.114 * sub_m[:, :, 2]
    cheek_luma = float(0.299 * cheek_skin[0] + 0.587 * cheek_skin[1] + 0.114 * cheek_skin[2])
    is_frown = (dbg_m > 18.0) & (luma_m < cheek_luma - 14.0)
    f_pad = is_frown.copy()
    for _ in range(2):
        fp = f_pad.copy()
        fp[1:, :] |= f_pad[:-1, :]
        fp[:-1, :] |= f_pad[1:, :]
        fp[:, 1:] |= f_pad[:, :-1]
        fp[:, :-1] |= f_pad[:, 1:]
        f_pad = fp & (dbg_m > 18.0)
    sub_m[f_pad] = cheek_skin

    xs_m = (np.arange(mx0, mx1, dtype=np.float32) / float(W))[None, :]
    ys_m = np.arange(my0, my1, dtype=np.float32)[:, None]
    tm = (xs_m - 0.243) / max(1e-4, (0.266 - 0.243))
    tm_c = np.clip(tm, 0.0, 1.0)
    v_smile = (1.0 - tm_c) ** 2 * 0.335 + 2.0 * (1.0 - tm_c) * tm_c * 0.340 + tm_c ** 2 * 0.331
    y_smile = v_smile * float(H)
    taper_m = np.clip(np.minimum(tm / 0.14, (1.0 - tm) / 0.14), 0.0, 1.0)
    a_lip = 0.42 * np.exp(-((ys_m - (y_smile + 0.002 * H)) / max(1.2, 0.0045 * H)) ** 2) * taper_m
    a_lip = np.where((tm >= 0.0) & (tm <= 1.0) & (dbg_m > 18.0), a_lip, 0.0)
    sub_m = (1.0 - a_lip[:, :, None]) * sub_m + a_lip[:, :, None] * lip_rgb[None, None, :]

    a_line = np.clip((max(1.1, 0.0016 * H) - np.abs(ys_m - y_smile)) / 1.0, 0.0, 1.0) * taper_m
    a_line = np.where((tm >= 0.0) & (tm <= 1.0) & (dbg_m > 18.0), a_line, 0.0)
    sub_m = (1.0 - a_line[:, :, None]) * sub_m + a_line[:, :, None] * line_rgb[None, None, :]
    rgb[my0:my1, mx0:mx1] = sub_m

    arr[:, :, :3] = np.clip(rgb, 0, 255).astype(np.uint8)
    return arr


def _make_p8_polite_smile_array(arr):
    """Give p8's student an unmistakable polite closed-lip smile and relaxed brows while looking at the relative."""
    arr = arr.copy()
    H, W = arr.shape[:2]
    rgb = arr[:, :, :3].astype(np.float32)
    bg_rgb = rgb[int(0.05 * H), int(0.05 * W)]
    dist_bg = np.linalg.norm(rgb - bg_rgb, axis=-1)

    mx, my = float(L["p8"]["mouth"][0]), float(L["p8"]["mouth"][1])
    er_x, er_y = float(L["p8"]["eye_right"][0]), float(L["p8"]["eye_right"][1])
    el_x, el_y = float(L["p8"]["eye_left"][0]), float(L["p8"]["eye_left"][1])
    fx, fy = float(L["p8"]["forehead"][0]), float(L["p8"]["forehead"][1])

    # Sample clean cheek and forehead skin tones directly from p8's student.
    cx0 = max(0, int(round(mx - 58)))
    cx1 = min(W, int(round(mx - 36)))
    cy0 = max(0, int(round(my - 14)))
    cy1 = min(H, int(round(my + 12)))
    cheek_skin = np.median(rgb[cy0:cy1, cx0:cx1], axis=(0, 1))

    fx0 = max(0, int(round(fx - 26)))
    fx1 = min(W, int(round(fx + 14)))
    fy0 = max(0, int(round(fy - 8)))
    fy1 = min(H, int(round(fy + 12)))
    f_patch = rgb[fy0:fy1, fx0:fx1]
    f_luma = 0.299 * f_patch[:, :, 0] + 0.587 * f_patch[:, :, 1] + 0.114 * f_patch[:, :, 2]
    f_skin_mask = ((f_patch[:, :, 0] - f_patch[:, :, 2]) > 35.0) & (f_luma > 105.0)
    forehead_skin = np.median(f_patch[f_skin_mask], axis=0) if np.any(f_skin_mask) else cheek_skin

    brow_rgb = np.array([44.0, 29.0, 22.0], dtype=np.float32)
    line_rgb = np.array([56.0, 33.0, 24.0], dtype=np.float32)
    lip_rgb = cheek_skin * np.array([0.90, 0.67, 0.59], dtype=np.float32)
    skin_luma_f = float(0.299 * forehead_skin[0] + 0.587 * forehead_skin[1] + 0.114 * forehead_skin[2])

    # 1. Relax the worried inner-angled eyebrows into calm, politely lifted arches.
    brow_specs = (
        (er_x - 32, er_x + 28, er_y - 50, er_y - 16,
         (er_x - 27.0, er_y - 27.0), (er_x - 1.0, er_y - 39.0), (er_x + 24.0, er_y - 31.0)),
        (el_x - 22, el_x + 20, el_y - 46, el_y - 12,
         (el_x - 18.0, el_y - 26.0), (el_x - 1.0, el_y - 35.0), (el_x + 15.0, el_y - 27.0)),
    )
    for bx0_f, bx1_f, by0_f, by1_f, p_l, p_m, p_r in brow_specs:
        bx0 = max(0, int(round(bx0_f)))
        bx1 = min(W, int(round(bx1_f)))
        by0 = max(0, int(round(by0_f)))
        by1 = min(H, int(round(by1_f)))
        sub = rgb[by0:by1, bx0:bx1].copy()
        dbg = dist_bg[by0:by1, bx0:bx1]
        sh, sw = sub.shape[:2]
        x_face_r = np.full(sh, sw - 1, dtype=np.float32)
        for r in range(sh):
            fg = np.where(dbg[r] > 20.0)[0]
            x_face_r[r] = float(fg[-1]) if len(fg) else 0.0
        cols_b = np.arange(sw, dtype=np.float32)[None, :]
        in_face_b = (dbg > 20.0) & (cols_b <= x_face_r[:, None] - 2.0)

        luma = 0.299 * sub[:, :, 0] + 0.587 * sub[:, :, 1] + 0.114 * sub[:, :, 2]
        old_b = in_face_b & (luma < skin_luma_f - 22.0)
        old_pad = old_b.copy()
        for _ in range(2):
            op = old_pad.copy()
            op[1:, :] |= old_pad[:-1, :]
            op[:-1, :] |= old_pad[1:, :]
            op[:, 1:] |= old_pad[:, :-1]
            op[:, :-1] |= old_pad[:, 1:]
            old_pad = op & in_face_b
        sub[old_pad] = forehead_skin

        xs_g = np.arange(bx0, bx1, dtype=np.float32)[None, :]
        ys_g = np.arange(by0, by1, dtype=np.float32)[:, None]
        t = (xs_g - p_l[0]) / max(1e-4, (p_r[0] - p_l[0]))
        t_c = np.clip(t, 0.0, 1.0)
        y_curve = (1.0 - t_c) ** 2 * p_l[1] + 2.0 * (1.0 - t_c) * t_c * p_m[1] + t_c ** 2 * p_r[1]
        hw = 2.8 + 1.8 * np.sin(np.pi * t_c)
        taper = np.clip(np.minimum(t / 0.12, (1.0 - t) / 0.12), 0.0, 1.0)
        a_b = np.clip((hw - np.abs(ys_g - y_curve)) / 1.2, 0.0, 1.0) * taper
        a_b = np.where((t >= 0.0) & (t <= 1.0) & in_face_b, a_b, 0.0)
        rgb[by0:by1, bx0:bx1] = (1.0 - a_b[:, :, None]) * sub + a_b[:, :, None] * brow_rgb[None, None, :]

    # 2. Replace the flat/neutral mouth with a clear, unmistakable polite closed-lip smile.
    mx0 = max(0, int(round(mx - 42)))
    mx1 = min(W, int(round(mx + 42)))
    my0 = max(0, int(round(my - 20)))
    my1 = min(H, int(round(my + 22)))
    sub_m = rgb[my0:my1, mx0:mx1].copy()
    dbg_m = dist_bg[my0:my1, mx0:mx1]
    mh, mw = sub_m.shape[:2]

    x_edge = np.full(mh, mw - 1, dtype=np.float32)
    for r in range(mh):
        fg_cols = np.where(dbg_m[r] > 20.0)[0]
        x_edge[r] = float(fg_cols[-1]) if len(fg_cols) else 0.0
    cols_m = np.arange(mw, dtype=np.float32)[None, :]
    inside_face = (dbg_m > 20.0) & (cols_m <= x_edge[:, None] - 2.5)

    xs_m = np.arange(mx0, mx1, dtype=np.float32)[None, :]
    ys_m = np.arange(my0, my1, dtype=np.float32)[:, None]
    luma_m = 0.299 * sub_m[:, :, 0] + 0.587 * sub_m[:, :, 1] + 0.114 * sub_m[:, :, 2]
    cheek_luma = float(0.299 * cheek_skin[0] + 0.587 * cheek_skin[1] + 0.114 * cheek_skin[2])
    dist_cheek = np.linalg.norm(sub_m - cheek_skin[None, None, :], axis=-1)
    in_old_box = (
        (xs_m >= mx - 30.0) & (xs_m <= mx + 28.0)
        & (ys_m >= my - 10.0) & (ys_m <= my + 14.0)
    )
    is_old_mouth = inside_face & in_old_box & ((luma_m < cheek_luma - 9.0) | (dist_cheek > 14.0))
    m_pad = is_old_mouth.copy()
    for _ in range(2):
        mp = m_pad.copy()
        mp[1:, :] |= m_pad[:-1, :]
        mp[:-1, :] |= m_pad[1:, :]
        mp[:, 1:] |= m_pad[:, :-1]
        mp[:, :-1] |= m_pad[:, 1:]
        m_pad = mp & inside_face & in_old_box
    sub_m[m_pad] = cheek_skin

    # Polite closed-lip smile arc: clearly lifted corners in 3/4 view, gentle downward center curve.
    sm_l = (mx - 32.0, my - 9.0)
    sm_m = (mx + 2.0, my + 7.0)
    sm_r = (mx + 25.0, my - 8.5)
    tm = (xs_m - sm_l[0]) / max(1e-4, (sm_r[0] - sm_l[0]))
    tm_c = np.clip(tm, 0.0, 1.0)
    in_sm = (tm >= 0.0) & (tm <= 1.0) & inside_face
    y_smile = (1.0 - tm_c) ** 2 * sm_l[1] + 2.0 * (1.0 - tm_c) * tm_c * sm_m[1] + tm_c ** 2 * sm_r[1]
    env_m = np.sin(np.pi * tm_c)
    taper_m = np.clip(np.minimum(tm / 0.10, (1.0 - tm) / 0.10), 0.0, 1.0)

    # Soft upper and lower lip shading matching the flat-shaded house style.
    up_h = 4.6 * (env_m ** 0.8) + 0.6
    lo_h = 6.8 * (env_m ** 0.8) + 0.8
    dy_sm = ys_m - y_smile
    a_up_lip = 0.42 * np.clip((up_h + dy_sm) / 1.8, 0.0, 1.0) * np.clip((1.0 - dy_sm) / 1.5, 0.0, 1.0) * taper_m
    a_lo_lip = 0.50 * np.clip((lo_h - dy_sm) / 2.0, 0.0, 1.0) * np.clip((dy_sm + 1.0) / 1.5, 0.0, 1.0) * taper_m
    a_lip = np.where(in_sm, np.maximum(a_up_lip, a_lo_lip), 0.0)
    sub_m = (1.0 - a_lip[:, :, None]) * sub_m + a_lip[:, :, None] * lip_rgb[None, None, :]

    # Crisp closed-lip smile curve.
    a_line = np.clip((1.65 - np.abs(dy_sm)) / 1.05, 0.0, 1.0) * taper_m
    a_line = np.where(in_sm, a_line, 0.0)
    sub_m = (1.0 - a_line[:, :, None]) * sub_m + a_line[:, :, None] * line_rgb[None, None, :]

    # Subtle lifted corner dimple tick on the viewer's-left mouth corner + soft lower-lip shadow.
    d_dimple = np.hypot((xs_m - (sm_l[0] - 1.5)) / 2.2, (ys_m - (sm_l[1] - 1.0)) / 4.2)
    a_dimple = 0.34 * np.clip((1.0 - np.abs(d_dimple - 0.65)) / 0.55, 0.0, 1.0) * np.where(
        inside_face & (xs_m <= sm_l[0] + 1.0), 1.0, 0.0
    )
    sub_m = (1.0 - a_dimple[:, :, None]) * sub_m + a_dimple[:, :, None] * line_rgb[None, None, :]

    y_shad = y_smile + 7.5 * env_m + 1.5
    a_shad = 0.20 * np.clip((1.2 - np.abs(ys_m - y_shad)) / 1.2, 0.0, 1.0) * np.where(
        inside_face & (tm >= 0.24) & (tm <= 0.78), 1.0, 0.0
    )
    sub_m = (1.0 - a_shad[:, :, None]) * sub_m + a_shad[:, :, None] * line_rgb[None, None, :]

    rgb[my0:my1, mx0:mx1] = sub_m
    arr[:, :, :3] = np.clip(rgb, 0, 255).astype(np.uint8)
    return arr


def _add_p5_corridor_array(arr):
    """Composite a matching plain dark corridor wall, floor, and peeking right-side stairwell behind p5."""
    arr = arr.copy()
    H, W = arr.shape[:2]
    has_alpha = arr.shape[2] == 4
    bg_rgb = arr[int(0.05 * H), int(0.05 * W), :3].astype(np.float32)
    dist = np.linalg.norm(arr[:, :, :3].astype(np.float32) - bg_rgb, axis=-1)
    is_bg = dist < 12.0

    us = np.linspace(0.0, 1.0, W, dtype=np.float32)[None, :]
    vs = np.linspace(0.0, 1.0, H, dtype=np.float32)[:, None]

    def paint(mask, rgb):
        m = mask & is_bg
        arr[m, 0] = rgb[0]
        arr[m, 1] = rgb[1]
        arr[m, 2] = rgb[2]
        if has_alpha:
            arr[m, 3] = 255

    floor_mask = (vs >= 0.844) & is_bg
    if np.any(floor_mask):
        t = np.clip((vs - 0.844) / 0.156, 0.0, 1.0)
        r = (76.0 + 14.0 * t).astype(np.uint8)
        g = (84.0 + 15.0 * t).astype(np.uint8)
        b = (102.0 + 16.0 * t).astype(np.uint8)
        arr[floor_mask, 0] = np.broadcast_to(r, (H, W))[floor_mask]
        arr[floor_mask, 1] = np.broadcast_to(g, (H, W))[floor_mask]
        arr[floor_mask, 2] = np.broadcast_to(b, (H, W))[floor_mask]
    paint((vs >= 0.836) & (vs < 0.844), (58, 66, 82))

    for u0, v_top, v_bot in (
        (0.845, 0.775, 0.844),
        (0.895, 0.710, 0.775),
        (0.945, 0.645, 0.710),
    ):
        paint((us >= u0) & (vs >= v_top) & (vs < v_bot), (86, 95, 114))
        paint((us >= u0) & (vs >= v_top) & (vs < v_top + 0.020), (102, 112, 130))
        paint((us >= u0) & (vs >= v_top) & (vs < v_top + 0.004), (54, 62, 76))
        paint((us >= u0) & (us < u0 + 0.003) & (vs >= v_top) & (vs < v_bot), (54, 62, 76))

    v_rail = 0.600 - 1.25 * (us - 0.820)
    v_base = 0.844 - 1.18 * (us - 0.820)
    for bx in (0.856, 0.892, 0.928, 0.964, 0.994):
        b_mask = (np.abs(us - bx) <= 0.0035) & (vs >= v_rail + 0.012) & (vs <= np.minimum(0.844, v_base + 0.01))
        paint(b_mask, (98, 108, 126))
    paint((us >= 0.818) & (us <= 0.829) & (vs >= 0.600) & (vs <= 0.844), (110, 120, 138))
    paint(((us >= 0.816) & (us < 0.818) | (us > 0.829) & (us <= 0.831)) & (vs >= 0.600) & (vs <= 0.844), (54, 62, 76))
    rail_band = (us >= 0.818) & (np.abs(vs - v_rail) <= 0.015)
    rail_edge = (us >= 0.818) & (np.abs(vs - v_rail) > 0.011) & (np.abs(vs - v_rail) <= 0.016)
    paint(rail_band, (116, 126, 144))
    paint(rail_edge, (54, 62, 76))
    return arr


def _fit_full_frame(im):
    im.scale_to_fit_width(config.frame_width)
    if im.height < config.frame_height:
        im.scale_to_fit_height(config.frame_height)
    im.move_to(ORIGIN)
    im.set_z_index(-5)
    return im


def picture(path):
    return _fit_full_frame(ImageMobject(path))


def _ensure_corridor_ext(name):
    key = (name, "corridor_ext")
    if key not in _PROCESSED_PIC_CACHE:
        path = str(IMG_DIR / f"{name}.png")
        _PROCESSED_PIC_CACHE[key] = _extend_corridor_array(ImageMobject(path).pixel_array)
    return _PROCESSED_PIC_CACHE[key]


def pic(name):
    if name in _CORRIDOR_EXTEND_NAMES:
        return _fit_full_frame(ImageMobject(_ensure_corridor_ext(name)))
    return picture(str(IMG_DIR / f"{name}.png"))


def pic_p1_looking_books():
    key = ("p1", "looking_books")
    if key not in _PROCESSED_PIC_CACHE:
        _PROCESSED_PIC_CACHE[key] = _make_p1_looking_books_array(_ensure_corridor_ext("p1"))
    return _fit_full_frame(ImageMobject(_PROCESSED_PIC_CACHE[key]))


def _ensure_p2_aligned_cache():
    if ("p2", "aligned") not in _PROCESSED_PIC_CACHE:
        aligned, precrash = _build_p2_aligned_and_precrash_arrays(
            _ensure_corridor_ext("p1"), _ensure_corridor_ext("p2")
        )
        _PROCESSED_PIC_CACHE[("p2", "aligned")] = aligned
        _PROCESSED_PIC_CACHE[("p2", "precrash")] = precrash


def pic_p2_aligned():
    """Relaxed-pose corridor with the student anchored to p1's standing position and locked classmate/notebook."""
    _ensure_p2_aligned_cache()
    return _fit_full_frame(ImageMobject(_PROCESSED_PIC_CACHE[("p2", "aligned")]))


def pic_p2_precrash():
    """Neutral pre-crash corridor (anchored relaxed student, floor clear before the books crash)."""
    _ensure_p2_aligned_cache()
    return _fit_full_frame(ImageMobject(_PROCESSED_PIC_CACHE[("p2", "precrash")]))


def pic_p3_thoughtful():
    key = ("p3", "thoughtful")
    if key not in _PROCESSED_PIC_CACHE:
        arr = ImageMobject(str(IMG_DIR / "p3.png")).pixel_array
        _PROCESSED_PIC_CACHE[key] = _make_p3_thoughtful_array(arr)
    return _fit_full_frame(ImageMobject(_PROCESSED_PIC_CACHE[key]))


def _ensure_p4_walk_cache():
    if ("p4", "bg_irritated") not in _PROCESSED_PIC_CACHE:
        p4_ext = _ensure_corridor_ext("p4")
        p1_ext = _ensure_corridor_ext("p1")
        bg_irr, mate_rgba = _split_p4_walk_arrays(p4_ext, p1_ext)
        _PROCESSED_PIC_CACHE[("p4", "bg_irritated")] = bg_irr
        _PROCESSED_PIC_CACHE[("p4", "classmate_rgba")] = mate_rgba


def pic_p4_layers():
    """Return (corridor+irritated student background, RGBA classmate sprite) for smooth walk motion."""
    _ensure_p4_walk_cache()
    bg = _fit_full_frame(ImageMobject(_PROCESSED_PIC_CACHE[("p4", "bg_irritated")]))
    mate = _fit_full_frame(ImageMobject(_PROCESSED_PIC_CACHE[("p4", "classmate_rgba")]))
    mate.set_z_index(-4)
    return bg, mate


def pic_p4_relaxed_bg():
    """Corridor+eased student background (aligned head/gaze, lowered arm, softened expression, no classmate)."""
    _ensure_p4_walk_cache()
    key = ("p4", "bg_relaxed")
    if key not in _PROCESSED_PIC_CACHE:
        p2_raw = ImageMobject(str(IMG_DIR / "p2.png")).pixel_array
        _PROCESSED_PIC_CACHE[key] = _make_p4_relaxed_array(
            _PROCESSED_PIC_CACHE[("p4", "bg_irritated")], p2_raw
        )
    return _fit_full_frame(ImageMobject(_PROCESSED_PIC_CACHE[key]))


def pic_p5_corridor():
    key = ("p5", "corridor_bg")
    if key not in _PROCESSED_PIC_CACHE:
        path = str(IMG_DIR / "p5.png")
        _PROCESSED_PIC_CACHE[key] = _add_p5_corridor_array(ImageMobject(path).pixel_array)
    return _fit_full_frame(ImageMobject(_PROCESSED_PIC_CACHE[key]))


def pic_p8_polite_smile():
    """p8 gift scene with an unmistakable polite closed-lip smile on the student facing the relative."""
    key = ("p8", "polite_smile")
    if key not in _PROCESSED_PIC_CACHE:
        arr = ImageMobject(str(IMG_DIR / "p8.png")).pixel_array
        _PROCESSED_PIC_CACHE[key] = _make_p8_polite_smile_array(arr)
    return _fit_full_frame(ImageMobject(_PROCESSED_PIC_CACHE[key]))


def px(im, x, y):
    """Pixel (x, y) on the picture -> point in the scene."""
    H, W = im.pixel_array.shape[0], im.pixel_array.shape[1]
    return im.get_corner(UL) + RIGHT * (x / W) * im.width + DOWN * (y / H) * im.height


def p1_heart_pt(im1):
    return px(im1, *P1_HEART_PX)


def p1_chest_glow_pt(im1):
    return px(im1, *P1_CHEST_GLOW_PX)


def p5_heart_pt(im5):
    return px(im5, *P5_HEART_PX)


def p2_pt(im2, key):
    """Student landmark on p2_aligned / p2_precrash after the standing-position anchoring transform."""
    H, W = im2.pixel_array.shape[:2]
    x, y = L["p2"][key]
    u, v = x / float(W), y / float(H)
    u_a = P2_ALIGN_PIVOT[0] + P2_ALIGN_SCALE * (u - P2_ALIGN_PIVOT[0]) + P2_ALIGN_DU
    v_a = P2_ALIGN_PIVOT[1] + P2_ALIGN_SCALE * (v - P2_ALIGN_PIVOT[1]) + P2_ALIGN_DV
    return px(im2, u_a * W, v_a * H)


def ray_stop_outside_box(origin, target, box, gap=0.28):
    """Return a point along origin->target stopping cleanly outside box by gap units."""
    o = np.array(origin, dtype=float)
    d = np.array(target, dtype=float) - o
    seg_len = float(np.linalg.norm(d))
    if seg_len < 1e-6:
        return o
    x0, x1 = float(box.get_left()[0]), float(box.get_right()[0])
    y0, y1 = float(box.get_bottom()[1]), float(box.get_top()[1])
    ts = []
    for x_edge in (x0, x1):
        if abs(d[0]) > 1e-6:
            t = (x_edge - o[0]) / d[0]
            y = o[1] + t * d[1]
            if 0.0 < t < 1.0 and y0 <= y <= y1:
                ts.append(t)
    for y_edge in (y0, y1):
        if abs(d[1]) > 1e-6:
            t = (y_edge - o[1]) / d[1]
            x = o[0] + t * d[0]
            if 0.0 < t < 1.0 and x0 <= x <= x1:
                ts.append(t)
    t_hit = min(ts) if ts else 0.80
    t_stop = max(0.15, t_hit - gap / seg_len)
    return o + t_stop * d


def stop_before_student_body(im, origin, target, gap=0.18):
    """Stop a classmate gaze ray in empty corridor space cleanly before the student's body edge."""
    o = np.array(origin, dtype=float)
    d = np.array(target, dtype=float) - o
    seg_len = float(np.linalg.norm(d))
    if seg_len < 1e-6:
        return o
    arr = im.pixel_array
    H, W = arr.shape[:2]
    rgb = arr[:, :, :3].astype(np.float32)
    wall_rgb = rgb[int(0.08 * H), int(0.22 * W)]
    ul = im.get_corner(UL)
    t_hit = 0.25
    for step in range(8, 52):
        t = step / 100.0
        pt = o + t * d
        col = int(np.clip(round(((pt[0] - ul[0]) / im.width) * W), 0, W - 1))
        row = int(np.clip(round(((ul[1] - pt[1]) / im.height) * H), 0, H - 1))
        if float(np.linalg.norm(rgb[row, col] - wall_rgb)) > 22.0:
            t_hit = t
            break
    t_stop = float(np.clip(t_hit - gap / seg_len, 0.14, 0.24))
    return o + t_stop * d


def make_occluded_books_gaze(im, origin, books_center, gap=0.18, stroke_width=4.2, z_index=8):
    """Classmate-to-books gaze arrow ending cleanly at the edge of the student's body (never crossing torso)."""
    o = np.array(origin, dtype=float)
    tip = stop_before_student_body(im, o, books_center, gap=gap)
    arr = Arrow(
        o, tip, color=TEXT, stroke_width=stroke_width, buff=0,
        max_tip_length_to_length_ratio=0.16,
    )
    arr.set_z_index(z_index)
    return arr


def crossfade_pic(scene, old_im, new_im, run_time=0.14, extra=()):
    """Crisp picture cut/fade (<= 0.15 s) with no ghostly double-exposure overlap."""
    rt = min(float(run_time), 0.15)
    old_im.set_z_index(-6)
    new_im.set_z_index(-5)
    scene.play(FadeIn(new_im, run_time=rt), *extra, run_time=rt)
    scene.remove(old_im)


def walk_glide(mob, dx=0.16, bob=0.04, steps=1, seconds=1.0):
    """Forward walk motion with a subtle downward-biased step bob that keeps cropped feet on the bottom edge."""
    start = mob.get_center().copy()

    def update(m, alpha):
        ease = float(smooth(alpha))
        y_off = -bob * float(np.sin(PI * steps * alpha) ** 2)
        m.move_to(start + RIGHT * (dx * ease) + UP * y_off)

    return UpdateFromAlphaFunc(mob, update, run_time=seconds, rate_func=linear)


def walk_track(mob, followers=(), dx=0.50, bob=0.055, steps=1, seconds=1.0):
    """Translate walking sprite smoothly along the corridor while any follower frames/labels track horizontally."""
    anims = [walk_glide(mob, dx=dx, bob=bob, steps=steps, seconds=seconds)]
    for f in followers:
        f_start = f.get_center().copy()

        def mk_updater(origin_pt):
            def upd(m, alpha):
                m.move_to(origin_pt + RIGHT * (dx * float(smooth(alpha))))
            return upd

        anims.append(UpdateFromAlphaFunc(f, mk_updater(f_start), run_time=seconds, rate_func=linear))
    return AnimationGroup(*anims, run_time=seconds)


def window(w, h, x, y, color=TEXT, fill=INK, fill_opacity=0.94, stroke_width=2.8):
    return RoundedRectangle(
        width=w, height=h, corner_radius=0.18,
        stroke_width=stroke_width, stroke_color=color,
        fill_color=fill or BG, fill_opacity=fill_opacity if fill else 0.0,
    ).move_to(p(x, y))


def schematic():
    tag = scope_tag("Schematic", size=28, color=TEXT).shift(UP * 0.08 + LEFT * 0.06)
    tag.set_z_index(12)
    return tag


def make_leader(pts, color=TEXT, width=2.4):
    """Clean routed polyline leader that avoids crossing facial features."""
    line = VMobject(stroke_color=color, stroke_width=width, fill_opacity=0)
    line.set_points_as_corners([np.array(q, dtype=float) for q in pts])
    line.set_z_index(10)
    return line


def step_label(words, color=TEXT, pos=(3.10, 2.15), size=34):
    """Clean label with a subtle colour accent rule underneath."""
    txt = T(words, size=size, color=color, weight=SEMIBOLD).move_to(p(*pos))
    rule = Line(LEFT * 0.65, RIGHT * 0.65, color=color, stroke_width=3.5, stroke_opacity=0.85)
    rule.next_to(txt, DOWN, buff=0.16)
    g = VGroup(txt, rule)
    g.set_z_index(12)
    return g


def make_heart_glow(center, scale=1.0, color=GOLD, dim=1.0):
    """Luminous layered heart glow placed on the real chest position."""
    outer = Circle(radius=0.56 * scale, stroke_width=0, fill_color=color, fill_opacity=0.16 * dim)
    mid = Circle(radius=0.35 * scale, stroke_width=0, fill_color=color, fill_opacity=0.34 * dim)
    inner = Circle(radius=0.18 * scale, stroke_width=0, fill_color=color, fill_opacity=0.62 * dim)
    core = Dot(ORIGIN, radius=0.072 * scale, color=TEXT, fill_opacity=0.88 * dim)
    g = VGroup(outer, mid, inner, core).move_to(center)
    g.set_z_index(6)
    return g


def heartbeat_glow(glow, seconds, beats, amp=0.34):
    """Pulse a heart glow to show beat spacing, with no numeric rate or clock."""
    base = glow.copy()

    def contract(mob, alpha):
        k = float(np.sin(PI * beats * alpha) ** 4)
        mob.become(base.copy().scale(1.0 + amp * k))
        mob.set_z_index(6)

    return UpdateFromAlphaFunc(glow, contract, run_time=seconds, rate_func=linear)


def make_emotion_glow(center, width=1.65, height=1.45, color=VIOLET):
    """Soft layered felt-emotion glow over the student's torso."""
    outer = Ellipse(width=width, height=height, stroke_width=0, fill_color=color, fill_opacity=0.15)
    mid = Ellipse(width=width * 0.72, height=height * 0.72, stroke_width=0, fill_color=color, fill_opacity=0.28)
    inner = Ellipse(width=width * 0.44, height=height * 0.44, stroke_width=0, fill_color=color, fill_opacity=0.44)
    g = VGroup(outer, mid, inner).move_to(center)
    g.set_z_index(5)
    return g


def _detect_eye_box_px(im, center_px, max_rx, max_ry):
    """Find the pixel-accurate (cx, cy, w, h) bounding box of one eye opening (sclera + iris) in im."""
    arr = im.pixel_array
    H, W = arr.shape[:2]
    cx0, cy0 = float(center_px[0]), float(center_px[1])
    x0 = max(0, int(round(cx0 - max_rx)))
    x1 = min(W, int(round(cx0 + max_rx)))
    y0 = max(0, int(round(cy0 - max_ry)))
    y1 = min(H, int(round(cy0 + max_ry)))
    if x1 - x0 < 8 or y1 - y0 < 8:
        return None
    sub = arr[y0:y1, x0:x1, :3].astype(np.float32)
    sh, sw = sub.shape[:2]
    is_sclera = (sub[:, :, 0] > 185.0) & (sub[:, :, 1] > 175.0) & (sub[:, :, 2] > 165.0)
    ys_s, xs_s = np.where(is_sclera)
    if len(ys_s) < 10:
        return None
    med_y = float(np.median(ys_s))
    med_x = float(np.median(xs_s))
    near = (np.abs(ys_s - med_y) <= max_ry * 0.65) & (np.abs(xs_s - med_x) <= max_rx * 0.75)
    ys_s, xs_s = ys_s[near], xs_s[near]
    if len(ys_s) < 10:
        return None
    ys0, ys1 = int(ys_s.min()), int(ys_s.max())
    eh = max(8.0, float(ys1 - ys0))
    luma = 0.299 * sub[:, :, 0] + 0.587 * sub[:, :, 1] + 0.114 * sub[:, :, 2]
    skin_like = ((sub[:, :, 0] - sub[:, :, 2]) > 38.0) & (luma > 92.0)
    c_lefts, c_rights = [], []
    max_walk = max(6, int(round(0.85 * eh)))
    for r in range(ys0, ys1 + 1):
        cols = np.where(is_sclera[r])[0]
        if len(cols) == 0:
            continue
        c0, c1 = int(cols.min()), int(cols.max())
        w_l = c0
        while w_l > 0 and (c0 - w_l) < max_walk and luma[r, w_l - 1] < 155.0 and not skin_like[r, w_l - 1]:
            w_l -= 1
        w_r = c1
        while w_r < sw - 1 and (w_r - c1) < max_walk and luma[r, w_r + 1] < 155.0 and not skin_like[r, w_r + 1]:
            w_r += 1
        c_lefts.append(w_l)
        c_rights.append(w_r)
    if not c_lefts:
        return None
    ex0 = x0 + float(min(c_lefts))
    ex1 = x0 + float(max(c_rights))
    ey0 = y0 + float(ys0)
    ey1 = y0 + float(ys1)
    return (0.5 * (ex0 + ex1), 0.5 * (ey0 + ey1), max(10.0, ex1 - ex0), max(8.0, ey1 - ey0))


def make_eye_highlight(center, w=0.42, h=0.30, stroke_w=3.8, angle=0.0):
    """Compact high-contrast CORAL outline centered cleanly around a single eye."""
    c = np.array(center, dtype=float)
    glow = Ellipse(
        width=w, height=h,
        stroke_color=CORAL, stroke_width=stroke_w * 2.0, stroke_opacity=0.26,
        fill_opacity=0.0,
    ).move_to(c)
    backing = Ellipse(
        width=w, height=h,
        stroke_color=INK, stroke_width=stroke_w + 2.4, stroke_opacity=0.56,
        fill_opacity=0.0,
    ).move_to(c)
    core = Ellipse(
        width=w, height=h,
        stroke_color=CORAL, stroke_width=stroke_w, stroke_opacity=1.0,
        fill_opacity=0.0,
    ).move_to(c)
    if abs(angle) > 1e-4:
        glow.rotate(angle, about_point=c)
        backing.rotate(angle, about_point=c)
        core.rotate(angle, about_point=c)
    glow.set_z_index(13)
    backing.set_z_index(14)
    core.set_z_index(15)
    return VGroup(glow, backing, core)


def make_eyes_capsule(im, eye_r_px, eye_l_px, stroke_w=3.8):
    """Two small CORAL eye outlines, one centered on each eye and sized to that eye, clear of nose and forehead."""
    inter_eye = max(24.0, float(np.hypot(eye_l_px[0] - eye_r_px[0], eye_l_px[1] - eye_r_px[1])))
    max_rx = 0.44 * inter_eye
    max_ry = 0.46 * inter_eye
    outlines = VGroup()
    centers = []
    for seed_px in (eye_r_px, eye_l_px):
        det = _detect_eye_box_px(im, seed_px, max_rx, max_ry)
        if det is not None:
            cx, cy, det_w, det_h = det
            w_px = float(np.clip(det_w * 1.24, 0.34 * inter_eye, 0.54 * inter_eye))
            h_px = float(np.clip(det_h * 1.36, 0.28 * inter_eye, 0.44 * inter_eye))
        else:
            cx, cy = float(seed_px[0]), float(seed_px[1])
            w_px = 0.44 * inter_eye
            h_px = 0.34 * inter_eye
        c_pt = px(im, cx, cy)
        r_pt = px(im, cx + 0.5 * w_px, cy)
        t_pt = px(im, cx, cy - 0.5 * h_px)
        w_scene = 2.0 * abs(float(r_pt[0] - c_pt[0]))
        h_scene = 2.0 * abs(float(t_pt[1] - c_pt[1]))
        outlines.add(make_eye_highlight(c_pt, w=w_scene, h=h_scene, stroke_w=stroke_w))
        centers.append(c_pt)
    eye_center = 0.5 * (centers[0] + centers[1])
    return outlines, eye_center


def make_feathered_gaze_wedge(origin, a_bot, a_top, radii, color=TEXT, layer_opacity=0.024):
    """Soft feathered vision fan with curved radial falloff and no hard vertical clipping edge."""
    o = np.array(origin, dtype=float)
    angles = np.linspace(a_bot, a_top, 24)
    layers = VGroup()
    for r in radii:
        arc_pts = [o + np.array([r * np.cos(a), r * np.sin(a), 0.0]) for a in angles]
        poly = Polygon(o, *arc_pts, stroke_width=0, fill_color=color, fill_opacity=layer_opacity)
        layers.add(poly)
    layers.set_z_index(4)
    return layers


def smooth_trace(pts, color=TEXT, width=4.0, opacity=0.55):
    """Soft glowing thin anatomical route built from smooth Bezier curves."""
    core = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity, fill_opacity=0)
    core.set_points_smoothly([np.array(q, dtype=float) for q in pts])
    glow = core.copy().set_stroke(color=color, width=width * 2.5, opacity=opacity * 0.28)
    g = VGroup(glow, core)
    g.set_z_index(5)
    return g


def _chaikin_smooth(pts, iterations=3):
    """Subdivide a polyline via Chaikin corner-cutting so curves stay strictly inside the waypoint hull."""
    arr = [np.array(q, dtype=float) for q in pts]
    for _ in range(iterations):
        nxt = [arr[0]]
        for a, b in zip(arr[:-1], arr[1:]):
            nxt.append(0.75 * a + 0.25 * b)
            nxt.append(0.25 * a + 0.75 * b)
        nxt.append(arr[-1])
        arr = nxt
    return arr


def _p3_arm_points(im):
    """Route the sympathetic palm nerve from the neck across the shoulder, down the centre of the
    narrow visible sleeve (the upper arm is mostly hidden behind the torso in this pose), round the
    elbow and along the forearm centreline to the palm. Points measured by hand on img/p3.png
    (1672x941): sleeve strip spans about x 530-553; forearm centre from column scans."""
    pts = [
        (372, 398),   # branch off the cord at the lower neck
        (430, 424),
        (490, 438),
        (526, 452),   # top of the shoulder
        (537, 500),
        (541, 565),   # centre of the sleeve strip
        (542, 630),
        (541, 690),
        (543, 742),   # elbow, where the forearm comes out from behind the torso
        (560, 751),
        (580, 743),
        (600, 734),
        (620, 723),
        (640, 709),
        (660, 692),
        (690, 670),
    ]
    return [px(im, x, y) for x, y in pts] + [px(im, *L["p3"]["palm_left"])]


def make_arm_trace(pts, color=GOLD, width=4.6, opacity=0.94):
    """High-contrast peripheral nerve trace with zero spline overshoot so it stays cleanly inside the arm."""
    smooth_pts = _chaikin_smooth(pts, iterations=3)
    core = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity, fill_opacity=0)
    core.set_points_as_corners(smooth_pts)
    backing = core.copy().set_stroke(color=INK, width=width + 3.4, opacity=0.54)
    g = VGroup(backing, core)
    g.set_z_index(6)
    return g


def make_body_brain_trace(im, L_dict, end="heart", color=GOLD, width=4.2, opacity=0.62, reverse=False):
    """Body-to-brain signal path built exclusively with head_overlays.body_brain_path."""
    core = body_brain_path(px, im, L_dict, end=end, color=color, width=width, reverse=reverse)
    core.set_stroke(opacity=opacity)
    glow = core.copy().set_stroke(color=color, width=width * 2.5, opacity=opacity * 0.28)
    g = VGroup(glow, core)
    g.set_z_index(5)
    return g


ARM_HIDDEN_FROM, ARM_HIDDEN_TO = 3, 8  # raw waypoint indices of the stretch hidden behind the torso


def make_arm_trace_hidden(pts, color=GOLD, width=4.6, opacity=0.94):
    """Palm nerve whose upper-arm stretch passes behind the torso: solid over the shoulder and forearm,
    dashed (hidden-line convention) where the upper arm is out of sight. trace[1] is the full,
    invisible path so send_pulse still runs end to end; trace[2] holds the three visible pieces in order."""
    smooth = _chaikin_smooth(pts, iterations=3)

    def nearest(p):
        p = np.array(p, dtype=float)
        return int(np.argmin([np.linalg.norm(q - p) for q in smooth]))

    i0, i1 = nearest(pts[ARM_HIDDEN_FROM]), nearest(pts[ARM_HIDDEN_TO])
    full = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=0.0, fill_opacity=0)
    full.set_points_as_corners(smooth)

    def solid(seg):
        core = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity, fill_opacity=0)
        core.set_points_as_corners(seg)
        backing = core.copy().set_stroke(color=INK, width=width + 3.4, opacity=0.54)
        return VGroup(backing, core)

    def dashed(seg):
        base = VMobject(stroke_color=color, stroke_width=width * 0.85, stroke_opacity=opacity * 0.80, fill_opacity=0)
        base.set_points_as_corners(seg)
        core = DashedVMobject(base, num_dashes=11, dashed_ratio=0.55)
        backing = DashedVMobject(base.copy().set_stroke(color=INK, width=width * 0.85 + 3.0, opacity=0.45),
                                 num_dashes=11, dashed_ratio=0.55)
        return VGroup(backing, core)

    pieces = VGroup(solid(smooth[: i0 + 1]), dashed(smooth[i0: i1 + 1]), solid(smooth[i1:]))
    g = VGroup(VGroup(), full, pieces)
    g.set_z_index(6)
    return g


def draw_arm_hidden(trace, run_time=0.45):
    a, b, c = trace[2]
    return Succession(Create(a, run_time=run_time * 0.25), Create(b, run_time=run_time * 0.40),
                      Create(c, run_time=run_time * 0.35))


def draw_trace(trace, run_time=0.65):
    return AnimationGroup(Create(trace[0]), Create(trace[1]), run_time=run_time)


def send_pulse(scene, trace, seconds=1.35, color=GOLD, scale=1.0, *, during=()):
    """Send a luminous comet pulse smoothly along a trace's core curve."""
    core = trace[1]
    progress = ValueTracker(0.0)

    def comet():
        f = progress.get_value()
        g = VGroup()
        for i in range(6, -1, -1):
            u = float(np.clip(f * 1.18 - i * 0.026, 0.0, 1.0))
            env = min(1.0, u * 18.0, (1.0 - u) * 18.0)
            if env <= 0.01:
                continue
            pos = core.point_from_proportion(u)
            r = max(0.02, (0.125 - i * 0.011) * scale)
            g.add(Dot(pos, radius=r, color=color, fill_opacity=env * (0.90 - i * 0.11), stroke_width=0))
        u0 = float(np.clip(f * 1.18, 0.0, 1.0))
        env0 = min(1.0, u0 * 18.0, (1.0 - u0) * 18.0)
        if env0 > 0.01:
            pos0 = core.point_from_proportion(u0)
            g.add(Dot(pos0, radius=0.22 * scale, color=color, fill_opacity=0.24 * env0, stroke_width=0))
            g.add(Dot(pos0, radius=0.055 * scale, color=TEXT, fill_opacity=0.92 * env0, stroke_width=0))
        g.set_z_index(8)
        return g

    packet = always_redraw(comet)
    scene.add(packet)
    scene.play(progress.animate.set_value(1.0), *during, run_time=seconds, rate_func=linear)
    scene.remove(packet)


def sound_waves(scene, origin, receiver, color=TEXT, seconds=1.45, count=4, spread=0.22,
                *, stagger=0.10, impact_ring=False, during=()):
    """Concentric acoustic wavefront arcs travelling smoothly from origin toward receiver."""
    origin = np.array(origin, dtype=float)
    receiver = np.array(receiver, dtype=float)
    progress = ValueTracker(0.0)
    dist = float(np.linalg.norm(receiver - origin))
    direction = angle_of_vector(receiver - origin)
    speed = 1.05 + stagger * max(1, count - 1)

    def fronts():
        g = VGroup()
        pv = progress.get_value()
        if impact_ring and pv < 0.55:
            iv = pv / 0.55
            iop = (1.0 - iv) * min(1.0, iv * 10.0)
            if iop > 0.01:
                ring = Ellipse(
                    width=0.45 + 1.55 * iv, height=0.20 + 0.62 * iv,
                    color=color, stroke_width=4.2 * (1.0 - 0.35 * iv), stroke_opacity=0.88 * iop,
                    fill_opacity=0,
                ).move_to(origin)
                g.add(ring)
        for i in range(count):
            frac = float(np.clip(speed * pv - stagger * i, 0.0, 1.05))
            op = min(1.0, frac * 11.0, (1.05 - frac) * 11.0)
            if op <= 0.01 or frac <= 0.005:
                continue
            r = max(0.06, dist * frac)
            glow = Arc(radius=r, start_angle=direction - spread, angle=2 * spread,
                       arc_center=origin, color=color, stroke_width=11.0, stroke_opacity=0.22 * op)
            core = Arc(radius=r, start_angle=direction - spread, angle=2 * spread,
                       arc_center=origin, color=color, stroke_width=4.6, stroke_opacity=0.92 * op)
            g.add(glow, core)
        g.set_z_index(6)
        return g

    arcs = always_redraw(fronts)
    scene.add(arcs)
    scene.play(progress.animate.set_value(1.0), *during, run_time=seconds, rate_func=linear)
    scene.remove(arcs)


def ripple_ring(scene, center, color, r0=0.14, r1=0.62, seconds=0.80, stroke_w=3.8, *, during=()):
    """Calm expanding ring that fades out smoothly."""
    c = np.array(center, dtype=float)
    prog = ValueTracker(0.0)

    def mk():
        v = float(np.clip(prog.get_value(), 0.0, 1.0))
        op = (1.0 - v) * min(1.0, v * 8.0)
        if op <= 0.01:
            return VGroup()
        ring = Circle(radius=r0 + (r1 - r0) * v, color=color,
                      stroke_width=stroke_w * (1.0 - 0.45 * v), stroke_opacity=op).move_to(c)
        ring.set_z_index(14)
        return ring

    mob = always_redraw(mk)
    scene.add(mob)
    scene.play(prog.animate.set_value(1.0), *during, run_time=seconds, rate_func=rush_from)
    scene.remove(mob)


def brain_marker(center, radius=0.14):
    m = Circle(radius=radius, color=TEXT, stroke_width=2.8, fill_color=SLATE, fill_opacity=0.65).move_to(center)
    m.set_z_index(7)
    return m


def region_glow(center, color=TEXT, radius=0.38):
    outer = Circle(radius=radius, stroke_width=0, fill_color=color, fill_opacity=0.20)
    mid = Circle(radius=radius * 0.62, stroke_width=0, fill_color=color, fill_opacity=0.40)
    core = Dot(ORIGIN, radius=radius * 0.28, color=color, fill_opacity=0.95)
    g = VGroup(outer, mid, core).move_to(center)
    g.set_z_index(6)
    return g


def books_frame(im, pic_id="p1", color=TEAL, fill_opacity=0.0):
    """Frame enclosing the three fallen textbooks on the stairwell landing in p1/p2."""
    tl = px(im, *L[pic_id]["books_top_left"])
    br = px(im, *L[pic_id]["books_bottom_right"])
    c = 0.5 * (tl + br)
    w = abs(br[0] - tl[0]) + 0.22
    h = abs(tl[1] - br[1]) + 0.08
    if c[1] - 0.5 * h < -3.90:
        c = p(c[0], -3.90 + 0.5 * h)
    box = RoundedRectangle(
        width=w, height=h, corner_radius=0.18,
        stroke_color=color, stroke_width=3.4,
        fill_color=color, fill_opacity=fill_opacity,
    ).move_to(c)
    box.set_z_index(5)
    return box


def make_safe_label(box):
    """High-contrast 'Safe' chip placed cleanly above the books box and away from gaze arrows."""
    lbl = boxed_label("Safe", TEAL, size=32, pad=0.14, stroke=2.4)
    lbl.box.set_fill(INK, 0.95)
    lbl.next_to(box, UP, buff=0.30).align_to(box, RIGHT).shift(LEFT * 0.15)
    lbl.set_z_index(12)
    return lbl


def make_stairwell_inset():
    """Clean flat WHITE close-up inset panel showing a schematic staircase and a slipping shoe cue."""
    panel = window(4.70, 4.05, 3.50, 0.25, color=TEXT, fill=INK, fill_opacity=0.94, stroke_width=2.6)
    panel.set_z_index(8)
    cx, cy = 3.50, 0.20
    step_pts = [
        p(cx - 1.65, cy - 1.05), p(cx - 0.85, cy - 1.05),
        p(cx - 0.85, cy - 0.45), p(cx - 0.05, cy - 0.45),
        p(cx - 0.05, cy + 0.15), p(cx + 0.75, cy + 0.15),
        p(cx + 0.75, cy + 0.75), p(cx + 1.65, cy + 0.75),
    ]
    risers = VMobject(fill_color=STEP_FILL, fill_opacity=0.88, stroke_width=0)
    risers.set_points_as_corners(step_pts + [p(cx + 1.65, cy - 1.40), p(cx - 1.65, cy - 1.40), step_pts[0]])
    risers.set_z_index(9)
    stairs = VMobject(stroke_color=TEXT, stroke_width=4.6, fill_opacity=0)
    stairs.set_points_as_corners(step_pts)
    stairs.set_z_index(10)
    rail = Line(p(cx - 1.50, cy - 0.10), p(cx + 1.45, cy + 1.45), color=GREY, stroke_width=3.2)
    rail.set_z_index(10)

    shoe_body = VMobject(fill_color=TEXT, fill_opacity=0.98, stroke_color=TEXT, stroke_width=2.0)
    shoe_body.start_new_path(p(0.42, -0.22))
    shoe_body.add_line_to(p(-0.42, -0.22))
    shoe_body.add_cubic_bezier_curve_to(p(-0.54, -0.22), p(-0.56, -0.02), p(-0.40, 0.05))
    shoe_body.add_cubic_bezier_curve_to(p(-0.18, 0.09), p(-0.02, 0.16), p(0.08, 0.30))
    shoe_body.add_line_to(p(0.38, 0.30))
    shoe_body.add_cubic_bezier_curve_to(p(0.45, 0.14), p(0.46, -0.05), p(0.42, -0.22))
    shoe_body.close_path()
    sole_line = Line(p(-0.44, -0.15), p(0.41, -0.15), color=INK, stroke_width=3.2)
    shoe_mob = VGroup(shoe_body, sole_line).scale(0.95).move_to(p(cx + 0.34, cy + 0.40))
    shoe_mob.set_z_index(11)

    slip_arc = CurvedArrow(
        p(cx + 0.06, cy + 0.22), p(cx - 0.90, cy - 0.22),
        angle=0.50, color=TEXT, stroke_width=3.6, tip_length=0.18,
    )
    slip_arc.set_z_index(10)
    skid_marks = VGroup(
        Line(p(cx + 0.04, cy + 0.24), p(cx + 0.24, cy + 0.29), color=TEXT, stroke_width=2.8, stroke_opacity=0.85),
        Line(p(cx - 0.02, cy + 0.17), p(cx + 0.18, cy + 0.20), color=TEXT, stroke_width=2.6, stroke_opacity=0.75),
    )
    skid_marks.set_z_index(10)

    art = VGroup(panel, risers, stairs, rail)
    return art, panel, shoe_mob, slip_arc, skid_marks


def make_sweat_inset(palm_pt):
    """Clean flat GOLD close-up inset anchored directly to the center of the raised open palm."""
    panel = window(4.10, 2.55, 3.35, -0.75, color=GOLD, fill=INK, fill_opacity=0.94, stroke_width=2.6)
    panel.set_z_index(8)
    title = T("Palm sweat glands", size=28, color=GOLD).move_to(p(3.35, 0.06))
    title.set_z_index(12)

    skin_pts = [p(1.75, -1.08), p(2.55, -0.96), p(3.35, -0.93), p(4.15, -0.96), p(4.95, -1.08)]
    skin = VMobject(stroke_color=GREY, stroke_width=3.5, fill_opacity=0).set_points_smoothly(skin_pts)
    skin.set_z_index(9)

    pores = VGroup()
    drops = VGroup()
    for dx, sy in ((-0.95, -0.99), (0.0, -0.93), (0.95, -0.99)):
        px_x = 3.35 + dx
        duct = VMobject(stroke_color=GOLD, stroke_width=3.0, stroke_opacity=0.72, fill_opacity=0)
        duct.set_points_smoothly([
            p(px_x, sy - 0.72), p(px_x - 0.08, sy - 0.48),
            p(px_x + 0.08, sy - 0.24), p(px_x, sy),
        ])
        coil = Circle(radius=0.12, stroke_color=GOLD, stroke_width=2.6, stroke_opacity=0.75,
                      fill_color=GOLD, fill_opacity=0.20).move_to(p(px_x, sy - 0.76))
        pores.add(duct, coil)

        drop = VGroup(
            Circle(radius=0.17, stroke_width=0, fill_color=GOLD, fill_opacity=0.22),
            Circle(radius=0.095, stroke_width=0, fill_color=GOLD, fill_opacity=0.95),
            Dot(UP * 0.025 + LEFT * 0.02, radius=0.028, color=TEXT, fill_opacity=0.85),
        ).move_to(p(px_x, sy + 0.26))
        drop.set_z_index(11)
        drops.add(drop)
    pores.set_z_index(10)

    palm_pt = np.array(palm_pt, dtype=float)
    anchor = VGroup(
        Circle(radius=0.22, stroke_color=GOLD, stroke_width=2.6, fill_color=GOLD, fill_opacity=0.18),
        Dot(ORIGIN, radius=0.10, color=GOLD, fill_opacity=0.96),
        Dot(ORIGIN, radius=0.042, color=TEXT, fill_opacity=0.92),
    ).move_to(palm_pt)
    anchor.set_z_index(10)
    connector = Line(palm_pt + RIGHT * 0.22, p(1.30, palm_pt[1]), color=GOLD, stroke_width=3.2, stroke_opacity=0.92)
    connector.set_z_index(9)

    base = VGroup(connector, anchor, panel, title, skin, pores)
    return base, drops


def make_stomach_glow(center, color=PARA_BLUE):
    """Soft layered calm glow kept strictly inside the anatomical stomach/torso outline in p3."""
    outer = Ellipse(width=1.18, height=0.88, stroke_width=0, fill_color=color, fill_opacity=0.18)
    mid = Ellipse(width=0.84, height=0.62, stroke_width=0, fill_color=color, fill_opacity=0.34)
    inner = Ellipse(width=0.50, height=0.36, stroke_width=0, fill_color=color, fill_opacity=0.55)
    g = VGroup(outer, mid, inner).rotate(0.18).move_to(center)
    g.set_z_index(6)
    return g


def prediction_ui(im5):
    """Unselected gaze fork oriented toward the face (upper) and toward the lower-right stairs side away from torso."""
    chip_face = boxed_label("Look at face", TEXT, size=28, pad=0.20, fill_opacity=0.14)
    chip_face.box.set_fill(INK, 0.92)
    chip_face.move_to(p(-4.25, 1.35))

    chip_sound = boxed_label("Check sound", TEXT, size=28, pad=0.20, fill_opacity=0.14)
    chip_sound.box.set_fill(INK, 0.92)
    chip_sound.move_to(p(-4.25, -1.05))

    fork = p(-6.05, 0.15)
    stem = Line(p(-6.55, 0.15), fork, color=TEXT, stroke_width=4)

    face_target = px(im5, *P5_EYE_RIGHT_PX) + LEFT * 0.95
    face_elbow = make_leader([fork, p(-6.05, 1.35), chip_face.get_left() + LEFT * 0.10], color=TEXT, width=4.0)
    face_dir = Arrow(
        chip_face.get_right() + RIGHT * 0.14, face_target,
        color=TEXT, stroke_width=4.2, buff=0, max_tip_length_to_length_ratio=0.11,
    )
    face_branch = VGroup(face_elbow, face_dir)

    # Point "Check sound" steeply down-right toward the floor/stairs side, well away from her shoulder and torso.
    sound_elbow = make_leader([fork, p(-6.05, -1.05), chip_sound.get_left() + LEFT * 0.10], color=TEXT, width=4.0)
    s_start = chip_sound.get_right() + RIGHT * 0.14 + DOWN * 0.12
    s_end = p(-1.55, -2.90)
    sound_dir = Arrow(
        s_start, s_end, color=TEXT, stroke_width=4.2, buff=0,
        max_tip_length_to_length_ratio=0.16,
    )
    sound_branch = VGroup(sound_elbow, sound_dir)

    branch = VGroup(stem, face_branch, sound_branch)
    branch.set_z_index(10)

    chips = VGroup(chip_face, chip_sound)
    chips.set_z_index(11)

    prompt = boxed_label("What explains the jump?", TEXT, size=31, pad=0.22, stroke=3.0)
    prompt.box.set_fill("#3B4D66", 0.95)
    prompt.move_to(p(-3.55, 2.85))
    prompt.set_z_index(11)
    return branch, chips, prompt


def make_story_card():
    """Clean flat Story card with minimal horizontal text-line bars in p6's left third."""
    board = window(2.60, 3.80, -4.85, -0.02, color=TEXT, fill=INK, fill_opacity=0.94, stroke_width=2.8)
    strokes = VGroup(*[
        Line(p(-5.68, y), p(-5.68 + width, y), color=TEXT, stroke_width=4.2)
        for y, width in [(0.82, 1.66), (0.36, 1.38), (-0.10, 1.66), (-0.56, 1.48), (-1.02, 0.92)]
    ])
    card = VGroup(board, strokes)
    card.set_z_index(9)
    return card


def p6_card_frame(im, idx, color=TEXT, stroke_width=4.8):
    """Selection border aligned to card 0 (Fear), 1 (Surprise), or 2 (Happy) on p6."""
    key = _P6_CARDS[idx]
    tl = px(im, *L["p6"][f"card_{key}_top_left"])
    br = px(im, *L["p6"][f"card_{key}_bottom_right"])
    c = 0.5 * (tl + br)
    w = abs(br[0] - tl[0])
    h = abs(tl[1] - br[1])
    frame = Rectangle(width=w, height=h, stroke_color=color, stroke_width=stroke_width, fill_opacity=0)
    frame.move_to(c)
    frame.set_z_index(9)
    return frame


def sadness_band(x, y, solid):
    """Qualitative extent and center for a group. Coordinates have no units."""
    band = RoundedRectangle(
        width=6.75, height=1.18, corner_radius=0.58, color=CORAL,
        stroke_width=2.8 if solid else 1.9,
        fill_color=CORAL, fill_opacity=0.29 if solid else 0.22,
    ).move_to(p(x, y))
    marker_y = y + (0.29 if solid else -0.29)
    middle = Line(p(x, marker_y - 0.14), p(x, marker_y + 0.14), color=CORAL,
                  stroke_width=9 if solid else 6)
    g = VGroup(band, middle)
    g.set_z_index(9)
    return g


class S00WideEyes(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        im_pre = pic_p2_precrash()
        self.add(im_pre)

        pre_heart_pt = p2_pt(im_pre, "heart")
        pre_eye_center = p2_pt(im_pre, "eyes_center") + DOWN * 0.25
        heart_pre = make_heart_glow(pre_heart_pt, scale=0.64, color=GOLD, dim=0.52)

        self.at("Emotion links body", lead=0.0)
        self.play(
            im_pre.animate.scale(1.055, about_point=pre_heart_pt),
            Succession(Wait(0.75), FadeIn(heart_pre, scale=0.75, run_time=0.60)),
            run_time=1.35, rate_func=smooth,
        )
        self.play(
            im_pre.animate.scale(1.0 / 1.055, about_point=pre_heart_pt),
            heartbeat_glow(heart_pre, 1.80, 2, amp=0.28),
            run_time=1.80, rate_func=smooth,
        )
        self.play(heartbeat_glow(heart_pre, 1.05, 1, amp=0.24))

        self.at("Can eyes reveal", lead=0.10)
        self.play(
            im_pre.animate.scale(1.08, about_point=pre_eye_center),
            heart_pre.animate.scale(1.08, about_point=pre_eye_center),
            run_time=0.65, rate_func=smooth,
        )
        ripple_ring(
            self, pre_eye_center, CORAL, r0=0.22, r1=0.72, seconds=0.80, stroke_w=3.6,
            during=(heartbeat_glow(heart_pre, 0.80, 1, amp=0.28),),
        )
        self.play(
            im_pre.animate.scale(1.0 / 1.08, about_point=pre_eye_center),
            heart_pre.animate.scale(1.0 / 1.08, about_point=pre_eye_center),
            run_time=0.60, rate_func=smooth,
        )

        self.at("A student flinches", lead=0.0)
        im1 = pic("p1")
        heart_pt = p1_heart_pt(im1)
        heart1 = make_heart_glow(heart_pt, scale=P1_HEART_SCALE)
        flinch_pivot = px(im1, *L["p1"]["torso_center"])
        eye_r = px(im1, *P1_EYE_RIGHT_PX)

        crossfade_pic(self, im_pre, im1, run_time=0.08, extra=(FadeOut(heart_pre), FadeIn(heart1, scale=0.72)))
        sound_waves(
            self, px(im1, *L["p1"]["books_center"]), px(im1, *L["p1"]["shoulder_left"]),
            color=TEXT, seconds=1.08, count=4, spread=0.62, stagger=0.16, impact_ring=True,
            during=(
                Succession(
                    AnimationGroup(
                        im1.animate.scale(1.045, about_point=flinch_pivot).shift(UP * 0.12 + LEFT * 0.05),
                        heart1.animate.scale(1.045, about_point=flinch_pivot).shift(UP * 0.12 + LEFT * 0.05),
                        run_time=0.20, rate_func=rush_from,
                    ),
                    AnimationGroup(
                        im1.animate.shift(DOWN * 0.12 + RIGHT * 0.05).scale(1.0 / 1.045, about_point=flinch_pivot),
                        heart1.animate.shift(DOWN * 0.12 + RIGHT * 0.05).scale(1.0 / 1.045, about_point=flinch_pivot),
                        run_time=0.38, rate_func=smooth,
                    ),
                    heartbeat_glow(heart1, 0.50, 1, amp=0.42),
                ),
            ),
        )

        self.at("Their eyes widen", lead=0.20)
        eye_focus, _ = make_eyes_capsule(im1, P1_EYE_RIGHT_PX, P1_EYE_LEFT_PX, stroke_w=3.6)
        self.play(
            FadeIn(eye_focus, run_time=0.38),
            heartbeat_glow(heart1, 0.70, 2, amp=0.36),
            run_time=0.70,
        )
        self.play(
            *[e.animate.scale(1.08) for e in eye_focus],
            rate_func=there_and_back, run_time=0.45,
        )

        self.at("A classmate sees")
        cm_eye = px(im1, *CM_GAZE_ORIGIN_PX)
        sight_tip = cm_eye + 0.76 * (eye_r - cm_eye)
        sight = Arrow(
            cm_eye, sight_tip,
            color=TEXT, stroke_width=4.5, buff=0, max_tip_length_to_length_ratio=0.14,
        )
        sight.set_z_index(7)
        self.play(
            FadeOut(eye_focus, run_time=0.35),
            GrowArrow(sight, run_time=0.85),
            heartbeat_glow(heart1, 0.95, 2, amp=0.34),
        )

        self.at("before seeing the fallen")
        books_hint = books_frame(im1, "p1", color=TEXT, fill_opacity=0.0)
        self.play(Create(books_hint, run_time=0.70), heartbeat_glow(heart1, 1.25, 2, amp=0.34))

        self.at("Start with what")
        im5 = pic_p5_corridor()
        heart5 = make_heart_glow(p5_heart_pt(im5), scale=P5_HEART_SCALE)
        crossfade_pic(
            self, im1, im5, run_time=0.14,
            extra=(FadeOut(sight), FadeOut(books_hint), FadeOut(heart1), FadeIn(heart5)),
        )
        zoom_pivot = px(im5, *L["p5"]["neck_midline_top"])
        self.play(
            im5.animate.scale(P5_TITLE_ZOOM, about_point=zoom_pivot),
            heart5.animate.scale(P5_TITLE_ZOOM, about_point=zoom_pivot),
            run_time=1.20, rate_func=smooth,
        )
        self.play(heartbeat_glow(heart5, 1.00, 2, amp=0.42))
        self.finish()


class S01Title(TitleCard):
    LESSON = "Emotion"
    TITLE = "Emotion Networks and Social Context"

    def construct(self):
        self.camera.background_color = SLATE
        im5 = pic_p5_corridor()
        zoom_pivot = px(im5, *L["p5"]["neck_midline_top"])
        heart5 = make_heart_glow(p5_heart_pt(im5), scale=P5_HEART_SCALE)
        im5.scale(P5_TITLE_ZOOM, about_point=zoom_pivot)
        heart5.scale(P5_TITLE_ZOOM, about_point=zoom_pivot)

        line1 = fit_text("Emotion Networks", max_w=5.4, size=48, min_size=34, font=TITLE_FONT)
        line2 = fit_text("and Social Context", max_w=5.4, size=48, min_size=34, font=TITLE_FONT)
        title = VGroup(line1, line2).arrange(DOWN, buff=0.22).move_to(p(-3.55, 1.45))
        title.set_z_index(12)
        scrim = SurroundingRectangle(title, buff=0.24, stroke_width=0,
                                     fill_color=BG, fill_opacity=0.88)
        scrim.set_z_index(11)
        self.add(im5, heart5, scrim, title)
        self.play(heartbeat_glow(heart5, max(0.2, self.narration_s - self.elapsed()), 2, amp=0.28))


class S02BrainNetwork(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        im3 = pic("p3")
        tag = schematic()
        self.add(im3, tag)

        # Precompute zoomed landmark positions after the calm push-in.
        im3_zoomed = im3.copy().scale(P3_ZOOM, about_point=P3_ZOOM_PIVOT)
        brain = brain_shape(px, im3_zoomed, L["p3"], color=TEXT, opacity=0.14, stroke=2.4)
        brain.set_z_index(5)
        amyg_pt = px(im3_zoomed, *L["p3"]["amygdala"])
        hipp_pt = px(im3_zoomed, *L["p3"]["hippocampus"])
        aud_pt = px(im3_zoomed, *P3_EAR_CANAL_PX)
        heart_pt = px(im3_zoomed, *L["p3"]["heart"])
        head_top_y = float(px(im3_zoomed, *L["p3"]["head_top"])[1])
        rail_y = min(3.84, head_top_y + 0.14)

        amyg_m = brain_marker(amyg_pt)
        hipp_m = brain_marker(hipp_pt)

        self.at("Several brain regions", lead=0.0)
        self.play(
            im3.animate.scale(P3_ZOOM, about_point=P3_ZOOM_PIVOT),
            Succession(Wait(0.85), AnimationGroup(FadeIn(brain), FadeIn(amyg_m), FadeIn(hipp_m), run_time=0.80)),
            run_time=1.65, rate_func=smooth,
        )

        self.at("respond to the crash", lead=0.35)
        sound_origin = p(-6.90, float(aud_pt[1]) + 0.04)
        sound_edge = p(-5.30, float(aud_pt[1]) + 0.02)
        relay = smooth_trace(
            [aud_pt, (aud_pt + amyg_pt) * 0.5 + LEFT * 0.04 + UP * 0.03, amyg_pt],
            color=TEXT, width=3.8, opacity=0.65,
        )
        sound_waves(self, sound_origin, sound_edge, color=TEXT, seconds=0.95, count=3, spread=0.34, stagger=0.14)
        ripple_ring(
            self, aud_pt, TEXT, r0=0.06, r1=0.26, seconds=0.38, stroke_w=3.2,
            during=(draw_trace(relay, run_time=0.38),),
        )
        send_pulse(self, relay, seconds=0.65, color=TEXT, scale=0.95)

        self.at("The amygdala")
        amyg_glow = region_glow(amyg_pt, color=TEXT, radius=0.32)
        amyg_lbl = T("Amygdala", size=34, color=TEXT).move_to(p(3.25, 3.35))
        amyg_lbl.set_z_index(12)
        amyg_leader = make_leader([
            amyg_pt + UP * 0.15,
            p(amyg_pt[0], rail_y),
            p(-1.55, rail_y),
            p(-1.25, 3.35),
            amyg_lbl.get_left() + LEFT * 0.16,
        ], color=TEXT, width=2.4)
        self.play(
            FadeIn(amyg_glow), FadeIn(amyg_lbl), Create(amyg_leader),
            amyg_m.animate.set_fill(TEXT, 0.90),
            run_time=1.05,
        )

        self.at("helps start a fast")
        defense_trace = make_body_brain_trace(
            im3_zoomed, L_P3_BODY, end="heart", color=GOLD, width=3.6, opacity=0.58,
        )
        heart = make_heart_glow(heart_pt, scale=0.95 * P3_ZOOM)
        self.play(FadeOut(relay, run_time=0.35), draw_trace(defense_trace, run_time=0.45))
        send_pulse(self, defense_trace, seconds=0.55, color=GOLD, scale=0.95,
                   during=(Succession(Wait(0.30), FadeIn(heart, run_time=0.25)),))
        self.play(heartbeat_glow(heart, 1.25, 3, amp=0.40))

        self.at("Places can also")
        self.play(
            FadeOut(amyg_lbl), FadeOut(amyg_leader), FadeOut(amyg_glow), FadeOut(amyg_m),
            FadeOut(defense_trace), FadeOut(heart),
            run_time=0.52,
        )
        inset_art, inset_panel, shoe_mob, slip_arc, skid_marks = make_stairwell_inset()
        self.play(FadeIn(inset_art, shift=UP * 0.20), run_time=1.15)

        self.at("The hippocampus")
        hipp_glow = region_glow(hipp_pt, color=TEXT, radius=0.32)
        hipp_lbl = T("Hippocampus", size=32, color=TEXT).move_to(p(3.50, 3.35))
        hipp_lbl.set_z_index(12)
        hipp_leader = make_leader([
            hipp_pt + UP * 0.15,
            p(hipp_pt[0], rail_y),
            p(-1.05, rail_y),
            p(-0.75, 3.35),
            hipp_lbl.get_left() + LEFT * 0.16,
        ], color=TEXT, width=2.4)
        # Route straight down from the Hippocampus label into the top of the stairwell inset (zero overlap over head/face).
        inset_top = p(3.50, inset_panel.get_top()[1])
        assoc_trace = make_leader([
            p(3.50, hipp_lbl.get_bottom()[1] - 0.10),
            inset_top,
        ], color=TEXT, width=3.4)
        assoc_dot = Dot(inset_top, radius=0.075, color=TEXT)
        assoc_dot.set_z_index(11)
        self.play(
            FadeIn(hipp_glow), FadeIn(hipp_lbl), Create(hipp_leader),
            hipp_m.animate.set_fill(TEXT, 0.90),
            Create(assoc_trace, run_time=1.10), FadeIn(assoc_dot, run_time=0.40),
            run_time=1.35,
        )

        self.at("a stairwell can")
        self.play(FadeIn(shoe_mob, shift=DOWN * 0.18), run_time=0.75)

        self.at("where you slipped")
        self.play(
            Create(slip_arc), FadeIn(skid_marks),
            shoe_mob.animate.rotate(-0.55).shift(LEFT * 0.82 + DOWN * 0.44),
            run_time=0.95, rate_func=rush_into,
        )
        self.finish()


class S03AutonomicBranches(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        im3_full = pic("p3")
        hypo_pt = px(im3_full, *P3_HYPO_PX)
        thoracic_pt = px(im3_full, *L_P3_BODY["sternum_top"])
        palm_pt = px(im3_full, *L["p3"]["palm_left"])
        heart_pt = px(im3_full, *L["p3"]["heart"])
        stomach_pt = px(im3_full, *L["p3"]["stomach"])
        head_top_y = float(px(im3_full, *L["p3"]["head_top"])[1])
        rail_y = min(3.84, head_top_y + 0.12)

        # Open zoomed to match s02, then pull back smoothly to full torso + palm.
        im3 = pic("p3").scale(P3_ZOOM, about_point=P3_ZOOM_PIVOT)
        brain = brain_shape(px, im3, L["p3"], color=TEXT, opacity=0.14, stroke=2.4)
        brain.set_z_index(5)
        tag = schematic()
        self.add(im3, brain, tag)

        hypo_m = brain_marker(hypo_pt, radius=0.13)
        hypo_glow = region_glow(hypo_pt, color=TEXT, radius=0.28)
        hypo_lbl = T("Hypothalamus", size=32, color=TEXT).move_to(p(3.15, 3.35))
        hypo_lbl.set_z_index(12)
        hypo_leader = make_leader([
            hypo_pt + UP * 0.15,
            p(hypo_pt[0], rail_y),
            p(-2.15, rail_y),
            p(-1.80, 3.35),
            hypo_lbl.get_left() + LEFT * 0.16,
        ], color=TEXT, width=2.4)

        self.at("The hypothalamus", lead=0.0)
        self.play(
            im3.animate.scale(1.0 / P3_ZOOM, about_point=P3_ZOOM_PIVOT),
            brain.animate.scale(1.0 / P3_ZOOM, about_point=P3_ZOOM_PIVOT),
            Succession(Wait(0.55), AnimationGroup(
                FadeIn(hypo_m), FadeIn(hypo_glow), FadeIn(hypo_lbl), Create(hypo_leader),
                run_time=0.65,
            )),
            run_time=1.20, rate_func=smooth,
        )

        self.at("signals to the body")
        trunk = make_body_brain_trace(
            im3_full, L_P3_BODY, end="heart", color=TEXT, width=4.2, opacity=0.60,
        )
        self.play(draw_trace(trunk, run_time=0.85))

        self.at("nerves that regulate")
        heart = make_heart_glow(heart_pt, scale=0.95)
        send_pulse(self, trunk, seconds=1.60, color=TEXT, scale=0.95,
                   during=(Succession(Wait(1.15), FadeIn(heart, run_time=0.45)),))
        self.play(heartbeat_glow(heart, 2.20, 2, amp=0.26))

        self.at("autonomic nervous system")
        nerve_lbl = step_label("Autonomic nerves", TEXT, pos=(3.35, 2.15), size=32)
        nerve_anchor_pt = thoracic_pt
        nerve_anchor = Dot(nerve_anchor_pt, radius=0.08, color=TEXT)
        nerve_anchor.set_z_index(10)
        nerve_leader = make_leader([
            nerve_anchor_pt + RIGHT * 0.10,
            p(0.35, nerve_anchor_pt[1]),
            p(1.05, 2.15),
            nerve_lbl[0].get_left() + LEFT * 0.18,
        ], color=TEXT, width=2.4)
        self.play(
            FadeOut(hypo_leader), FadeOut(hypo_glow), FadeOut(hypo_lbl),
            run_time=0.48,
        )
        self.play(
            FadeIn(nerve_lbl, shift=UP * 0.08), FadeIn(nerve_anchor), Create(nerve_leader),
            trunk[1].animate.set_stroke(TEXT, width=4.8, opacity=0.82),
            run_time=0.62,
        )

        self.at("sympathetic branch")
        symp_lbl = step_label("Sympathetic", GOLD, pos=(3.35, 2.15), size=36)
        symp_trunk = make_body_brain_trace(
            im3_full, L_P3_BODY, end="heart", color=GOLD, width=4.4, opacity=0.76,
        )
        arm_branch = make_arm_trace_hidden(_p3_arm_points(im3_full), color=GOLD, width=4.6, opacity=0.94)
        self.play(
            FadeOut(nerve_leader), FadeOut(nerve_anchor), FadeOut(nerve_lbl),
            run_time=0.38,
        )
        self.play(
            FadeIn(symp_lbl, shift=UP * 0.08),
            draw_trace(symp_trunk, run_time=0.52),
            run_time=0.52,
        )

        self.at("speeds the heart")
        send_pulse(self, symp_trunk, seconds=0.65, color=GOLD, scale=1.0)
        self.play(heartbeat_glow(heart, 0.75, 2, amp=0.42))

        self.at("activates palm sweat")
        self.play(draw_arm_hidden(arm_branch, run_time=0.45))
        inset_base, drops = make_sweat_inset(palm_pt)
        send_pulse(self, arm_branch, seconds=0.70, color=GOLD, scale=0.95,
                   during=(Succession(Wait(0.35), FadeIn(inset_base, run_time=0.35)),))
        self.play(
            LaggedStart(*[GrowFromCenter(d) for d in drops], lag_ratio=0.22),
            heartbeat_glow(heart, 1.35, 3, amp=0.40),
            run_time=1.35,
        )

        self.at("Its parasympathetic", lead=0.50)
        self.play(
            FadeOut(drops), FadeOut(inset_base), FadeOut(arm_branch),
            FadeOut(symp_trunk), FadeOut(symp_lbl),
            run_time=0.42,
        )
        para_lbl = step_label("Parasympathetic", PARA_BLUE, pos=(3.35, 2.15), size=36)
        vagus_path = make_body_brain_trace(
            im3_full, L_P3_BODY, end="stomach", color=PARA_BLUE, width=4.2, opacity=0.72,
        )
        vagus_heart = make_body_brain_trace(
            im3_full, L_P3_BODY, end="heart", color=PARA_BLUE, width=3.6, opacity=0.68,
        )
        self.play(
            FadeIn(para_lbl, shift=UP * 0.10),
            draw_trace(vagus_path, run_time=0.60),
            draw_trace(vagus_heart, run_time=0.60),
            run_time=0.65,
        )
        dim_heart = make_heart_glow(heart_pt, scale=0.74, color=GOLD, dim=0.44)
        send_pulse(
            self, vagus_path, seconds=0.80, color=PARA_BLUE, scale=0.92,
            during=(Succession(Wait(0.35), Transform(heart, dim_heart, run_time=0.45)),),
        )

        self.at("slows the heart")
        self.play(heartbeat_glow(heart, 0.95, 1, amp=0.14))

        self.at("supports digestion", lead=0.55)
        gut_glow = make_stomach_glow(stomach_pt, color=PARA_BLUE)
        dig_lbl = T("Digestion", size=32, color=PARA_BLUE, weight=SEMIBOLD).move_to(p(2.95, -2.20))
        dig_lbl.set_z_index(12)
        dig_anchor = stomach_pt
        dig_dot = Dot(dig_anchor, radius=0.075, color=PARA_BLUE)
        dig_dot.set_z_index(11)
        dig_leader = make_leader([
            dig_anchor,
            p(dig_anchor[0] + 0.55, -3.15),
            p(0.85, -3.15),
            p(1.30, -2.20),
            dig_lbl.get_left() + LEFT * 0.16,
        ], color=PARA_BLUE, width=2.8)
        self.play(
            FadeIn(gut_glow), FadeIn(dig_dot), Create(dig_leader),
            FadeIn(dig_lbl, shift=UP * 0.08),
            run_time=0.40,
        )
        ripple_ring(self, stomach_pt, PARA_BLUE, r0=0.22, r1=0.72, seconds=1.25, stroke_w=3.4,
                    during=(gut_glow.animate(rate_func=there_and_back).scale(1.10),))
        self.finish()


class S04Context(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        im3 = pic("p3")
        brain3 = brain_shape(px, im3, L["p3"], color=TEXT, opacity=0.14, stroke=2.4)
        brain3.set_z_index(5)
        trunk = make_body_brain_trace(
            im3, L_P3_BODY, end="heart", color=GOLD, width=4.0, opacity=0.62,
        )
        heart3 = make_heart_glow(px(im3, *L["p3"]["heart"]), scale=0.95)
        tag = schematic()
        self.add(im3, brain3, trunk, heart3, tag)

        self.at("Sympathetic signals", lead=0.0)
        self.play(heartbeat_glow(heart3, 1.15, 2, amp=0.40))

        self.at("prepare the body")
        im1 = pic("p1")
        heart1 = make_heart_glow(p1_heart_pt(im1), scale=P1_HEART_SCALE)
        crossfade_pic(
            self, im3, im1, run_time=0.15,
            extra=(FadeOut(brain3), FadeOut(trunk), FadeOut(heart3), FadeOut(tag), FadeIn(heart1)),
        )
        self.play(heartbeat_glow(heart1, 1.55, 3, amp=0.38))

        self.at("Brain and body")
        alarm_glow = make_emotion_glow(p1_chest_glow_pt(im1), width=1.35, height=1.12, color=VIOLET)
        self.play(FadeIn(alarm_glow, scale=0.72), heartbeat_glow(heart1, 1.45, 2, amp=0.34), run_time=1.45)

        self.at("the setting helps")
        eye_pt = px(im1, *CM_GAZE_ORIGIN_PX)
        face_pt = px(im1, *P1_EYE_RIGHT_PX)
        books_tl = px(im1, *L["p1"]["books_top_left"])
        books_pt = px(im1, *L["p1"]["books_center"])
        cone_top = p(books_tl[0] + 0.55, px(im1, *L["p1"]["head_top"])[1] + 0.65)
        cone_bot = p(books_tl[0] + 0.25, -3.85)
        gaze_wedge = make_feathered_gaze_wedge(
            eye_pt,
            angle_of_vector(cone_bot - eye_pt),
            angle_of_vector(cone_top - eye_pt),
            radii=(3.4, 4.6, 5.8, 7.0, 8.2, 9.4),
            color=TEXT, layer_opacity=0.024,
        )
        gaze_rays = VGroup(
            Line(eye_pt, cone_top, color=TEXT, stroke_width=2.0, stroke_opacity=0.46),
            Line(eye_pt, cone_bot, color=TEXT, stroke_width=2.0, stroke_opacity=0.46),
        )
        gaze_rays.set_z_index(7)
        gaze_arr = Arrow(
            eye_pt, eye_pt + 0.76 * (face_pt - eye_pt),
            color=TEXT, stroke_width=4.2, buff=0, max_tip_length_to_length_ratio=0.14,
        )
        gaze_arr.set_z_index(7)
        books_cue = books_frame(im1, "p1", color=TEXT, fill_opacity=0.0)
        gaze_books_arr = make_occluded_books_gaze(
            im1, eye_pt, books_pt, gap=0.18, stroke_width=4.0, z_index=7,
        )
        self.play(
            FadeIn(gaze_wedge), Create(gaze_rays), GrowArrow(gaze_arr),
            GrowArrow(gaze_books_arr),
            Create(books_cue),
            run_time=1.25,
        )
        self.play(heartbeat_glow(heart1, 1.50, 2, amp=0.32))

        # Swap directly to p2_aligned so the student turns her head and gaze down toward the fallen books right on beat.
        self.at("You spot the fallen")
        im2 = pic_p2_aligned()
        heart2_pos = p2_pt(im2, "heart")
        chest2_pos = p2_pt(im2, "torso_center") + UP * 0.22
        student_gaze_start = p2_pt(im2, "eyes_center") + RIGHT * 0.55 + DOWN * 0.20
        student_gaze = CurvedArrow(
            student_gaze_start,
            books_cue.get_top() + LEFT * 0.65,
            angle=-0.16, color=TEXT, stroke_width=4.4, tip_length=0.22,
        )
        student_gaze.set_z_index(8)
        crossfade_pic(
            self, im1, im2, run_time=0.12,
            extra=(
                FadeOut(gaze_wedge), FadeOut(gaze_rays), FadeOut(gaze_arr), FadeOut(gaze_books_arr),
                heart1.animate.move_to(heart2_pos),
                alarm_glow.animate.move_to(chest2_pos),
            ),
        )
        self.play(
            Create(student_gaze, run_time=0.65),
            books_cue.animate.set_stroke(TEXT, width=4.6),
            heartbeat_glow(heart1, 0.72, 1, amp=0.30),
            run_time=0.72,
        )

        self.at("judge the noise safe", lead=0.35)
        appraisal = books_frame(im2, "p2", color=TEAL, fill_opacity=0.20)
        safe = make_safe_label(appraisal)
        self.play(
            ReplacementTransform(books_cue, appraisal),
            FadeIn(safe, shift=UP * 0.10),
            heartbeat_glow(heart1, 0.85, 1, amp=0.26),
            run_time=0.85,
        )

        self.at("the alarm eases")
        self.play(
            FadeOut(student_gaze, run_time=0.45),
            alarm_glow.animate.scale(0.45).set_opacity(0.28),
            heartbeat_glow(heart1, 0.90, 1, amp=0.22),
            run_time=0.90,
        )

        self.at("your shoulders relax", lead=0.25)
        calm_heart = make_heart_glow(heart2_pos, scale=0.66, color=GOLD, dim=0.48)
        self.play(
            Transform(heart1, calm_heart, run_time=0.45),
            FadeOut(alarm_glow, run_time=0.45),
            run_time=0.45,
        )
        self.play(heartbeat_glow(heart1, 1.25, 1, amp=0.14))
        self.finish()


class S05Reappraisal(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        im4_bg, mate = pic_p4_layers()
        mate.shift(LEFT * 0.55)
        self.add(im4_bg, mate)

        self.at("rethink an event")
        self.play(walk_glide(mate, dx=0.35, bob=0.055, steps=1, seconds=0.80))

        self.at("classmate walks past", lead=0.25)
        cm_tl = px(im4_bg, *L["p4"]["classmate_bbox_top_left"])
        cm_br = px(im4_bg, *L["p4"]["classmate_bbox_bottom_right"])
        frame_left = cm_tl[0] - 0.36
        frame_right = cm_br[0] + 0.54
        frame_top = cm_tl[1] + 0.22
        frame_bot = -3.76
        frame_base_x = 0.5 * (frame_left + frame_right)
        frame_base_y = 0.5 * (frame_top + frame_bot)
        frame = window(
            frame_right - frame_left, frame_top - frame_bot,
            frame_base_x - 0.20, frame_base_y,
            color=TEAL, fill=None, stroke_width=3.2,
        )
        frame.set_z_index(6)
        snub = place_label(T("Snub?", size=36, color=TEAL), frame, dirs=(UP,), buff=0.18)
        snub.set_z_index(12)
        irritation = make_emotion_glow(px(im4_bg, *L["p4"]["torso_center"]), width=1.34, height=1.26, color=VIOLET)
        self.play(
            Create(frame, run_time=0.75),
            walk_track(mate, (frame, snub), dx=0.55, bob=0.055, steps=1, seconds=0.75),
        )
        self.play(
            FadeIn(snub, shift=UP * 0.10), FadeIn(irritation, scale=0.72),
            walk_track(mate, (frame, snub), dx=0.55, bob=0.055, steps=1, seconds=0.70),
            run_time=0.70,
        )

        self.at("without waving", lead=0.15)
        ripple_ring(
            self, px(im4_bg, *L["p4"]["palm_left"]), CORAL, r0=0.20, r1=0.62, seconds=1.05, stroke_w=3.8,
            during=(walk_track(mate, (frame, snub), dx=0.70, bob=0.055, steps=2, seconds=1.05),),
        )

        self.at("The front of your brain")
        im3 = pic_p3_thoughtful().scale(P3_ZOOM, about_point=P3_ZOOM_PIVOT)
        brain3 = brain_shape(px, im3, L["p3"], color=TEXT, opacity=0.16, stroke=2.4)
        brain3.set_z_index(5)
        pfc_pt = px(im3, *L["p3"]["prefrontal_cortex"])
        head_top_y = float(px(im3, *L["p3"]["head_top"])[1])
        rail_y = min(3.84, head_top_y + 0.12)
        tag = schematic()
        crossfade_pic(
            self, im4_bg, im3, run_time=0.15,
            extra=(FadeOut(mate), FadeOut(frame), FadeOut(snub), FadeOut(irritation), FadeIn(brain3), FadeIn(tag)),
        )

        self.at("prefrontal cortex")
        pfc_m = brain_marker(pfc_pt, radius=0.14)
        pfc_lbl = T("Prefrontal cortex", size=34, color=TEXT).move_to(p(3.15, 3.05))
        pfc_lbl.set_z_index(12)
        pfc_leader = make_leader([
            pfc_pt + UP * 0.15,
            p(pfc_pt[0], rail_y),
            p(-1.55, rail_y),
            p(-1.25, 3.05),
            pfc_lbl.get_left() + LEFT * 0.18,
        ], color=TEXT, width=2.4)
        self.play(FadeIn(pfc_m), FadeIn(pfc_lbl), Create(pfc_leader), run_time=0.90)

        self.at("helps you reconsider")
        pfc_glow = region_glow(pfc_pt, color=TEAL, radius=0.38)
        self.play(
            FadeIn(pfc_glow),
            pfc_m.animate.set_fill(TEAL, 0.92).set_stroke(TEAL, 3.2),
            pfc_lbl.animate.set_color(TEAL),
            run_time=1.00,
        )
        self.play(
            FadeOut(brain3), FadeOut(pfc_m), FadeOut(pfc_glow), FadeOut(pfc_lbl), FadeOut(pfc_leader), FadeOut(tag),
            run_time=0.25,
        )
        im4_back, mate_back = pic_p4_layers()
        mate_back.shift(LEFT * 0.55)
        frame.move_to(p(frame_base_x - 0.55, frame_base_y))
        snub.next_to(frame, UP, buff=0.18)
        crossfade_pic(
            self, im3, im4_back, run_time=0.15,
            extra=(FadeIn(mate_back), FadeIn(frame), FadeIn(snub), FadeIn(irritation)),
        )

        self.at("Maybe an exam")
        self.play(
            FadeOut(snub, run_time=0.40),
            frame.animate.set_fill(TEAL, 0.14),
            walk_track(mate_back, (frame, snub), dx=0.24, bob=0.055, steps=1, seconds=0.45),
            run_time=0.45,
        )
        self.remove(snub)
        exam = T("Exam distraction?", size=36, color=TEAL).next_to(frame, UP, buff=0.18)
        exam.set_z_index(12)
        self.play(
            FadeIn(exam, shift=UP * 0.08, run_time=0.55),
            walk_track(mate_back, (frame, exam), dx=0.46, bob=0.055, steps=1, seconds=0.85),
            run_time=0.85,
        )

        self.at("deliberate change in meaning")
        self.play(
            frame.animate.set_stroke(TEAL, 4.6).set_fill(TEAL, 0.08),
            irritation.animate.scale(0.82),
            walk_track(mate_back, (frame, exam), dx=0.65, bob=0.055, steps=2, seconds=1.10),
            run_time=1.10,
        )

        self.at("cognitive reappraisal")
        term = boxed_label("Cognitive reappraisal", TEAL, size=28, pad=0.14, stroke=2.8)
        term.box.set_fill(INK, 0.92)
        if term.width > 4.6:
            term.scale_to_fit_width(4.6)
        term.to_edge(LEFT, buff=0.60).to_edge(UP, buff=0.55)
        term.set_z_index(12)
        self.play(
            FadeIn(term),
            walk_track(mate_back, (frame, exam), dx=0.50, bob=0.050, steps=1, seconds=0.85),
            run_time=0.85,
        )

        self.at("can ease irritation")
        im4_relaxed_bg = pic_p4_relaxed_bg()
        crossfade_pic(
            self, im4_back, im4_relaxed_bg, run_time=0.12,
            extra=(irritation.animate.scale(0.45).set_opacity(0.25),),
        )
        self.play(
            FadeOut(irritation, run_time=0.65),
            walk_track(mate_back, (frame, exam), dx=0.30, bob=0.040, steps=1, seconds=0.65),
            run_time=0.65,
        )
        self.finish()


class S06Predict(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        im5 = pic_p5_corridor()
        heart5 = make_heart_glow(p5_heart_pt(im5), scale=P5_HEART_SCALE)
        branch, chips, prompt = prediction_ui(im5)
        self.add(im5, heart5)

        pivot = px(im5, 1139, 224)
        zoom = 1.13
        im5_zoomed = im5.copy().scale(zoom, about_point=pivot)

        # Subtle left-side viewpoint cue during the opening setup before the gaze fork enters.
        view_dot = Dot(p(-6.40, 0.35), radius=0.085, color=TEXT, fill_opacity=0.85)
        view_dot.set_z_index(10)
        view_cue = DashedLine(
            p(-6.28, 0.35), px(im5_zoomed, *P5_EYE_RIGHT_PX) + LEFT * 0.90,
            dash_length=0.22, dashed_ratio=0.42,
            color=TEXT, stroke_width=2.6, stroke_opacity=0.45,
        )
        view_cue.set_z_index(9)

        self.at("Now stand where", lead=0.0)
        self.play(
            im5.animate.scale(zoom, about_point=pivot),
            heart5.animate.scale(zoom, about_point=pivot),
            FadeIn(view_dot), Create(view_cue),
            run_time=2.10, rate_func=smooth,
        )
        self.play(heartbeat_glow(heart5, 1.45, 2, amp=0.36))

        self.at("wide eyes", lead=0.20)
        eye_focus, _ = make_eyes_capsule(im5, P5_EYE_RIGHT_PX, P5_EYE_LEFT_PX, stroke_w=4.0)
        self.play(
            FadeIn(eye_focus, run_time=0.40),
            heartbeat_glow(heart5, 0.75, 2, amp=0.38),
            run_time=0.75,
        )
        self.play(
            *[e.animate.scale(1.07) for e in eye_focus],
            rate_func=there_and_back, run_time=0.45,
        )

        self.at("before you saw the books")
        self.play(
            FadeOut(eye_focus, run_time=0.45),
            FadeOut(view_cue, run_time=0.45),
            FadeOut(view_dot, run_time=0.45),
            im5.animate.scale(1.0 / zoom, about_point=pivot),
            heart5.animate.scale(1.0 / zoom, about_point=pivot),
            run_time=1.45, rate_func=smooth,
        )

        self.at("look at the face")
        self.play(
            Create(branch[0]), Create(branch[1][0]), FadeIn(chips[0]), GrowArrow(branch[1][1]),
            run_time=0.90,
        )

        self.at("turn toward the sound")
        self.play(
            Create(branch[2][0]), FadeIn(chips[1]), GrowArrow(branch[2][1]),
            run_time=0.90,
        )

        self.at("Which would better", lead=0.45)
        prompt.box.set_fill(INK, 0.94)
        self.play(FadeIn(prompt, shift=UP * 0.10), run_time=0.70)

        self.at("why the student jumped")
        self.play(
            prompt.box.animate.set_fill("#3B4D66", 0.96),
            heartbeat_glow(heart5, 1.85, 2, amp=0.32),
            run_time=1.85,
        )
        self.finish()


class S07Think(NarratedScene):
    def construct(self):
        self.camera.background_color = SLATE
        im5 = pic_p5_corridor()
        heart5 = make_heart_glow(p5_heart_pt(im5), scale=P5_HEART_SCALE)
        branch, chips, prompt = prediction_ui(im5)
        self.add(im5, heart5, branch, chips, prompt)
        self.play(heartbeat_glow(heart5, max(0.2, self.narration_s - self.elapsed()), 4, amp=0.22))


class S08ReadingFaces(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        im5 = pic_p5_corridor()
        heart5 = make_heart_glow(p5_heart_pt(im5), scale=P5_HEART_SCALE)
        branch, chips, prompt = prediction_ui(im5)
        self.add(im5, heart5, branch, chips, prompt)

        self.at("Turn toward the sound", lead=0.0)
        self.play(
            FadeOut(prompt), FadeOut(chips[0]), FadeOut(branch[0]),
            FadeOut(branch[1]), FadeOut(branch[2][0]),
            branch[2][1].animate.shift(DR * 0.14),
            run_time=0.30,
        )
        self.play(FadeOut(branch[2][1]), FadeOut(chips[1]), run_time=0.25)
        im1 = pic("p1")
        heart1 = make_heart_glow(p1_heart_pt(im1), scale=P1_HEART_SCALE)
        crossfade_pic(self, im5, im1, run_time=0.14, extra=(FadeOut(heart5), FadeIn(heart1)))
        gaze_eye = px(im1, *CM_GAZE_ORIGIN_PX)
        face_pt = px(im1, *P1_EYE_RIGHT_PX)
        books_pt = px(im1, *L["p1"]["books_center"])
        source = books_frame(im1, "p1", color=TEXT, fill_opacity=0.0)
        gaze_turn = Arrow(
            gaze_eye, gaze_eye + 0.76 * (face_pt - gaze_eye),
            color=TEXT, stroke_width=4.8, buff=0, max_tip_length_to_length_ratio=0.14,
        )
        gaze_turn.set_z_index(8)
        gaze_books = make_occluded_books_gaze(
            im1, gaze_eye, books_pt, gap=0.18, stroke_width=4.8, z_index=8,
        )
        self.play(GrowArrow(gaze_turn, run_time=0.30))
        self.play(Transform(gaze_turn, gaze_books), run_time=0.60, rate_func=smooth)

        self.at("The books tell")
        self.play(Create(source), heartbeat_glow(heart1, 1.10, 2, amp=0.30), run_time=1.10)

        self.at("In studies of faces")
        im6 = pic("p6")
        story = make_story_card()
        tag = schematic()
        crossfade_pic(
            self, im1, im6, run_time=0.15,
            extra=(FadeOut(source), FadeOut(gaze_turn), FadeOut(heart1), FadeIn(tag)),
        )
        self.play(Create(story[0]), FadeIn(story[1]), run_time=0.85)

        self.at("the answer choices matter")
        option_frames = [p6_card_frame(im6, i, color=TEXT, stroke_width=4.2) for i in range(3)]
        self.play(
            LaggedStart(*[
                Succession(FadeIn(f, run_time=0.35), FadeOut(f, run_time=0.35))
                for f in option_frames
            ], lag_ratio=0.30),
            run_time=1.45,
        )

        self.at("adults in Papua")
        story_lbl = T("Story", size=32, color=TEXT).move_to(p(-4.85, 2.55))
        story_lbl.set_z_index(12)
        self.play(FadeIn(story_lbl, shift=UP * 0.10), run_time=0.70)

        self.at("matched photos to stories")
        happy_frame = p6_card_frame(im6, 2, color=TEXT, stroke_width=5.2)
        match_route = VMobject(stroke_color=TEXT, stroke_width=4.2, fill_opacity=0)
        match_route.set_points_as_corners([
            story[0].get_bottom(),
            p(-4.85, -2.42),
            p(happy_frame.get_center()[0], -2.42),
            happy_frame.get_bottom(),
        ])
        match_route.set_z_index(9)
        self.play(story[0].animate.set_stroke(TEXT, width=5.4), run_time=0.45)
        self.play(Create(match_route), Create(happy_frame), run_time=1.05)

        self.at("usually did better")
        better = T("Better than guessing", size=32, color=TEXT).move_to(p(0.55, -3.12))
        better.set_z_index(12)
        self.play(FadeIn(better, shift=UP * 0.10), run_time=0.95)

        self.at("Fear matches were", lead=0.60)
        self.play(
            FadeOut(better), FadeOut(match_route), FadeOut(happy_frame),
            story[0].animate.set_stroke(TEXT, width=2.8),
            run_time=0.45,
        )
        happy_tl = px(im6, *L["p6"]["card_happy_top_left"])
        happy_br = px(im6, *L["p6"]["card_happy_bottom_right"])
        happy_dim = Rectangle(
            width=abs(happy_br[0] - happy_tl[0]) + 0.10,
            height=abs(happy_tl[1] - happy_br[1]) + 0.10,
            stroke_width=0, fill_color=SLATE, fill_opacity=0.68,
        ).move_to(0.5 * (happy_tl + happy_br))
        happy_dim.set_z_index(7)
        fear_frame = p6_card_frame(im6, 0, color=CORAL, stroke_width=5.0)
        fear_lbl = T("Fear", size=32, color=CORAL).move_to(p(fear_frame.get_center()[0], 2.55))
        fear_lbl.set_z_index(12)
        self.play(FadeIn(happy_dim), Create(fear_frame), FadeIn(fear_lbl), run_time=0.72)

        self.at("when surprise was")
        surp_frame = p6_card_frame(im6, 1, color=CORAL, stroke_width=5.0)
        surp_lbl = T("Surprise", size=32, color=CORAL).move_to(p(surp_frame.get_center()[0], 2.55))
        surp_lbl.set_z_index(12)
        comparison = DoubleArrow(
            fear_lbl.get_right() + RIGHT * 0.18, surp_lbl.get_left() + LEFT * 0.18,
            buff=0.0, color=CORAL, stroke_width=4.6,
            tip_length=0.16, max_tip_length_to_length_ratio=0.22,
        )
        comparison.set_z_index(11)
        unreliable = T("Fear matches unreliable", size=32, color=TEXT).move_to(p(0.75, -3.12))
        unreliable.set_z_index(12)
        self.play(Create(surp_frame), FadeIn(surp_lbl), GrowFromCenter(comparison), run_time=0.80)
        self.play(FadeIn(unreliable, shift=UP * 0.10), run_time=0.65)
        self.finish()


class S09DisplayRules(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        im6 = pic("p6")
        im7 = pic("p7")
        self.add(im6)

        pivot = px(im7, *L["p7"]["chest_center"])
        zoom = 1.06
        gb_tl = px(im7, *L["p7"]["gift_box_top_left"])
        gb_br = px(im7, *L["p7"]["gift_box_bottom_right"])
        gb_c = 0.5 * (gb_tl + gb_br)
        gb_w = abs(gb_br[0] - gb_tl[0]) + 0.16
        gb_h = abs(gb_tl[1] - gb_br[1]) + 0.10
        if gb_c[1] - 0.5 * gb_h < -3.90:
            gb_c = p(gb_c[0], -3.90 + 0.5 * gb_h)
        gift_frame = RoundedRectangle(
            width=gb_w, height=gb_h, corner_radius=0.18,
            stroke_color=TEXT, stroke_width=3.0, stroke_opacity=0.82, fill_opacity=0.0,
        ).move_to(gb_c)
        gift_frame.set_z_index(6)

        rel_eye7 = px(im7, *L["p7"]["relative_eye_right"])
        st_eye7 = px(im7, *L["p7"]["eye_left"])
        rg_dir = (st_eye7 - rel_eye7) / float(np.linalg.norm(st_eye7 - rel_eye7))
        rel_gaze = Arrow(
            rel_eye7 + rg_dir * 0.34,
            rel_eye7 + 0.58 * (st_eye7 - rel_eye7),
            color=TEXT, stroke_width=4.4, stroke_opacity=0.78, buff=0,
            max_tip_length_to_length_ratio=0.16,
        )
        rel_gaze.set_z_index(9)

        self.at("A face can also", lead=0.0)
        crossfade_pic(self, im6, im7, run_time=0.15)
        self.play(im7.animate.scale(zoom, about_point=pivot), run_time=2.20, rate_func=smooth)

        self.at("Imagine opening")
        self.play(
            im7.animate.scale(1.0 / zoom, about_point=pivot),
            Create(gift_frame, run_time=0.75),
            run_time=0.85, rate_func=smooth,
        )
        ripple_ring(self, px(im7, *L["p7"]["sweater_center"]), TEXT, r0=0.26, r1=0.88, seconds=0.70, stroke_w=3.4)

        self.at("in front of family")
        self.play(GrowArrow(rel_gaze, run_time=0.85))

        self.at("smile politely", lead=0.15)
        im8 = pic_p8_polite_smile()
        crossfade_pic(self, im7, im8, run_time=0.12, extra=(FadeOut(gift_frame), FadeOut(rel_gaze)))

        self.at("despite feeling", lead=0.10)
        chest_pt = px(im8, *P8_CHEST_PX)
        disappoint = make_emotion_glow(chest_pt, width=1.02, height=0.80, color=VIOLET)
        feeling = boxed_label("Disappointment", VIOLET, size=26, pad=0.14, stroke=2.4)
        feeling.box.set_fill(INK, 0.92)
        feeling.move_to(p(-4.70, 2.55))
        feeling.set_z_index(12)
        feeling_dot = Dot(chest_pt, radius=0.08, color=VIOLET)
        feeling_dot.set_z_index(11)
        rail_x = -6.62
        feeling_leader = make_leader([
            chest_pt,
            p(rail_x, chest_pt[1]),
            p(rail_x, feeling.get_center()[1]),
            feeling.get_left(),
        ], color=VIOLET, width=3.0)
        self.play(
            FadeIn(disappoint, scale=0.72), FadeIn(feeling_dot), Create(feeling_leader),
            run_time=0.55,
        )
        self.play(FadeIn(feeling), run_time=0.22)

        self.at("Cultural display rules")
        rules = T("Display rules", size=38, color=TEXT).move_to(p(0.0, 3.05))
        rules.set_z_index(12)
        self.play(FadeIn(rules, shift=UP * 0.10), run_time=0.75)

        self.at("when where and how")
        st_eye = px(im8, *L["p8"]["eye_left"])
        rel_eye = px(im8, *L["p8"]["relative_eye_right"])
        g_dir = (rel_eye - st_eye) / float(np.linalg.norm(rel_eye - st_eye))
        gaze = Arrow(
            st_eye + g_dir * 0.22, rel_eye - g_dir * 0.42,
            color=TEXT, stroke_width=6.0, buff=0, max_tip_length_to_length_ratio=0.16,
        )
        gaze.set_z_index(10)
        self.play(GrowArrow(gaze), run_time=1.20)
        self.play(disappoint.animate.scale(1.08), rate_func=there_and_back, run_time=1.10)
        self.finish()


class S10GenderAndAudience(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        board = window(11.82, 5.71, 0.0, 0.08, color=TEXT, fill=INK, fill_opacity=0.96, stroke_width=2.8)
        board.set_z_index(2)

        small_badge = boxed_label("Audience", TEXT, size=28, pad=0.18, stroke=2.4)
        small_badge.box.set_fill(SLATE, 0.94)
        small_badge.move_to(p(0.0, 2.18)).align_to(p(5.45, 0.0), RIGHT)
        small_badge.set_z_index(12)

        wide_badge = boxed_label("New audience & setting", TEXT, size=28, pad=0.18, stroke=2.4)
        wide_badge.box.set_fill(SLATE, 0.94)
        wide_badge.move_to(p(0.0, 2.18)).align_to(p(5.45, 0.0), RIGHT)
        wide_badge.set_z_index(12)

        socialization = T("Gender socialization", size=40, color=TEXT, weight=SEMIBOLD).move_to(p(0.0, 0.42))
        socialization.set_z_index(12)
        soc_rule = Line(p(-2.60, -0.05), p(2.60, -0.05), color=CORAL, stroke_width=3.6, stroke_opacity=0.85)
        soc_rule.set_z_index(11)
        soc_sub = T("Learned expectations shaped by audience and setting", size=28, color=GREY).move_to(p(0.0, -0.62))
        soc_sub.set_z_index(12)
        intro_group = VGroup(socialization, soc_rule, soc_sub)

        axis_arrow = Arrow(
            p(-3.75, -1.68), p(3.75, -1.68),
            color=TEXT, stroke_width=3.2, buff=0, max_tip_length_to_length_ratio=0.045,
        )
        less_lbl = T("Less", size=28, color=TEXT).next_to(axis_arrow, LEFT, buff=0.22)
        more_lbl = T("More", size=28, color=TEXT).next_to(axis_arrow, RIGHT, buff=0.22)
        axis_group = VGroup(axis_arrow, less_lbl, more_lbl)
        axis_group.set_z_index(11)

        self.add(board)
        self.play(
            FadeIn(socialization, shift=UP * 0.08),
            Create(soc_rule),
            FadeIn(soc_sub, shift=UP * 0.08),
            FadeIn(small_badge, shift=UP * 0.10),
            run_time=0.65,
        )

        self.at("part of gender socialization")
        self.play(
            socialization.animate.scale(1.05),
            soc_rule.animate.set_stroke(CORAL, width=4.8, opacity=1.0),
            rate_func=there_and_back, run_time=0.95,
        )

        self.at("In many Western samples")
        heading = T("Sadness displayed", size=34, color=TEXT).move_to(p(-3.20, 2.18))
        heading.set_z_index(12)
        scope = T("Schematic", size=28, color=TEXT).move_to(p(4.55, -2.35))
        scope.set_z_index(12)
        self.play(
            FadeOut(intro_group, shift=UP * 0.12),
            FadeIn(heading), FadeIn(scope),
            GrowArrow(axis_arrow), FadeIn(less_lbl), FadeIn(more_lbl),
            run_time=0.85,
        )

        self.at("women and girls show")
        women = sadness_band(0.35, 0.56, True)
        men = sadness_band(-0.35, 0.06, False)
        women_label = T("Women and girls", size=29, color=CORAL).move_to(p(0.0, 1.52))
        women_label.set_z_index(12)
        men_label = T("Men and boys", size=29, color=CORAL).move_to(p(0.0, -0.92))
        men_label.set_z_index(12)
        self.play(GrowFromCenter(women), run_time=0.68)
        self.play(FadeIn(women_label), run_time=0.45)

        self.at("slightly more sadness")
        self.play(GrowFromCenter(men), run_time=0.75)
        self.play(FadeIn(men_label), run_time=0.52)

        self.at("The groups overlap")
        shared = window(5.98, 0.68, 0.0, 0.31, color=CORAL, fill=None, stroke_width=2.2)
        shared.set_stroke(CORAL, 2.2, opacity=0.85)
        shared.set_z_index(10)
        self.play(Create(shared), run_time=1.60)
        self.play(FadeOut(shared), run_time=0.50)

        self.at("Audience and setting")
        self.play(swap(small_badge, wide_badge, run_time=0.95))

        self.at("erase or reverse", lead=0.30)
        self.play(women.animate.shift(LEFT * 0.35), men.animate.shift(RIGHT * 0.35), run_time=0.48)

        self.at("reverse those differences", lead=0.15)
        self.play(women.animate.shift(LEFT * 0.45), men.animate.shift(RIGHT * 0.45), run_time=0.52)
        self.wait(0.55)
        im5 = pic_p5_corridor()
        heart5 = make_heart_glow(p5_heart_pt(im5), scale=P5_HEART_SCALE)
        self.play(
            FadeOut(women), FadeOut(men), FadeOut(women_label), FadeOut(men_label),
            FadeOut(axis_group), FadeOut(heading), FadeOut(scope), FadeOut(wide_badge),
            FadeOut(board),
            FadeIn(im5), FadeIn(heart5),
            run_time=0.75,
        )
        self.finish()


class S11Return(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        im5 = pic_p5_corridor()
        heart5 = make_heart_glow(p5_heart_pt(im5), scale=P5_HEART_SCALE)
        self.add(im5, heart5)

        self.at("Wide eyes can hint", lead=0.0)
        eye_focus, _ = make_eyes_capsule(im5, P5_EYE_RIGHT_PX, P5_EYE_LEFT_PX, stroke_w=4.0)
        self.play(FadeIn(eye_focus, run_time=0.50), heartbeat_glow(heart5, 1.45, 2, amp=0.34))

        self.at("The fallen books")
        im1 = pic("p1")
        heart1 = make_heart_glow(p1_heart_pt(im1), scale=P1_HEART_SCALE)
        books_box = books_frame(im1, "p1", color=TEXT, fill_opacity=0.0)
        crossfade_pic(self, im5, im1, run_time=0.14,
                      extra=(FadeOut(eye_focus), FadeOut(heart5), FadeIn(heart1)))
        self.play(Create(books_box), run_time=0.60)

        self.at("classmate understand")
        cm_eye1 = px(im1, *CM_GAZE_ORIGIN_PX)
        st_eye1 = px(im1, *P1_EYE_RIGHT_PX)
        books_pt1 = px(im1, *L["p1"]["books_center"])
        gaze_books1 = make_occluded_books_gaze(
            im1, cm_eye1, books_pt1, gap=0.18, stroke_width=4.4, z_index=8,
        )
        gaze = Arrow(
            cm_eye1, cm_eye1 + 0.76 * (st_eye1 - cm_eye1),
            color=TEXT, stroke_width=5.0, buff=0, max_tip_length_to_length_ratio=0.15,
        )
        gaze.set_z_index(8)
        self.play(GrowArrow(gaze_books1), run_time=0.60)
        self.play(GrowArrow(gaze), run_time=0.65)
        self.play(heartbeat_glow(heart1, 1.15, 2, amp=0.38))

        self.at("Inside the student")
        self.play(
            FadeOut(gaze, run_time=0.40), FadeOut(gaze_books1, run_time=0.40),
            heartbeat_glow(heart1, 1.05, 3, amp=0.50),
        )

        self.at("heart slows as")
        # Hold braced posture while the fast pulse visibly begins to decelerate.
        self.play(heartbeat_glow(heart1, 0.85, 1, amp=0.24))

        self.at("noise makes sense", lead=0.20)
        im2 = pic_p2_aligned()
        heart2_pos = p2_pt(im2, "heart")
        mid_heart = make_heart_glow(heart2_pos, scale=0.72, color=GOLD, dim=0.70)
        calm_heart = make_heart_glow(heart2_pos, scale=0.58, color=GOLD, dim=0.36)
        safe_box = books_frame(im2, "p2", color=TEAL, fill_opacity=0.20)
        safe_lbl = make_safe_label(safe_box)
        crossfade_pic(
            self, im1, im2, run_time=0.12,
            extra=(Transform(heart1, mid_heart, run_time=0.12),),
        )
        self.play(
            ReplacementTransform(books_box, safe_box),
            FadeIn(safe_lbl, shift=UP * 0.10),
            Transform(heart1, calm_heart),
            run_time=0.70,
        )
        self.play(heartbeat_glow(heart1, 0.95, 1, amp=0.10))

        self.at("To read the response")
        # Cleanly framed inside all four 16:9 margins (x in [-3.55, +4.85], y in [-3.78, +3.28]).
        setting_box = window(8.40, 7.06, 0.65, -0.25, color=TEAL, fill=None, stroke_width=3.8)
        setting_box.set_z_index(6)
        self.play(FadeOut(safe_lbl, run_time=0.35), ReplacementTransform(safe_box, setting_box, run_time=1.45))

        self.at("back in their setting")
        eye_origin = px(im2, *CM_GAZE_ORIGIN_PX)
        frame_left_x = float(setting_box.get_left()[0])
        cone_top = p(frame_left_x, setting_box.get_top()[1] - 0.12)
        cone_bot = p(frame_left_x, setting_box.get_bottom()[1] + 0.12)
        gaze_cone = make_feathered_gaze_wedge(
            eye_origin,
            angle_of_vector(cone_bot - eye_origin),
            angle_of_vector(cone_top - eye_origin),
            radii=(1.0, 1.8, 2.6, 3.6),
            color=TEXT, layer_opacity=0.025,
        )
        gaze_rays = VGroup(
            Line(eye_origin, cone_top, color=TEXT, stroke_width=2.2, stroke_opacity=0.52),
            Line(eye_origin, cone_bot, color=TEXT, stroke_width=2.2, stroke_opacity=0.52),
        )
        gaze_rays.set_z_index(7)
        gaze_to_student = Arrow(
            eye_origin, p(frame_left_x - 0.08, 1.55),
            color=TEXT, stroke_width=4.4, buff=0, max_tip_length_to_length_ratio=0.18,
        )
        gaze_to_student.set_z_index(8)
        gaze_to_books = Arrow(
            eye_origin, p(frame_left_x - 0.08, -0.35),
            color=TEXT, stroke_width=4.2, buff=0, max_tip_length_to_length_ratio=0.16,
        )
        gaze_to_books.set_z_index(8)
        self.play(
            FadeIn(gaze_cone, run_time=0.80),
            Create(gaze_rays, run_time=0.80),
            GrowArrow(gaze_to_student, run_time=0.80),
            GrowArrow(gaze_to_books, run_time=0.80),
            heartbeat_glow(heart1, 1.15, 1, amp=0.10),
        )
        self.finish()


class S12End(EndCard):
    LINE = "Emotion links body, judgment and expression; read each in context."
