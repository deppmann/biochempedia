"""Steady Breath, Steady Hand — finished illustrations with calibrated anatomical overlays.

Colour map: BLUE lungs and breaths, RED heart and vessels, GOLD brain and
nerves, TEAL and ORANGE tracing markers, GREEN tape, GREY lane boundaries.
The paper lanes use the lesson's dimensions. Traces and timer sweeps are
schematic demonstrations. The observation chart leaves all results open.
"""

import json
import sys
from pathlib import Path
from types import SimpleNamespace

# head_overlays lives in explainers/_pipeline (render.py runs with PYTHONPATH=_pipeline)
from head_overlays import brain_shape, body_brain_path

from bp_parts import *
from bp_style import EndCard

SLATE = "#29303C"
SLATE_CARD = "#212A36"
DESK = "#32485A"
PAPER = "#F4F5F3"
PAPER_INK = "#334358"
ORANGE_MARKER = "#F0A360"
DEEP_RED = "#B5444A"

IMG_DIR = Path(__file__).resolve().parent / "img"
L = json.load(open(Path(__file__).resolve().parent / "redo/landmarks.json"))

PREDICTION = "Chest only, or wrist too?"
PAPER_AT = (2.04, -0.22, 0)
PAPER_DETAIL_AT = (0.0, -0.30, 0)

# Calm push-in pivot and scale for S02BreathingAndHeart (keeps whole head and right third clear).
S02_ZOOM = 1.20
S02_PIVOT = np.array([-4.5, 2.80, 0.0])

_CACHED_ARRAYS = {}


def _lerp_px(p0, p1, t):
    """Linearly interpolate between two landmark pixel points."""
    return (p0[0] + (p1[0] - p0[0]) * t, p0[1] + (p1[1] - p0[1]) * t)


def _fg_soft(arr, lo=10.0, hi=24.0):
    """Soft [0, 1] foreground alpha against the flat dark-slate background."""
    bg = arr[0, 0, :3].astype(np.float32)
    diff = arr[..., :3].astype(np.float32) - bg
    dist = np.sqrt((diff * diff).sum(axis=-1))
    return np.clip((dist - lo) / (hi - lo), 0.0, 1.0)


def _shift_array(arr, dx, dy, fill_zero=False):
    """Shift an (H, W, C) image array by integer pixels (dx right, dy down)."""
    H, W = arr.shape[:2]
    if dx == 0 and dy == 0:
        return arr.copy()
    out = np.zeros_like(arr) if fill_zero else np.broadcast_to(arr[0, 0], arr.shape).copy()
    sx0, sx1 = max(0, -dx), min(W, W - dx)
    sy0, sy1 = max(0, -dy), min(H, H - dy)
    dx0, dy0 = max(0, dx), max(0, dy)
    if sx1 > sx0 and sy1 > sy0:
        out[dy0:dy0 + (sy1 - sy0), dx0:dx0 + (sx1 - sx0)] = arr[sy0:sy1, sx0:sx1]
    return out


def _poly_mask(H, W, poly_uv):
    """Return a boolean (H, W) mask for pixels inside a normalized (u, v) polygon."""
    pxs = [u * W for u, _ in poly_uv]
    pys = [v * H for _, v in poly_uv]
    bx0, bx1 = max(0, int(min(pxs)) - 1), min(W - 1, int(max(pxs)) + 1)
    by0, by1 = max(0, int(min(pys)) - 1), min(H - 1, int(max(pys)) + 1)
    mask = np.zeros((H, W), dtype=bool)
    if bx1 <= bx0 or by1 <= by0:
        return mask
    gy, gx = np.mgrid[by0:by1 + 1, bx0:bx1 + 1]
    inside = np.zeros(gx.shape, dtype=bool)
    n = len(poly_uv)
    for i in range(n):
        x1p, y1p = pxs[i], pys[i]
        x2p, y2p = pxs[(i + 1) % n], pys[(i + 1) % n]
        cond = (y1p > gy) != (y2p > gy)
        x_int = (x2p - x1p) * (gy - y1p) / ((y2p - y1p) + 1e-12) + x1p
        inside ^= cond & (gx < x_int)
    mask[by0:by1 + 1, bx0:bx1 + 1] = inside
    return mask


def _warp_part(src, mask, pivot_src, pivot_dst, angle_deg, canvas, darken=1.0):
    """Rotate and translate a masked foreground limb cleanly onto canvas with bilinear sampling."""
    H, W = src.shape[:2]
    ys_m, xs_m = np.nonzero(mask > 0.01)
    if ys_m.size == 0:
        return
    px_s, py_s = pivot_src
    px_d, py_d = pivot_dst
    rad = np.deg2rad(angle_deg)
    ca, sa = np.cos(rad), np.sin(rad)

    corners_x = np.array([xs_m.min(), xs_m.max(), xs_m.min(), xs_m.max()], dtype=np.float64) - px_s
    corners_y = np.array([ys_m.min(), ys_m.min(), ys_m.max(), ys_m.max()], dtype=np.float64) - py_s
    dst_cx = px_d + corners_x * ca + corners_y * sa
    dst_cy = py_d - corners_x * sa + corners_y * ca
    x0 = max(0, int(np.floor(dst_cx.min())) - 3)
    x1 = min(W - 1, int(np.ceil(dst_cx.max())) + 3)
    y0 = max(0, int(np.floor(dst_cy.min())) - 3)
    y1 = min(H - 1, int(np.ceil(dst_cy.max())) + 3)
    if x1 <= x0 or y1 <= y0:
        return

    gy, gx = np.mgrid[y0:y1 + 1, x0:x1 + 1]
    du = gx.astype(np.float64) - px_d
    dv = gy.astype(np.float64) - py_d
    xs = px_s + du * ca - dv * sa
    ys = py_s + du * sa + dv * ca
    valid = (xs >= 0.0) & (xs <= W - 2.0) & (ys >= 0.0) & (ys <= H - 2.0)

    x_fl = np.floor(xs).astype(np.int32)
    y_fl = np.floor(ys).astype(np.int32)
    fx = (xs - x_fl).astype(np.float32)
    fy = (ys - y_fl).astype(np.float32)
    x_cl = np.clip(x_fl, 0, W - 2)
    y_cl = np.clip(y_fl, 0, H - 2)

    w00 = (1.0 - fx) * (1.0 - fy)
    w10 = fx * (1.0 - fy)
    w01 = (1.0 - fx) * fy
    w11 = fx * fy

    mask_f = mask.astype(np.float32)
    alpha = (
        mask_f[y_cl, x_cl] * w00
        + mask_f[y_cl, x_cl + 1] * w10
        + mask_f[y_cl + 1, x_cl] * w01
        + mask_f[y_cl + 1, x_cl + 1] * w11
    )
    alpha = np.where(valid, alpha, 0.0)

    pm = src[..., :3].astype(np.float32) * mask_f[..., None]
    rgb_pm = (
        pm[y_cl, x_cl] * w00[..., None]
        + pm[y_cl, x_cl + 1] * w10[..., None]
        + pm[y_cl + 1, x_cl] * w01[..., None]
        + pm[y_cl + 1, x_cl + 1] * w11[..., None]
    )
    rgb = rgb_pm / np.maximum(alpha[..., None], 1e-4)

    dst = canvas[y0:y1 + 1, x0:x1 + 1, :3].astype(np.float32)
    blended = rgb * float(darken) * alpha[..., None] + dst * (1.0 - alpha[..., None])
    canvas[y0:y1 + 1, x0:x1 + 1, :3] = np.clip(np.round(blended), 0, 255).astype(np.uint8)


def _build_p3():
    """Synthesize a clean right-knee-up opposite-stride marching pose with intact sneakers and pumping fist."""
    if "p3" in _CACHED_ARRAYS:
        return _CACHED_ARRAYS["p3"]
    p1 = ImageMobject(str(IMG_DIR / "p1.png")).pixel_array.copy()
    p2 = ImageMobject(str(IMG_DIR / "p2.png")).pixel_array.copy()
    H, W = p1.shape[:2]

    fg1_a = _fg_soft(p1, 12.0, 26.0)
    shoe1_a = _fg_soft(p1, 8.0, 20.0)
    fg1 = fg1_a > 0.35
    r1, g1, b1 = p1[..., 0].astype(np.int32), p1[..., 1].astype(np.int32), p1[..., 2].astype(np.int32)
    is_shirt1 = fg1 & (g1 > r1 + 6) & (b1 > r1 + 4)
    is_skin1 = fg1 & (r1 - b1 > 28) & (r1 > g1 + 10) & (r1 > 105)

    fg2_a = _fg_soft(p2, 8.0, 20.0)
    fg2 = fg2_a > 0.35
    r2, g2, b2 = p2[..., 0].astype(np.int32), p2[..., 1].astype(np.int32), p2[..., 2].astype(np.int32)
    is_shirt2 = fg2 & (g2 > r2 + 6) & (b2 > r2 + 4)

    yy, xx = np.mgrid[0:H, 0:W]
    uu = xx / float(W)
    vv = yy / float(H)

    canvas = np.broadcast_to(p1[0, 0], p1.shape).copy()

    # Subtle ground shadow under the planted far (left) shoe.
    shadow_m = (uu >= 0.265) & (uu <= 0.375) & (vv >= 0.905) & (vv <= 0.975) & (fg1_a < 0.25)
    canvas[shadow_m] = p1[shadow_m]

    # 1. Far (left) arm swung cleanly back behind the torso.
    far_arm_a = fg1_a * (is_skin1 & (uu >= 0.312) & (uu <= 0.365) & (vv >= 0.345) & (vv <= 0.615)).astype(np.float32)
    _warp_part(p1, far_arm_a, (0.320 * W, 0.355 * H), (0.318 * W, 0.355 * H), -18.0, canvas, darken=0.93)

    # 2. Planted far (left) leg straight on floor with 100% intact light-grey sneaker (no skin subtraction on shoe).
    far_leg_poly = _poly_mask(H, W, [
        (0.274, 0.525),
        (0.320, 0.525),
        (0.324, 0.630),
        (0.368, 0.850),
        (0.368, 0.968),
        (0.270, 0.968),
        (0.274, 0.560),
    ])
    far_pants_a = fg1_a * (far_leg_poly & (vv < 0.868) & (~(is_skin1 & (vv < 0.620)))).astype(np.float32)
    far_shoe_a = shoe1_a * (far_leg_poly & (vv >= 0.868)).astype(np.float32)
    _warp_part(p1, far_pants_a, (0.300 * W, 0.700 * H), (0.300 * W, 0.700 * H), 0.0, canvas, darken=0.86)
    _warp_part(p1, far_shoe_a, (0.310 * W, 0.910 * H), (0.310 * W, 0.910 * H), 0.0, canvas, darken=0.97)

    # 3. Head, neck, torso, both sleeves, and upper pelvis (preserving dark outlines cleanly).
    torso_region = (
        (vv < 0.250)
        | (is_shirt1 & (vv <= 0.528))
        | ((vv >= 0.495) & (vv <= 0.550) & (uu >= 0.226) & (uu <= 0.320) & (~is_skin1))
        | ((uu >= 0.200) & (uu <= 0.335) & (vv >= 0.240) & (vv <= 0.525) & (~is_skin1)
           & ((uu >= 0.226) | (vv <= 0.375)))
    )
    torso_a = fg1_a * torso_region.astype(np.float32)
    canvas[..., :3] = np.clip(
        np.round(
            p1[..., :3].astype(np.float32) * torso_a[..., None]
            + canvas[..., :3].astype(np.float32) * (1.0 - torso_a[..., None])
        ),
        0, 255,
    ).astype(np.uint8)

    # Align torso/head to p2's head centroid and blend in p2's energetic smiling head.
    head1 = fg1 & (vv < 0.22)
    head2 = fg2 & (vv < 0.22)
    dx = int(round(xx[head2].mean() - xx[head1].mean()))
    dy = int(round(yy[head2].mean() - yy[head1].mean()))
    canvas = _shift_array(canvas, dx, dy)

    head_blend = np.clip((0.232 - vv) / (0.232 - 0.218), 0.0, 1.0) * (uu <= 0.315)
    t = head_blend[..., None]
    canvas[..., :3] = np.clip(
        np.round(p2[..., :3] * t + canvas[..., :3] * (1.0 - t)), 0, 255
    ).astype(np.uint8)

    # 4. Lifted near (right) leg from p2 layered cleanly in front of the darker planted far leg
    #    with 100% intact sneaker and clean anti-aliased edges.
    lifted_poly = _poly_mask(H, W, [
        (0.205, 0.470),
        (0.205, 0.540),
        (0.242, 0.555),
        (0.292, 0.530),
        (0.302, 0.520),
        (0.296, 0.640),
        (0.288, 0.680),
        (0.305, 0.728),
        (0.388, 0.728),
        (0.378, 0.418),
        (0.275, 0.418),
    ])
    lifted_leg_a = fg2_a * (lifted_poly & (~is_shirt2)).astype(np.float32)
    _warp_part(p2, lifted_leg_a, (0.245 * W, 0.495 * H), (0.236 * W, 0.510 * H), 6.0, canvas)

    # 5. Near (right) arm pumping forward-up with p2's clean clenched marching fist (never open palm).
    near_arm_skin = is_skin1 & (uu <= 0.236) & (vv >= 0.340) & (vv <= 0.455)
    sx, sy = 0.218 * W, 0.355 * H
    ex, ey = 0.211 * W, 0.435 * H
    in_elb = ((xx - ex) ** 2 + (yy - ey) ** 2) <= (0.013 * W) ** 2
    near_upper_a = fg1_a * (near_arm_skin & ((yy <= ey) | in_elb)).astype(np.float32)

    rad_u = np.deg2rad(14.0)
    ex_d = (sx + dx) + (ex - sx) * np.cos(rad_u) + (ey - sy) * np.sin(rad_u)
    ey_d = (sy + dy) - (ex - sx) * np.sin(rad_u) + (ey - sy) * np.cos(rad_u)
    _warp_part(p1, near_upper_a, (sx, sy), (sx + dx, sy + dy), 14.0, canvas)

    # Re-lay near sleeve cuff cleanly over the shoulder/upper arm.
    near_sleeve_a = fg1_a * (is_shirt1 & (uu <= 0.244) & (vv <= 0.375)).astype(np.float32)
    _warp_part(p1, near_sleeve_a, (sx, sy), (sx + dx, sy + dy), 0.0, canvas)

    # Attach p2's clenched marching forearm + fist pumping forward-up from near elbow.
    fist_poly = _poly_mask(H, W, [
        (0.304, 0.365),
        (0.316, 0.388),
        (0.342, 0.385),
        (0.362, 0.295),
        (0.362, 0.228),
        (0.318, 0.228),
        (0.314, 0.290),
        (0.310, 0.338),
    ])
    fist_fore_a = fg2_a * (fist_poly & (~is_shirt2)).astype(np.float32)
    _warp_part(p2, fist_fore_a, (0.320 * W, 0.362 * H), (ex_d, ey_d), -26.0, canvas)

    _CACHED_ARRAYS["p3"] = canvas
    return canvas


def _build_p_gentle(side="left"):
    """Synthesize a clean low-knee gentle marching pose from p1 with intact sneakers and relaxed arms."""
    key = f"p_gentle_{side}"
    if key in _CACHED_ARRAYS:
        return _CACHED_ARRAYS[key]
    p1 = ImageMobject(str(IMG_DIR / "p1.png")).pixel_array.copy()
    H, W = p1.shape[:2]

    fg1_a = _fg_soft(p1, 11.0, 24.0)
    shoe1_a = _fg_soft(p1, 8.0, 19.0)
    fg1 = fg1_a > 0.35
    r1, g1, b1 = p1[..., 0].astype(np.int32), p1[..., 1].astype(np.int32), p1[..., 2].astype(np.int32)
    is_shirt1 = fg1 & (g1 > r1 + 6) & (b1 > r1 + 4)
    is_skin1 = fg1 & (r1 - b1 > 28) & (r1 > g1 + 10) & (r1 > 105)

    yy, xx = np.mgrid[0:H, 0:W]
    uu = xx / float(W)
    vv = yy / float(H)

    canvas = np.broadcast_to(p1[0, 0], p1.shape).copy()

    near_leg_poly = _poly_mask(H, W, [
        (0.226, 0.525),
        (0.276, 0.525),
        (0.270, 0.620),
        (0.270, 0.968),
        (0.195, 0.968),
        (0.200, 0.620),
        (0.224, 0.555),
    ])
    far_leg_poly = _poly_mask(H, W, [
        (0.274, 0.525),
        (0.320, 0.525),
        (0.324, 0.630),
        (0.368, 0.850),
        (0.368, 0.968),
        (0.270, 0.968),
        (0.274, 0.560),
    ])
    leg_alpha = np.where(vv >= 0.865, shoe1_a, fg1_a)
    near_leg_a = leg_alpha * (near_leg_poly & (~(is_skin1 & (vv < 0.620)))).astype(np.float32)
    far_leg_a = leg_alpha * (far_leg_poly & (~(is_skin1 & (vv < 0.620)))).astype(np.float32)

    torso_region = (
        (vv < 0.250)
        | (is_shirt1 & (vv <= 0.528))
        | ((vv >= 0.495) & (vv <= 0.548) & (uu >= 0.226) & (uu <= 0.320) & (~is_skin1))
        | ((uu >= 0.200) & (uu <= 0.335) & (vv >= 0.240) & (vv <= 0.525) & (~is_skin1)
           & ((uu >= 0.226) | (vv <= 0.375)))
    )
    torso_a = fg1_a * torso_region.astype(np.float32)

    near_arm_a = fg1_a * (
        is_skin1 & (uu <= 0.236) & (vv >= 0.340) & (vv <= 0.615)
        & ((vv < 0.495) | (uu <= 0.226))
    ).astype(np.float32)
    far_arm_a = fg1_a * (
        is_skin1 & (uu >= 0.312) & (uu <= 0.365) & (vv >= 0.345) & (vv <= 0.615)
    ).astype(np.float32)
    near_sleeve_a = fg1_a * (is_shirt1 & (uu <= 0.244) & (vv <= 0.375)).astype(np.float32)
    far_sleeve_a = fg1_a * (is_shirt1 & (uu >= 0.300) & (vv <= 0.375)).astype(np.float32)

    if side == "left":
        # Ground shadow under planted near (right) shoe.
        shadow_m = (uu >= 0.190) & (uu <= 0.275) & (vv >= 0.915) & (vv <= 0.975) & (fg1_a < 0.25)
        canvas[shadow_m] = p1[shadow_m]

        # Far arm swings gently back behind torso.
        _warp_part(p1, far_arm_a, (0.320 * W, 0.355 * H), (0.318 * W, 0.355 * H), -10.0, canvas, darken=0.95)

        # Far (left) leg gently lifted with low knee and intact sneaker.
        hlx, hly = 0.296 * W, 0.535 * H
        klx, kly = 0.302 * W, 0.745 * H
        in_kl = ((xx - klx) ** 2 + (yy - kly) ** 2) <= (0.022 * W) ** 2
        far_thigh = far_leg_a * ((yy <= kly) | in_kl).astype(np.float32)
        far_shin = far_leg_a * ((yy >= kly) | in_kl).astype(np.float32)
        rad_t = np.deg2rad(30.0)
        hl_dy = -0.022 * H
        kl_dx = hlx + (klx - hlx) * np.cos(rad_t) + (kly - hly) * np.sin(rad_t)
        kl_dy = (hly + hl_dy) - (klx - hlx) * np.sin(rad_t) + (kly - hly) * np.cos(rad_t)
        _warp_part(p1, far_thigh, (hlx, hly), (hlx, hly + hl_dy), 30.0, canvas, darken=0.95)
        _warp_part(p1, far_shin, (klx, kly), (kl_dx, kl_dy), -14.0, canvas, darken=0.97)

        # Planted near (right) leg stays straight on floor.
        _warp_part(p1, near_leg_a, (0.240 * W, 0.720 * H), (0.240 * W, 0.720 * H), 0.0, canvas)

        # Torso + head on top of hips.
        canvas[..., :3] = np.clip(
            np.round(
                p1[..., :3].astype(np.float32) * torso_a[..., None]
                + canvas[..., :3].astype(np.float32) * (1.0 - torso_a[..., None])
            ),
            0, 255,
        ).astype(np.uint8)

        # Near arm swings gently forward at child's side.
        _warp_part(p1, near_arm_a, (0.218 * W, 0.355 * H), (0.218 * W, 0.355 * H), 10.0, canvas)
        _warp_part(p1, near_sleeve_a, (0.218 * W, 0.355 * H), (0.218 * W, 0.355 * H), 0.0, canvas)
    else:
        # Ground shadow under planted far (left) shoe.
        shadow_m = (uu >= 0.268) & (uu <= 0.375) & (vv >= 0.905) & (vv <= 0.975) & (fg1_a < 0.25)
        canvas[shadow_m] = p1[shadow_m]

        # Far arm swings gently forward.
        _warp_part(p1, far_arm_a, (0.320 * W, 0.355 * H), (0.320 * W, 0.355 * H), 10.0, canvas, darken=0.96)

        # Planted far (left) leg straight on floor (slightly shaded behind lifted near leg).
        far_pants_a = far_leg_a * (vv < 0.865).astype(np.float32)
        far_shoe_a = far_leg_a * (vv >= 0.865).astype(np.float32)
        _warp_part(p1, far_pants_a, (0.300 * W, 0.700 * H), (0.300 * W, 0.700 * H), 0.0, canvas, darken=0.92)
        _warp_part(p1, far_shoe_a, (0.310 * W, 0.910 * H), (0.310 * W, 0.910 * H), 0.0, canvas, darken=0.98)

        # Torso + head.
        canvas[..., :3] = np.clip(
            np.round(
                p1[..., :3].astype(np.float32) * torso_a[..., None]
                + canvas[..., :3].astype(np.float32) * (1.0 - torso_a[..., None])
            ),
            0, 255,
        ).astype(np.uint8)
        _warp_part(p1, far_sleeve_a, (0.320 * W, 0.355 * H), (0.320 * W, 0.355 * H), 0.0, canvas)

        # Near (right) leg gently lifted in front with low knee and intact sneaker.
        hrx, hry = 0.246 * W, 0.535 * H
        krx, kry = 0.237 * W, 0.745 * H
        in_kr = ((xx - krx) ** 2 + (yy - kry) ** 2) <= (0.022 * W) ** 2
        near_thigh = near_leg_a * ((yy <= kry) | in_kr).astype(np.float32)
        near_shin = near_leg_a * ((yy >= kry) | in_kr).astype(np.float32)
        rad_t = np.deg2rad(28.0)
        hr_dy = -0.022 * H
        kr_dx = hrx + (krx - hrx) * np.cos(rad_t) + (kry - hry) * np.sin(rad_t)
        kr_dy = (hry + hr_dy) - (krx - hrx) * np.sin(rad_t) + (kry - hry) * np.cos(rad_t)
        _warp_part(p1, near_thigh, (hrx, hry), (hrx, hry + hr_dy), 28.0, canvas)
        _warp_part(p1, near_shin, (krx, kry), (kr_dx, kr_dy), -16.0, canvas)

        # Re-lay lower shirt hem cleanly over lifted hip.
        hem_a = fg1_a * (is_shirt1 & (vv >= 0.450) & (vv <= 0.530)).astype(np.float32)
        canvas[..., :3] = np.clip(
            np.round(
                p1[..., :3].astype(np.float32) * hem_a[..., None]
                + canvas[..., :3].astype(np.float32) * (1.0 - hem_a[..., None])
            ),
            0, 255,
        ).astype(np.uint8)

        # Near arm swings gently back at child's side.
        _warp_part(p1, near_arm_a, (0.218 * W, 0.355 * H), (0.218 * W, 0.355 * H), -10.0, canvas)
        _warp_part(p1, near_sleeve_a, (0.218 * W, 0.355 * H), (0.218 * W, 0.355 * H), 0.0, canvas)

    _CACHED_ARRAYS[key] = canvas
    return canvas


def _build_p5_relaxed():
    """Return p5 with the extended left arm resting naturally down at the child's side."""
    if "p5_relaxed" in _CACHED_ARRAYS:
        return _CACHED_ARRAYS["p5_relaxed"]
    p5 = ImageMobject(str(IMG_DIR / "p5.png")).pixel_array.copy()
    H, W = p5.shape[:2]
    fg5_a = _fg_soft(p5, 10.0, 22.0)
    fg5 = fg5_a > 0.35
    r5, g5, b5 = p5[..., 0].astype(np.int32), p5[..., 1].astype(np.int32), p5[..., 2].astype(np.int32)
    is_shirt5 = fg5 & (g5 > r5 + 4) & (b5 > r5 + 2)

    yy, xx = np.mgrid[0:H, 0:W]
    uu = xx / float(W)
    vv = yy / float(H)

    # Clean cuff line separating the left sleeve (above/left) from the extended bare arm (below/right).
    below_cuff = (0.045 * (vv - 0.628) + 0.043 * (uu - 0.316)) > 0.0

    canvas = p5.copy()
    # Erase the horizontally extended bare left arm and hand cleanly to the flat dark-slate background.
    clear_ext = (uu >= 0.316) & (~is_shirt5) & ((uu >= 0.365) | (below_cuff & (vv >= 0.500)))
    canvas[clear_ext] = p5[0, 0]

    # Sample the smooth straight middle cylinder of p5's forearm (no bent-elbow notch) and tile
    # collinearly with soft alpha feathering from inside the sleeve cuff cleanly past the bottom edge.
    seg_base = fg5_a * ((~is_shirt5) & (vv >= 0.580) & (vv <= 0.735)).astype(np.float32)
    seg_a = (
        seg_base
        * np.clip((uu - 0.412) / 0.014, 0.0, 1.0)
        * np.clip((0.494 - uu) / 0.014, 0.0, 1.0)
    )
    src_anchor = (0.415 * W, 0.668 * H)
    # Vector (0.415, 0.668) -> (0.490, 0.630) rotated by -98.9 deg steps (+0.0095*W, +0.1376*H) (+7 deg).
    for k in range(4):
        dst_x = (0.336 + k * 0.75 * 0.0095) * W
        dst_y = (0.600 + k * 0.75 * 0.1376) * H
        _warp_part(p5, seg_a, src_anchor, (dst_x, dst_y), -98.9, canvas)

    # Re-lay the left sleeve (including its dark cuff outline) cleanly over the top of the hanging arm.
    sleeve_region = (uu >= 0.295) & (uu <= 0.368) & (vv >= 0.450) & (vv <= 0.635) & (~below_cuff)
    sleeve_a = fg5_a * sleeve_region.astype(np.float32)
    canvas[..., :3] = np.clip(
        np.round(
            p5[..., :3].astype(np.float32) * sleeve_a[..., None]
            + canvas[..., :3].astype(np.float32) * (1.0 - sleeve_a[..., None])
        ),
        0, 255,
    ).astype(np.uint8)

    _CACHED_ARRAYS["p5_relaxed"] = canvas
    return canvas


def _p6_aligned():
    """Return (aligned_p6, dx_px, dy_px) locking p6 torso and extended left arm to p5."""
    if "p6_aligned" in _CACHED_ARRAYS:
        return _CACHED_ARRAYS["p6_aligned"]
    p5 = ImageMobject(str(IMG_DIR / "p5.png")).pixel_array.copy()
    p6 = ImageMobject(str(IMG_DIR / "p6.png")).pixel_array.copy()
    H, W = p5.shape[:2]

    # Match strictly on static regions shared identically by p5 and p6 (lower torso/waist,
    # left shoulder/sleeve, and extended left palm/fingers) so downward gaze cannot pull torso off-register.
    regions = [
        (int(0.76 * H), int(0.96 * H), int(0.12 * W), int(0.34 * W)),
        (int(0.44 * H), int(0.58 * H), int(0.27 * W), int(0.37 * W)),
        (int(0.48 * H), int(0.68 * H), int(0.50 * W), int(0.65 * W)),
    ]
    g5 = p5[..., :3].mean(axis=-1)
    g6 = p6[..., :3].mean(axis=-1)

    def _err(dx, dy, step):
        tot, cnt = 0.0, 0
        for y0, y1, x0, x1 in regions:
            sy0 = max(0, y0 - dy)
            sy1 = min(H, y1 - dy)
            sx0 = max(0, x0 - dx)
            sx1 = min(W, x1 - dx)
            dy0 = sy0 + dy
            dx0 = sx0 + dx
            if sy1 <= sy0 or sx1 <= sx0 or dy0 < 0 or dx0 < 0 or dy0 + (sy1 - sy0) > H or dx0 + (sx1 - sx0) > W:
                continue
            d = np.abs(
                g5[dy0:dy0 + (sy1 - sy0):step, dx0:dx0 + (sx1 - sx0):step]
                - g6[sy0:sy1:step, sx0:sx1:step]
            )
            tot += float(d.sum())
            cnt += int(d.size)
        return tot / max(cnt, 1)

    best_dx, best_dy, best_err = 0, 0, 1e18
    for dy in range(-12, 13, 2):
        for dx in range(-12, 13, 2):
            err = _err(dx, dy, 2)
            if err < best_err:
                best_err, best_dx, best_dy = err, dx, dy

    c_dx, c_dy = best_dx, best_dy
    for dy in range(c_dy - 2, c_dy + 3):
        for dx in range(c_dx - 2, c_dx + 3):
            err = _err(dx, dy, 1)
            if err < best_err:
                best_err, best_dx, best_dy = err, dx, dy

    aligned_p6 = _shift_array(p6, best_dx, best_dy)
    bundle = (aligned_p6, best_dx, best_dy)
    _CACHED_ARRAYS["p6_aligned"] = bundle
    return bundle


def picture(path_or_id):
    if path_or_id == "p3":
        im = ImageMobject(_build_p3())
    elif path_or_id == "p_gentle_l":
        im = ImageMobject(_build_p_gentle("left"))
    elif path_or_id == "p_gentle_r":
        im = ImageMobject(_build_p_gentle("right"))
    elif path_or_id == "p5_relaxed":
        im = ImageMobject(_build_p5_relaxed())
    elif path_or_id == "p6":
        aligned_p6, _, _ = _p6_aligned()
        im = ImageMobject(aligned_p6)
    else:
        p = Path(path_or_id)
        if not p.suffix:
            p = IMG_DIR / f"{path_or_id}.png"
        elif not p.is_absolute() and not p.exists():
            p = IMG_DIR.parent / p
        im = ImageMobject(str(p))
    im.scale_to_fit_width(config.frame_width)
    if im.height < config.frame_height:
        im.scale_to_fit_height(config.frame_height)
    im.move_to(ORIGIN)
    im.set_z_index(-5)
    return im


def px(im, x, y):   # pixel (x, y) on the picture -> point in the scene
    H, W = im.pixel_array.shape[0], im.pixel_array.shape[1]
    return im.get_corner(UL) + RIGHT * (x / W) * im.width + DOWN * (y / H) * im.height


def sample_hex_px(im, x, y):
    """Sample the average RGB hex colour around pixel coordinates (x, y)."""
    arr = im.pixel_array
    H, W = arr.shape[0], arr.shape[1]
    cy, cx = int(round(y)), int(round(x))
    patch = arr[max(0, cy - 2):min(H, cy + 3), max(0, cx - 2):min(W, cx + 3), :3]
    r, g, b = [int(round(c)) for c in patch.mean(axis=(0, 1))]
    return f"#{r:02X}{g:02X}{b:02X}"


def crossfade_pose(scene, current_im, new_id, run_time=0.14, during=()):
    """Quick fade (<= 0.15 s) between pixel-locked poses (e.g., p5 <-> p6)."""
    rt = min(run_time, 0.15)
    nxt = picture(new_id).set_z_index(-4.9)
    scene.play(FadeIn(nxt, run_time=rt), *during)
    scene.remove(current_im)
    nxt.set_z_index(-5)
    return nxt


def cut_pose(scene, current_im, new_id, run_time=0.0, during=()):
    """Crisp non-ghosted cut to a new full-frame pose (never double-exposes limbs or heads)."""
    nxt = picture(new_id).set_z_index(-5)
    scene.remove(current_im)
    scene.add(nxt)
    if during:
        if run_time > 0:
            scene.play(Wait(run_time), *during)
        else:
            scene.play(*during)
    elif run_time > 0:
        scene.wait(run_time)
    return nxt


def march_poses(scene, current_im, sequence, step_time=0.34, during_first=()):
    """Step through a sequence of marching pose IDs with crisp cut-switched frames."""
    im = current_im
    for i, pid in enumerate(sequence):
        extra = during_first if i == 0 else ()
        im = cut_pose(scene, im, pid, run_time=step_time, during=extra)
    return im


def point(x, y):
    return np.array([x, y, 0.0])


def path(coords, colour, width=3, smooth=True):
    line = VMobject(stroke_color=colour, stroke_width=width, fill_opacity=0)
    pts = [point(*p) if len(p) == 2 else np.array(p, dtype=float) for p in coords]
    if smooth:
        line.set_points_smoothly(pts)
    else:
        line.set_points_as_corners(pts)
    line.set_cap_style(CapStyleType.ROUND)
    line.joint_type = LineJointType.ROUND
    return line


def shape(coords, fill, outline=None, width=1.8, smooth=True):
    outline_path = path([*coords, coords[0]], outline or fill, width if outline else 0, smooth)
    return outline_path.set_fill(fill, 1)


def tile(width, height, centre, fill, outline=None, radius=0.24):
    return RoundedRectangle(width=width, height=height, corner_radius=radius,
                            fill_color=fill, fill_opacity=1,
                            stroke_width=2 if outline else 0,
                            stroke_color=outline or fill).move_to(centre)


def label(words, x, y, colour=TEXT, size=32):
    return T(words, size, colour, weight=SEMIBOLD).move_to(point(x, y)).set_z_index(12)


def schematic_tag():
    return scope_tag(size=28).set_z_index(12)


def smooth_trace(pts, color=RED, width=4.8, opacity=0.85):
    """Soft glowing anatomical route built from smooth Bezier curves."""
    core = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity, fill_opacity=0)
    core.set_points_smoothly([np.array(p, dtype=float) for p in pts])
    core.set_cap_style(CapStyleType.ROUND)
    core.joint_type = LineJointType.ROUND
    glow = core.copy().set_stroke(color=color, width=width * 2.4, opacity=opacity * 0.28)
    g = VGroup(glow, core)
    g.core = core
    g.set_z_index(3)
    return g


def partial_trace(trace, t0, t1):
    """Return a clean partial glow+core slice of a smooth_trace."""
    g_part = trace[0].copy().pointwise_become_partial(trace[0], t0, t1)
    c_part = trace[1].copy().pointwise_become_partial(trace[1], t0, t1)
    return VGroup(g_part, c_part).set_z_index(trace.z_index)


def curved_airflow(pts, color=BLUE, width=4.8, opacity=0.92):
    """Soft glowing curved airflow arrow with a clean rounded chevron tip."""
    core = path(pts, color, width=width, smooth=True).set_stroke(opacity=opacity)
    glow = core.copy().set_stroke(color=color, width=width * 2.3, opacity=opacity * 0.26)
    end_pt = core.point_from_proportion(1.0)
    prev_pt = core.point_from_proportion(0.92)
    tangent = normalize(end_pt - prev_pt)
    perp = np.array([-tangent[1], tangent[0], 0.0])
    tip_len = 0.20
    wing_l = end_pt - tangent * tip_len + perp * (tip_len * 0.62)
    wing_r = end_pt - tangent * tip_len - perp * (tip_len * 0.62)
    tip = VGroup(
        path([wing_l, end_pt], color, width=width * 0.92, smooth=False).set_stroke(opacity=opacity),
        path([wing_r, end_pt], color, width=width * 0.92, smooth=False).set_stroke(opacity=opacity),
    )
    return VGroup(glow, core, tip).set_z_index(7)


def lungs():
    left = shape([(-0.10, 0.43), (-0.35, 0.44), (-0.59, 0.07), (-0.62, -0.33),
                  (-0.48, -0.45), (-0.12, -0.34), (-0.11, -0.05)], "#24788F", BLUE)
    right = left.copy().flip(axis=UP, about_point=ORIGIN)
    airways = VGroup(
        path([(0, 0.70), (0, 0.18)], BLUE, 3, smooth=False),
        path([(0, 0.18), (-0.35, -0.06)], BLUE, 3, smooth=False),
        path([(0, 0.18), (0.35, -0.06)], BLUE, 3, smooth=False),
    )
    airways.set_fill(opacity=0)
    return VGroup(left, right, airways)


def heart():
    return shape([(0, 0.19), (-0.23, 0.29), (-0.34, 0.09), (-0.20, -0.18),
                  (0.04, -0.32), (0.31, -0.10), (0.35, 0.14), (0.18, 0.29)], RED, "#FFD0C9", 1.6)


def flat_hand_icon(centre, angle=-0.92, scale=0.68):
    """Flat palm, four fingers and angled thumb icon resting on the belly for breath cues."""
    hand = shape([(-0.26, -0.44), (-0.39, -0.15), (-0.52, 0.02), (-0.49, 0.14),
                  (-0.36, 0.15), (-0.22, 0.02), (-0.23, 0.41), (-0.14, 0.48),
                  (-0.06, 0.44), (-0.03, 0.56), (0.06, 0.57), (0.12, 0.46),
                  (0.20, 0.49), (0.27, 0.40), (0.30, 0.31), (0.38, 0.32),
                  (0.44, 0.19), (0.38, -0.13), (0.28, -0.42)], "#E8C3A4", "#7C5B4D", 2.0,
                 smooth=False)
    details = VGroup(path([(-0.08, 0.36), (-0.08, 0.16)], "#9A7461", 1.4),
                     path([(0.09, 0.40), (0.10, 0.18)], "#9A7461", 1.4),
                     path([(0.25, 0.33), (0.25, 0.16)], "#9A7461", 1.4))
    return VGroup(hand, details).scale(scale, about_point=ORIGIN).rotate(
        angle, about_point=ORIGIN).shift(centre).set_z_index(9)


def set_organ_opacity(organ, fill_opacity, stroke_opacity):
    """Apply fill opacity only to filled organ lobes; keep open vector strokes unfilled."""
    if len(organ) == 3:  # lungs: left lobe, right lobe, open airways
        organ[0].set_fill(opacity=fill_opacity).set_stroke(opacity=stroke_opacity)
        organ[1].set_fill(opacity=fill_opacity).set_stroke(opacity=stroke_opacity)
        organ[2].set_fill(opacity=0).set_stroke(opacity=stroke_opacity)
    elif len(organ) == 2:  # brain: outer shape, open fold strokes
        organ[0].set_fill(opacity=fill_opacity).set_stroke(opacity=stroke_opacity)
        organ[1].set_fill(opacity=0).set_stroke(opacity=stroke_opacity)
    else:
        organ.set_fill(opacity=fill_opacity).set_stroke(opacity=stroke_opacity)


def soft_glow(centre, colour, width, height, opacity=0.44):
    """Layered radial organ or body glow with soft edges."""
    outer = Ellipse(width=width * 1.30, height=height * 1.30, stroke_width=0,
                    fill_color=colour, fill_opacity=opacity * 0.32).move_to(centre)
    mid = Ellipse(width=width, height=height, stroke_width=0,
                  fill_color=colour, fill_opacity=opacity * 0.62).move_to(centre)
    inner = Ellipse(width=width * 0.60, height=height * 0.60, stroke_width=0,
                    fill_color=colour, fill_opacity=opacity).move_to(centre)
    return VGroup(outer, mid, inner).set_z_index(2)


def body_overlays(im, pose="p1"):
    """Landmark-calibrated anatomical overlays aligned to p1 (standing) or p4 (seated)."""
    Lp = L[pose]
    H_im, W_im = im.pixel_array.shape[0], im.pixel_array.shape[1]
    pt = lambda key: px(im, *Lp[key])
    uv = lambda u, v: px(im, u * W_im, v * H_im)
    mid = lambda k0, k1, t=0.5: px(im, *_lerp_px(Lp[k0], Lp[k1], t))

    lung_pt = pt("lungs_center")
    heart_pt = pt("heart")
    hand_pt = pt("palm_left")
    mouth_pt = pt("mouth")
    belly_pt = pt("belly")
    air_pt = pt("air_infront_of_mouth") if "air_infront_of_mouth" in Lp else (mouth_pt + RIGHT * 0.90)

    # Calibrated cranial landmarks passed strictly to head_overlays so the brain sits back
    # inside the upper cranium behind the hairline and the brainstem descends behind the ear
    # and down the back of the head and neck, clear of eyes, cheeks, jaw, and mouth.
    L_head = dict(Lp)
    if pose == "p4":
        L_head.update({
            "head_top": [Lp["head_top"][0], Lp["head_top"][1] - 10],
            "chin": [Lp["chin"][0], Lp["chin"][1] - 23],
            "ear": [Lp["ear"][0] - 12, Lp["ear"][1]],
            "forehead": [Lp["forehead"][0] - 32, Lp["forehead"][1]],
            "neck_midline_top": [Lp["neck_midline_top"][0] - 6, Lp["neck_midline_top"][1]],
            "neck_midline_bottom": [Lp["neck_midline_bottom"][0] - 6, Lp["neck_midline_bottom"][1]],
            "sternum_top": [Lp["spine_top"][0], Lp["spine_top"][1]],
        })
        spine_pts = [
            px(im, Lp["neck_midline_top"][0] - 26, Lp["neck_midline_top"][1]),
            px(im, Lp["neck_midline_bottom"][0] - 18, Lp["neck_midline_bottom"][1]),
            pt("spine_top"),
            pt("spine_mid"),
            pt("spine_bottom"),
        ]
    else:
        L_head.update({
            "head_top": [Lp["head_top"][0], Lp["head_top"][1] - 10],
            "chin": [Lp["chin"][0], Lp["chin"][1] - 22],
            "ear": [Lp["ear"][0] - 12, Lp["ear"][1]],
            "forehead": [Lp["forehead"][0] - 32, Lp["forehead"][1]],
            "neck_midline_top": [Lp["neck_midline_top"][0] - 6, Lp["neck_midline_top"][1]],
            "neck_midline_bottom": [Lp["neck_midline_bottom"][0] - 6, Lp["neck_midline_bottom"][1]],
            "sternum_top": [Lp["spine_top"][0], Lp["spine_top"][1]],
        })
        spine_pts = [
            px(im, Lp["neck_midline_top"][0] - 25, Lp["neck_midline_top"][1]),
            px(im, Lp["neck_midline_bottom"][0] - 17, Lp["neck_midline_bottom"][1]),
            pt("spine_top"),
            pt("spine_mid"),
            pt("spine_bottom"),
        ]

    mind = brain_shape(px, im, L_head, color=GOLD, opacity=0.45, stroke=2.8).set_z_index(7)
    brain_pt = mind.get_center()

    if pose == "p4":
        lung = lungs().scale(0.54).move_to(lung_pt).set_z_index(6)
        beat = heart().scale(0.42).move_to(heart_pt).set_z_index(7)
    else:
        lung = lungs().scale(0.56).move_to(lung_pt).set_z_index(6)
        beat = heart().scale(0.45).move_to(heart_pt).set_z_index(7)

    # Brain-to-organ pathways built strictly with head_overlays.body_brain_path (never crossing face).
    route_lung = body_brain_path(px, im, L_head, "lungs_center", color=GOLD, width=2.6)
    route_lung.set_fill(opacity=0)
    route_heart = body_brain_path(px, im, L_head, "heart", color=GOLD, width=2.6)
    route_heart.set_fill(opacity=0)

    # Left-arm and right-arm peripheral nerve branches routed strictly inside shoulder, arm, and forearm contours.
    route_left_arm = path([
        pt("sternum_top"),
        pt("shoulder_left"),
        mid("shoulder_left", "upper_arm_left", 0.50),
        pt("upper_arm_left"),
        pt("elbow_left"),
        pt("forearm_left"),
        pt("wrist_left"),
        pt("palm_left"),
    ], GOLD, 2.6)
    route_right_arm = path([
        pt("spine_top"),
        pt("shoulder_right"),
        mid("shoulder_right", "upper_arm_right", 0.50),
        pt("upper_arm_right"),
        pt("elbow_right"),
        pt("forearm_right"),
        pt("wrist_right"),
        pt("palm_right"),
    ], GOLD, 1.9)

    route_list = [route_lung, route_heart, route_left_arm, route_right_arm]
    if pose == "p1":
        route_list.extend([
            path([pt("spine_bottom"), pt("hip_right"), pt("thigh_right"),
                  pt("knee_right"), pt("ankle_right")], GOLD, 1.9),
            path([pt("spine_bottom"), pt("hip_left"), pt("thigh_left"),
                  pt("knee_left"), pt("ankle_left")], GOLD, 1.9),
        ])
    routes = VGroup(*route_list).set_z_index(6)

    # Blood vessels routed cleanly inside chest, sleeves, upper arms, forearms, and legs
    # (terminating in the lower shins well above the ankles/sneakers and clear of frame edge).
    vessel_w = 2.8 if pose == "p4" else 3.2
    vessel_list = [
        path([
            heart_pt,
            mid("lung_left", "shoulder_left", 0.45),
            mid("shoulder_left", "upper_arm_left", 0.45),
            pt("upper_arm_left"),
            pt("elbow_left"),
            pt("forearm_left"),
            pt("wrist_left"),
            pt("palm_left"),
        ], RED, vessel_w),
        path([
            heart_pt,
            mid("lung_right", "shoulder_right", 0.45),
            mid("shoulder_right", "upper_arm_right", 0.45),
            pt("upper_arm_right"),
            pt("elbow_right"),
            pt("forearm_right"),
            pt("wrist_right"),
            pt("palm_right"),
        ], RED, vessel_w),
    ]
    if pose == "p1":
        vessel_list.extend([
            path([heart_pt, belly_pt, uv(0.296, 0.540), uv(0.298, 0.640),
                  uv(0.298, 0.720), uv(0.298, 0.790)], RED, vessel_w),
            path([belly_pt, uv(0.252, 0.540), uv(0.244, 0.640),
                  uv(0.236, 0.720), uv(0.230, 0.790)], RED, vessel_w),
        ])
    vessels = VGroup(*vessel_list).set_z_index(6)

    spine = path(spine_pts, GOLD, 5.2).set_z_index(6)
    set_organ_opacity(lung, 0.80, 0.92)
    beat.set_fill(opacity=0.88).set_stroke(opacity=0.95)
    routes.set_stroke(opacity=0.84)
    vessels.set_stroke(opacity=0.88)
    return SimpleNamespace(
        lung=lung, heart=beat, brain=mind, spine=spine, routes=routes, vessels=vessels,
        brain_pt=brain_pt, lung_pt=lung_pt, heart_pt=heart_pt, hand_pt=hand_pt,
        spine_pts=spine_pts, mouth_pt=mouth_pt, air_pt=air_pt, belly_pt=belly_pt,
    )


def marker(tip, colour=TEAL, angle=-0.62, length=1.15, trim=PAPER_INK):
    end = point(0, length)
    barrel = path([(0, 0.16), (0, length - 0.09)], colour, 12, smooth=False)
    band = path([(0, length - 0.22), (0, length - 0.08)], trim, 12, smooth=False)
    nib = shape([(0, 0), (-0.063, 0.15), (0.063, 0.15)], trim, smooth=False)
    cap = Dot(end + DOWN * 0.08, 0.070, color=colour)
    return VGroup(barrel, band, nib, cap).rotate(angle, about_point=ORIGIN).shift(tip)


def tapes(sheet, width=0.52):
    return VGroup(*[
        tile(width, 0.23, sheet.get_center() + point(sx * (sheet.width / 2 - 0.23),
                                                       sy * (sheet.height / 2 - 0.06)),
             GREEN, radius=0.045).rotate(sx * sy * 0.31)
        for sy in (1, -1) for sx in (-1, 1)
    ])


def paper(detail=False, wide=False, headings=False, marks=None, blank=False, taped=True):
    """The same sheet in the room and at the tabletop. Lane ratio is 15 cm to 1.5 or 2.5 cm."""
    at = np.array(PAPER_DETAIL_AT if detail else PAPER_AT)
    width, height = (7.50, 5.34) if detail else (3.76, 4.83)
    page = tile(width, height, at, PAPER, radius=0.16)
    shadow = tile(width, height, at + point(0.09, -0.10), "#1B2430", radius=0.16)
    lane_h = 3.44 if detail else 3.46
    lane_w = lane_h * (2.5 if wide else 1.5) / 15
    pitch = 1.68 if detail else 0.76
    count = 3 if wide else 4
    y = at[1] + 0.04 if detail else at[1] - 0.07
    lane_centres = [point(at[0] + (i - (count - 1) / 2) * pitch + (0.18 if detail else 0), y)
                    for i in range(count)]
    lanes = VGroup(*[
        tile(lane_w, lane_h, p, "#E3E8EB", GREY, 0.012) for p in lane_centres
    ])
    head_size = 21 if detail else 28
    head_y = y + lane_h / 2 + (0.36 if detail else 0.39)
    headings_group = VGroup(*[label(f"Round {i}", p[0], head_y, PAPER_INK, head_size)
                             for i, p in enumerate(lane_centres, 1)]) if headings else VGroup()
    paper_marks = VGroup(*[label(marks, p[0], y + 0.05, PAPER_INK, 30)
                          for p in lane_centres]) if marks else VGroup()
    tape_group = tapes(page, 0.64 if detail else 0.47)
    sheet = VGroup(shadow, page)
    if not blank:
        sheet.add(lanes, headings_group, paper_marks)
    if taped:
        sheet.add(tape_group)
    sheet.page, sheet.lanes, sheet.headings, sheet.tapes = page, lanes, headings_group, tape_group
    sheet.marks = paper_marks
    return sheet


def tabletop():
    return tile(7.02, 5.82, point(3.02, -0.17), DESK)


def tabletop_closeup():
    return tile(11.4, 6.08, point(0.0, -0.22), DESK)


def observation_chart(marks="?", detail=False):
    """Four observations per round. The close-up replaces icons with column names."""
    if detail:
        x, y, w, h = -2.85, -0.16, 7.45, 4.96
        widths = (2.02, 1.52, 1.78, 1.72)
        names = ("Heartbeats", "Breaths", "Line look", "Border\ntouches")
        row_edges = (1.02, 0.24, -0.54, -1.32, -2.10)
    else:
        x, y, w, h = 5.13, -0.22, 2.38, 4.83
        widths = (0.48,) * 4
        row_edges = (1.08, 0.30, -0.48, -1.26, -2.04)
    edges = x + np.cumsum([0, *widths]) - sum(widths) / 2
    columns = (edges[:-1] + edges[1:]) / 2
    page = tile(w, h, point(x, y), PAPER, radius=0.16)
    shadow = tile(w, h, point(x + 0.07, y - 0.10), "#1B2430", radius=0.16)
    if detail:
        heads = VGroup(*[label(name, cx, 1.66, PAPER_INK, 23)
                         for name, cx in zip(names, columns)])
    else:
        hit = VGroup(Line(UP * 0.17, DOWN * 0.17, color=PAPER_INK, stroke_width=2),
                     Dot(radius=0.065, color=DEEP_RED)).move_to(point(columns[3], 1.51))
        heads = VGroup(heart().scale(0.43).move_to(point(columns[0], 1.51)),
                       lungs().scale(0.28).move_to(point(columns[1], 1.51)),
                       marker(point(columns[2] - 0.10, 1.35), length=0.39), hit)
    grid = VGroup(*[Line(point(edges[0], a), point(edges[-1], a), color=GREY, stroke_width=1.3)
                    for a in row_edges],
                  *[Line(point(a, row_edges[0]), point(a, row_edges[-1]), color=GREY, stroke_width=1.3)
                    for a in edges[1:-1]])
    rows = VGroup(*[VGroup(*[label(marks, cx, (top + bottom) / 2, PAPER_INK, 28)
                             for cx in columns])
                    for top, bottom in zip(row_edges, row_edges[1:])])
    chart = VGroup(shadow, page, heads, grid, rows)
    chart.rows = rows
    chart.grid = grid
    chart.heads = heads
    return chart


def right_world(lane_marks=None):
    """Carried right-half tabletop, taped 4-lane paper sheet, and blank observation chart."""
    desk = tabletop()
    sheet = paper(marks=lane_marks)
    chart = observation_chart()
    w = VGroup(desk, sheet, chart).set_z_index(0)
    w.desk, w.sheet, w.chart = desk, sheet, chart
    return w


def lane_marker(sheet, index=0, length=0.80):
    color = ORANGE_MARKER if index == 1 else TEAL
    return marker(sheet.lanes[index].get_top() + point(0, -0.29), color, length=length).set_z_index(4)


def lane_outline(sheet, index, color=None):
    return SurroundingRectangle(sheet.lanes[index], buff=0.07,
                                color=color or (ORANGE_MARKER if index == 1 else TEAL),
                                stroke_width=4, corner_radius=0.05).set_z_index(3)


def tint_focus(centre, colour, width, height):
    return Ellipse(width=width, height=height, stroke_width=2.6, stroke_color=colour,
                   fill_color=colour, fill_opacity=0.27).move_to(centre).set_z_index(2)


def flex(mob, amount=0.14, cycles=1, duration=1.3):
    rest = mob.copy()
    return UpdateFromAlphaFunc(mob, lambda obj, a: obj.become(rest.copy().scale(
        1 + amount * np.sin(PI * cycles * a) ** 2)), run_time=duration, rate_func=linear)


def signals(routes, seconds, color=GOLD, packets=2, radius=0.13):
    """A timed series of messages or flow pulses along the illustrated pathways."""
    core_r = radius * 0.44
    dots = VGroup(*[VGroup(Dot(radius=radius, color=color), Dot(radius=core_r, color=color))
                    for _ in range(len(routes) * packets)]).set_z_index(8)

    def advance(group, alpha):
        for i, route in enumerate(routes):
            for j in range(packets):
                position = (alpha * packets - j / packets - i * 0.07) % 1
                strength = min(1, 11 * position, 11 * (1 - position))
                pair = group[i * packets + j].move_to(route.point_from_proportion(position))
                pair[0].set_opacity(0.46 * strength)
                pair[1].set_opacity(strength)

    advance(dots, 0)
    return dots, UpdateFromAlphaFunc(dots, advance, run_time=seconds, rate_func=linear)


def link_signals(scene, ov, pen, seconds, below_face=False):
    """Stream GOLD nerve signals to lungs, heart, hand, and active tracing marker."""
    lung_sig = ov.routes[0].copy().pointwise_become_partial(ov.routes[0], 0.44, 1.0) if below_face else ov.routes[0]
    heart_sig = ov.routes[1].copy().pointwise_become_partial(ov.routes[1], 0.44, 1.0) if below_face else ov.routes[1]
    hand_link_path = path(
        [ov.hand_pt, (ov.hand_pt + pen.get_center()) / 2 + UP * 0.42, pen.get_center()],
        GOLD, 2.4,
    )
    hand_link = DashedVMobject(hand_link_path, num_dashes=10, dashed_ratio=0.55).set_stroke(opacity=0.72).set_z_index(5)
    active_routes = [lung_sig, heart_sig, ov.routes[2]]
    if len(ov.routes) > 3:
        active_routes.append(ov.routes[3])
    active_routes.append(hand_link_path)

    dots, send = signals(active_routes, seconds, packets=3, radius=0.13)
    scene.add(dots)
    chest = soft_glow(ov.lung_pt, BLUE, 1.32, 1.08, opacity=0.34).set_z_index(5)
    heart_g = soft_glow(ov.heart_pt, RED, 0.90, 0.82, opacity=0.40).set_z_index(5)
    hand_glow = soft_glow(ov.hand_pt, GOLD, 0.56, 0.56, opacity=0.36).set_z_index(5)
    pen_glow = soft_glow(pen.get_center(), TEAL, 1.25, 1.25, opacity=0.40).set_z_index(3)
    scene.play(
        send,
        Create(hand_link, run_time=seconds * 0.24),
        Succession(FadeIn(chest, run_time=seconds * 0.22),
                   Wait(seconds * 0.44),
                   FadeOut(chest, run_time=seconds * 0.34)),
        Succession(FadeIn(heart_g, run_time=seconds * 0.22),
                   Wait(seconds * 0.44),
                   FadeOut(heart_g, run_time=seconds * 0.34)),
        Succession(FadeIn(hand_glow, run_time=seconds * 0.22),
                   Wait(seconds * 0.44),
                   FadeOut(hand_glow, run_time=seconds * 0.34)),
        Succession(FadeIn(pen_glow, run_time=seconds * 0.22),
                   Wait(seconds * 0.44),
                   FadeOut(pen_glow, run_time=seconds * 0.34)),
        flex(ov.lung, 0.22, 2, seconds),
        flex(ov.heart, 0.28, 4, seconds),
        pen.animate(run_time=seconds, rate_func=there_and_back).shift(DOWN * 0.17),
    )
    scene.remove(dots)


def breath_ring(centre):
    return Ellipse(width=0.92, height=0.76, stroke_color=BLUE, stroke_width=4.5,
                   fill_color=BLUE, fill_opacity=0.22).move_to(centre).set_z_index(6)


def pulse_anchors(im, pose="p5"):
    """Calibrated chest-to-radial-inner-wrist arterial anchors for p5 and aligned p6."""
    H_im, W_im = im.pixel_array.shape[0], im.pixel_array.shape[1]
    # aligned_p6 is already pixel-locked to p5's torso and left arm, so both share identical uv anchors.
    uv = lambda u, v: px(im, u * W_im, v * H_im)

    heart_pt = uv(0.242, 0.574)
    p6_enter = uv(0.338, 0.632)
    p6_exit = uv(0.426, 0.672)
    pulse_mid_pt = uv(0.456, 0.654)
    wrist_pt = uv(0.494, 0.616)
    artery_pts = [
        heart_pt,
        uv(0.274, 0.566),
        uv(0.304, 0.576),
        uv(0.330, 0.618),
        p6_enter,
        uv(0.378, 0.692),
        p6_exit,
        pulse_mid_pt,
        uv(0.480, 0.634),
        wrist_pt,
    ]
    artery_full = smooth_trace(artery_pts, color=RED, width=5.4, opacity=0.88)

    if pose == "p6":
        ts = np.linspace(0.0, 1.0, 241)
        cpts = np.array([artery_full.core.point_from_proportion(float(t)) for t in ts])
        t_enter = float(ts[int(np.argmin(np.linalg.norm(cpts - p6_enter, axis=1)))])
        t_exit = float(ts[int(np.argmin(np.linalg.norm(cpts - p6_exit, axis=1)))])
        artery_vis = VGroup(
            partial_trace(artery_full, 0.0, t_enter),
            partial_trace(artery_full, t_exit, 1.0),
        ).set_z_index(artery_full.z_index)
        occl_range = (t_enter, t_exit)
        heart_glow = VGroup(
            soft_glow(heart_pt, RED, 1.02, 0.94, opacity=0.58),
            heart().scale(0.52).move_to(heart_pt).set_fill(opacity=0.68).set_stroke(opacity=0.92).set_z_index(4),
        )
    else:
        artery_vis = artery_full
        occl_range = None
        heart_glow = soft_glow(heart_pt, RED, 0.98, 0.90, opacity=0.52)

    left_chest = label("left chest", -1.15, 1.55, RED, 32)
    chest_start = left_chest.get_bottom() + DOWN * 0.08 + LEFT * 0.35
    chest_leader = Line(
        chest_start,
        heart_pt + normalize(chest_start - heart_pt) * 0.28,
        color=RED, stroke_width=2.6, stroke_opacity=0.88,
    ).set_z_index(4)
    inner_wrist = label("inner wrist", 2.45, 1.35, TEXT, 32)
    wrist_leader = Line(
        inner_wrist.get_left() + LEFT * 0.14,
        wrist_pt + UP * 0.16,
        color=TEXT, stroke_width=2.4, stroke_opacity=0.80,
    ).set_z_index(4)
    badge_txt = T("?", 36, GOLD, weight=SEMIBOLD)
    badge_box = RoundedRectangle(
        width=badge_txt.width + 0.46,
        height=badge_txt.height + 0.36,
        corner_radius=0.16,
        stroke_color=GOLD, stroke_width=3.2,
        fill_color=SLATE_CARD, fill_opacity=0.92,
    ).move_to(badge_txt)
    badge = VGroup(badge_box, badge_txt).move_to(wrist_pt + DOWN * 0.88).set_z_index(8)
    wrist_halo = Circle(radius=0.34, stroke_color=GOLD, stroke_width=3.2,
                        fill_color=GOLD, fill_opacity=0.18).move_to(wrist_pt).set_z_index(7)
    return SimpleNamespace(
        heart_pt=heart_pt, wrist_pt=wrist_pt, pulse_mid_pt=pulse_mid_pt,
        artery_full=artery_full, artery_vis=artery_vis,
        artery=artery_vis, occl_range=occl_range,
        heart_glow=heart_glow,
        left_chest=left_chest, chest_leader=chest_leader,
        inner_wrist=inner_wrist, wrist_leader=wrist_leader,
        badge=badge, wrist_halo=wrist_halo,
    )


def prediction_card():
    """Top prediction question placed in the open area clear of the child's hair."""
    return label(PREDICTION, 1.95, 3.28, TEXT, 40)


def chest_pulse_anim(centre, seconds, cycles=2, show_heart=False):
    """Pulsing layered red heart glow cleanly contained inside the left chest."""
    rest_glow = soft_glow(centre, RED, 1.02, 0.94, opacity=0.58)
    rest_heart = (
        heart().scale(0.52).move_to(centre).set_fill(opacity=0.68).set_stroke(opacity=0.92).set_z_index(4)
        if show_heart else None
    )
    mob = VGroup(rest_glow.copy(), rest_heart.copy()) if show_heart else rest_glow.copy()

    def update(target, a):
        amp = np.sin(a * PI * cycles) ** 2
        nxt_g = rest_glow.copy().scale(0.94 + 0.12 * amp)
        for layer, base in zip(nxt_g, (0.20, 0.38, 0.62)):
            layer.set_fill(opacity=base * (0.45 + 0.55 * amp))
        if show_heart:
            nxt_h = rest_heart.copy().scale(0.96 + 0.14 * amp)
            nxt_h.set_fill(opacity=0.62 + 0.28 * amp).set_stroke(opacity=0.88 + 0.12 * amp)
            target.become(VGroup(nxt_g, nxt_h))
        else:
            target.become(nxt_g)

    update(mob, 0.0)
    return mob, UpdateFromAlphaFunc(mob, update, run_time=seconds, rate_func=linear)


def pulse_arrivals(scene, pa, seconds, beats, crisp_tap=False, show_heart=True):
    """Launch bright travelling RED pulse rings along the left arm, ducking behind the right forearm."""
    core = pa.artery_full.core
    occl = pa.occl_range
    rest_glow = soft_glow(pa.heart_pt, RED, 1.02, 0.94, opacity=0.58)
    rest_heart = (
        heart().scale(0.52).move_to(pa.heart_pt).set_fill(opacity=0.68).set_stroke(opacity=0.92).set_z_index(4)
        if show_heart else None
    )
    glow = VGroup(rest_glow.copy(), rest_heart.copy()) if show_heart else rest_glow.copy()
    ring = Circle(radius=0.17, stroke_color="#FFB8AE", stroke_width=5.0,
                  fill_color=RED, fill_opacity=0.38).set_z_index(6)
    band_a = core.copy().set_stroke("#FFC5A9", width=8.2, opacity=0.0).set_z_index(5)
    band_b = core.copy().set_stroke("#FFC5A9", width=8.2, opacity=0.0).set_z_index(5)
    tap_r = 0.26 if crisp_tap else 0.20
    rest_tap = Circle(radius=tap_r, stroke_color=TEXT if crisp_tap else "#FFB8AE",
                      stroke_width=5.2 if crisp_tap else 4.0,
                      fill_color=RED, fill_opacity=0.0).move_to(pa.wrist_pt).set_z_index(7)
    tap = rest_tap.copy()
    waves = VGroup(glow, band_a, band_b, ring, tap)

    def advance(group, alpha):
        tick = (alpha * beats) % 1.0
        beat_amp = np.sin(PI * np.clip(tick / 0.34, 0.0, 1.0)) ** 2
        nxt_glow = rest_glow.copy().scale(0.95 + 0.12 * beat_amp)
        for layer, base in zip(nxt_glow, (0.20, 0.38, 0.62)):
            layer.set_fill(opacity=base * (0.48 + 0.52 * beat_amp))
        if show_heart:
            nxt_h = rest_heart.copy().scale(0.96 + 0.14 * beat_amp)
            nxt_h.set_fill(opacity=0.62 + 0.28 * beat_amp).set_stroke(opacity=0.88 + 0.12 * beat_amp)
            glow.become(VGroup(nxt_glow, nxt_h))
        else:
            glow.become(nxt_glow)

        pos = float(np.clip((tick - 0.12) / 0.68, 0.0, 1.0))
        env = float(np.sin(PI * pos) ** 0.55)
        b0, b1 = max(0.0, pos - 0.22), pos

        if occl is None:
            if b1 - b0 > 0.005:
                band_a.pointwise_become_partial(core, b0, b1)
                band_a.set_stroke(opacity=0.85 * env)
            else:
                band_a.set_stroke(opacity=0.0)
            band_b.set_stroke(opacity=0.0)
            vis = 1.0
        else:
            te, tx = occl
            a0, a1 = b0, min(b1, te)
            if a1 - a0 > 0.005:
                band_a.pointwise_become_partial(core, a0, a1)
                band_a.set_stroke(opacity=0.85 * env)
            else:
                band_a.set_stroke(opacity=0.0)
            c0, c1 = max(b0, tx), b1
            if c1 - c0 > 0.005:
                band_b.pointwise_become_partial(core, c0, c1)
                band_b.set_stroke(opacity=0.85 * env)
            else:
                band_b.set_stroke(opacity=0.0)
            if te <= pos <= tx:
                vis = 0.0
            elif te - 0.04 < pos < te:
                vis = (te - pos) / 0.04
            elif tx < pos < tx + 0.04:
                vis = (pos - tx) / 0.04
            else:
                vis = 1.0

        ring.move_to(core.point_from_proportion(pos))
        ring.set_stroke(opacity=env * vis)
        ring.set_fill(opacity=0.38 * env * vis)

        tap_u = float(np.clip((tick - 0.74) / 0.26, 0.0, 1.0))
        tap_env = float(np.sin(PI * tap_u))
        nxt_tap = rest_tap.copy().scale(0.65 + 0.95 * tap_u)
        nxt_tap.set_stroke(opacity=tap_env)
        nxt_tap.set_fill(opacity=0.22 * tap_env if crisp_tap else 0.0)
        tap.become(nxt_tap)

    advance(waves, 0.0)
    scene.add(waves)
    scene.play(UpdateFromAlphaFunc(waves, advance), run_time=seconds, rate_func=linear)
    scene.remove(waves)


def caution_pill(words="No thumb or neck"):
    """Clean red-bordered text caution pill with a crisp red cross icon."""
    icon_r = 0.22
    circle = Circle(radius=icon_r, stroke_color=RED, stroke_width=3.6, fill_opacity=0)
    s = icon_r * 0.55
    cross = VGroup(
        Line(point(-s, -s), point(s, s), color=RED, stroke_width=3.6),
        Line(point(-s, s), point(s, -s), color=RED, stroke_width=3.6),
    )
    icon = VGroup(circle, cross)
    txt = T(words, 34, RED, weight=SEMIBOLD)
    content = VGroup(icon, txt).arrange(RIGHT, buff=0.26)
    pad_x, pad_y = 0.34, 0.24
    box = RoundedRectangle(
        width=content.width + 2 * pad_x,
        height=content.height + 2 * pad_y,
        corner_radius=0.22,
        stroke_color=RED, stroke_width=3.2,
        fill_color="#2A1D24", fill_opacity=0.92,
    ).move_to(content)
    return VGroup(box, content).set_z_index(11)


def ruler(x):
    board = tile(0.39, 3.85, point(x, -0.26), "#EFD5A3", "#AB8C5E", 0.04)
    marks = VGroup(*[Line(point(x + 0.185, -2.04 + i * 0.255),
                           point(x + (0.01 if i % 5 == 0 else 0.10), -2.04 + i * 0.255),
                           color=PAPER_INK, stroke_width=1.2) for i in range(15)])
    return VGroup(board, marks)


def dimension(start, end, tick=0.11, color=PAPER_INK):
    a, b = np.array(start), np.array(end)
    perp = np.cross(OUT, normalize(b - a)) * tick
    return VGroup(Line(a, b, color=color, stroke_width=2.3),
                  Line(a - perp, a + perp, color=color, stroke_width=2.3),
                  Line(b - perp, b + perp, color=color, stroke_width=2.3))


def floor_items():
    """Two small geometric floor-clutter tokens beside the seated chair base."""
    toy = tile(0.46, 0.42, point(-5.65, -3.15), ORANGE_MARKER, radius=0.10).rotate(0.18).set_z_index(4)
    ball = Circle(radius=0.19, stroke_width=2.2, stroke_color=BLUE,
                  fill_color="#397D96", fill_opacity=1).move_to(point(-0.98, -3.22)).set_z_index(4)
    return toy, ball


def schematic_traces(sheet):
    """Illustrative marker strokes with equally subtle, non-leading variation across all lanes."""
    offsets = (
        (0, -0.028, 0.024, -0.018, 0.008),
        (0, 0.026, -0.024, 0.020, -0.010),
        (0, -0.024, 0.028, -0.016, 0.010),
        (0, 0.022, -0.026, 0.022, -0.008),
    )
    traces = VGroup()
    for lane, bends, color in zip(sheet.lanes, offsets, ("#187684", "#9C4F21", "#187684", "#187684")):
        top = lane.get_top() + DOWN * 0.16
        bottom = lane.get_bottom() + UP * 0.15
        heights = np.linspace(top[1], bottom[1], len(bends))
        traces.add(path([(top[0] + bend, y) for y, bend in zip(heights, bends)],
                        color, 4.8, smooth=True))
    return traces.set_z_index(2)


class S00Hook(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        im = picture("p2")
        world = right_world()
        pen = lane_marker(world.sheet)
        question = label("What links these three clues?", 2.05, 3.32, TEXT, 40)
        self.add(im, world, pen, question, schematic_tag())

        self.at("a child moves")
        im = march_poses(self, im, ["p3", "p2", "p3", "p2", "p3"], step_time=0.35)

        self.at("only the legs")
        leg_glow = soft_glow(px(im, *L["p2"]["legs_center"]), "#A9C8DE", 2.55, 2.95, opacity=0.30)
        im = march_poses(self, im, ["p2", "p3", "p2", "p3", "p2", "p3"], step_time=0.35,
                         during_first=(FadeIn(leg_glow, run_time=0.35),))
        im = cut_pose(self, im, "p1", run_time=0.30, during=(FadeOut(leg_glow, run_time=0.30),))

        ov = body_overlays(im, "p1")

        self.at("yet lungs")
        lung_halo = soft_glow(ov.lung_pt, BLUE, 1.55, 1.25, opacity=0.45)
        self.play(FadeIn(ov.lung), FadeIn(lung_halo), flex(ov.lung, 0.24, 1, 0.65), run_time=0.65)

        self.at("heart and a")
        heart_halo = soft_glow(ov.heart_pt, RED, 1.28, 1.08, opacity=0.52)
        self.play(FadeOut(lung_halo), FadeIn(ov.heart), FadeIn(heart_halo),
                  flex(ov.heart, 0.30, 1, 0.56), run_time=0.56)

        self.at("a tracing hand")
        pen_halo = tint_focus(pen.get_center(), TEAL, 1.45, 1.45).set_fill(opacity=0.45)
        self.play(FadeOut(heart_halo), FadeIn(pen_halo), run_time=0.45)
        self.play(pen.animate(rate_func=there_and_back).shift(DOWN * 0.30), run_time=1.25)
        self.play(FadeOut(pen_halo), run_time=0.30)

        self.at("how does one body")
        self.play(FadeIn(ov.brain), Create(ov.routes[:3]), run_time=0.40)
        dots, send = signals(ov.routes[:3], 1.65, packets=2)
        self.add(dots)
        self.play(send)
        self.remove(dots)

        self.at("how can you compare")
        chart_focus = SurroundingRectangle(world.chart[1], buff=0.055, color=GOLD,
                                           stroke_width=4, corner_radius=0.17).set_z_index(4)
        self.play(Create(chart_focus), world.chart[1].animate.set_fill("#E6C77F"), run_time=0.80)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Steady Breath, Steady Hand"
    TITLE = "Steady Breath, Steady Hand: Three Body Clues"

    def construct(self):
        self.camera.background_color = SLATE
        im = picture("p1")
        ov = body_overlays(im, "p1")
        ov.routes.set_stroke(opacity=0.55)
        world = right_world()
        pen = lane_marker(world.sheet)
        title = fit_text(self.TITLE, max_w=8.8, size=34, min_size=28, font=TITLE_FONT, max_lines=2)
        title.move_to(point(2.00, 3.30)).set_z_index(12)
        self.add(im, ov.routes[:3], ov.lung, ov.heart, ov.brain, world, pen, title, schematic_tag())
        dots, send = signals([ov.routes[0], ov.routes[2]], self.narration_s, packets=1)
        self.add(dots)
        self.play(send, flex(ov.lung, 0.18, 1, self.narration_s),
                  flex(ov.heart, 0.25, 2, self.narration_s))
        self.remove(dots)


class S02BreathingAndHeart(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        im = picture("p1")
        ov = body_overlays(im, "p1")
        ov.routes.set_stroke(opacity=0.45)
        world = right_world()
        pen = lane_marker(world.sheet)
        dim = tile(7.06, 5.90, point(3.02, -0.17), SLATE).set_fill(opacity=0.80).set_z_index(5)
        self.add(im, ov.routes[:3], ov.lung, ov.heart, ov.brain, world, pen, schematic_tag())

        self.at("start inside the chest")
        self.play(FadeOut(world.chart.rows), run_time=0.35)
        self.play(
            FadeIn(dim),
            FadeOut(ov.brain),
            FadeOut(ov.routes[:3]),
            im.animate.scale(S02_ZOOM, about_point=S02_PIVOT),
            ov.lung.animate.scale(S02_ZOOM, about_point=S02_PIVOT),
            ov.heart.animate.scale(S02_ZOOM, about_point=S02_PIVOT),
            run_time=1.45,
            rate_func=smooth,
        )

        throat_pt = px(im, *L["p1"]["throat"])
        neck_entry = throat_pt + RIGHT * 0.28

        # Place inflow/outflow arrows beside the face pointing toward the neck, clear of nose and mouth.
        flow_in = VGroup(
            curved_airflow([
                neck_entry + RIGHT * 1.15 + UP * 0.55,
                neck_entry + RIGHT * 0.62 + UP * 0.28,
                neck_entry + RIGHT * 0.14 + UP * 0.04,
            ], color=BLUE, width=5.0),
            curved_airflow([
                neck_entry + RIGHT * 1.05 + UP * 0.12,
                neck_entry + RIGHT * 0.58 + UP * 0.02,
                neck_entry + RIGHT * 0.12 + DOWN * 0.06,
            ], color=BLUE, width=3.8, opacity=0.78),
        )
        flow_out = VGroup(
            curved_airflow([
                neck_entry + RIGHT * 0.14 + UP * 0.04,
                neck_entry + RIGHT * 0.62 + UP * 0.28,
                neck_entry + RIGHT * 1.18 + UP * 0.58,
            ], color=BLUE, width=5.0),
            curved_airflow([
                neck_entry + RIGHT * 0.12 + DOWN * 0.06,
                neck_entry + RIGHT * 0.58 + UP * 0.02,
                neck_entry + RIGHT * 1.08 + UP * 0.14,
            ], color=BLUE, width=3.8, opacity=0.78),
        )

        self.at("breathing muscles move")
        self.play(Create(flow_in), ov.lung.animate.scale(1.28), run_time=1.15)
        self.play(FadeOut(flow_in), run_time=0.22)
        self.play(Create(flow_out), ov.lung.animate.scale(1 / 1.28), run_time=1.28)
        self.play(FadeOut(flow_out), run_time=0.28)

        self.at("one belly or chest")
        chest_pt = px(im, *L["p1"]["lungs_center"])
        belly_pt = px(im, *L["p1"]["belly"])
        mid_torso = (chest_pt + belly_pt) / 2
        torso_glow = soft_glow(mid_torso, BLUE, 1.45, 2.05, opacity=0.34).set_z_index(5)
        belly_hand = flat_hand_icon(belly_pt, angle=-0.92, scale=0.68)
        bracket = DoubleArrow(
            belly_pt + RIGHT * 0.72 + DOWN * 0.34,
            belly_pt + RIGHT * 0.72 + UP * 0.44,
            buff=0.0, color=BLUE, stroke_width=4.4, tip_length=0.18,
        ).set_z_index(8)
        self.play(FadeIn(torso_glow), FadeIn(belly_hand, shift=UP * 0.14), GrowFromCenter(bracket), run_time=0.65)

        self.at("rise and fall")
        breath_lbl = label("1 breath: rise and fall", 1.55, belly_pt[1], BLUE, 34)
        self.play(
            FadeIn(breath_lbl, run_time=0.44),
            flex(ov.lung, 0.28, 1, 2.45),
            flex(torso_glow, 0.22, 1, 2.45),
            belly_hand.animate(run_time=2.45, rate_func=there_and_back).shift(UP * 0.30),
            bracket.animate(run_time=2.45, rate_func=there_and_back).scale(1.22),
        )

        self.at("meanwhile the heart")
        zoomed_ov = body_overlays(im, "p1")
        vessels = zoomed_ov.vessels
        vessels.set_stroke(width=4.4, opacity=0.90)
        self.play(
            FadeOut(torso_glow), FadeOut(belly_hand), FadeOut(bracket), FadeOut(breath_lbl),
            Create(vessels),
            run_time=0.72,
        )

        self.at("heart pumps blood")
        dots, send = signals(vessels, 1.65, RED, packets=2, radius=0.13)
        self.add(dots)
        self.play(send, flex(ov.heart, 0.34, 2, 1.65))
        self.remove(dots)

        self.at("blood vessels to")
        vessel_txt = T("blood vessels", 34, "#FF968E", weight=SEMIBOLD)
        vessel_box = RoundedRectangle(
            width=vessel_txt.width + 0.44,
            height=vessel_txt.height + 0.30,
            corner_radius=0.16,
            stroke_color="#FF968E", stroke_width=2.4,
            fill_color="#1B232E", fill_opacity=0.96,
        ).move_to(vessel_txt)
        vessel_lbl = VGroup(vessel_box, vessel_txt).move_to(point(1.25, 3.28)).set_z_index(12)
        arm_vessel_pt = px(im, *L["p1"]["forearm_left"])
        vessel_leader = Line(
            vessel_lbl.get_left() + LEFT * 0.10,
            arm_vessel_pt,
            color="#FF968E", stroke_width=2.8, stroke_opacity=0.92,
        ).set_z_index(11)
        dots, send = signals(vessels, 2.70, RED, packets=3, radius=0.13)
        self.add(dots)
        self.play(
            send,
            FadeIn(vessel_lbl, run_time=0.42),
            Create(vessel_leader, run_time=0.42),
            flex(ov.heart, 0.34, 3, 2.70),
        )
        self.remove(dots)
        self.finish()


class S03PredictPulse(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        im = picture("p5")
        pa = pulse_anchors(im, "p5")
        self.add(im, schematic_tag())

        self.at("a flat hand")
        glow, beat = chest_pulse_anim(pa.heart_pt, 3.45, cycles=3)
        self.add(glow)
        self.play(
            beat,
            Succession(
                Wait(0.85),
                FadeIn(pa.left_chest, run_time=0.45),
                Create(pa.chest_leader, run_time=0.35),
            ),
        )
        self.remove(glow)
        self.add(pa.heart_glow)

        self.at("your wrist is farther")
        self.play(Create(pa.artery_vis[0]), Create(pa.artery_vis[1]), run_time=2.10)

        self.at("can you count")
        self.play(FadeIn(prediction_card()), run_time=0.55)

        self.at("two light fingertips")
        pa6 = pulse_anchors(im, "p6")
        im = crossfade_pose(
            self, im, "p6", run_time=0.14,
            during=(
                FadeOut(pa.artery_vis, run_time=0.14),
                FadeIn(pa6.artery_vis, run_time=0.14),
                FadeOut(pa.heart_glow, run_time=0.14),
                FadeIn(pa6.heart_glow, run_time=0.14),
                FadeOut(pa.chest_leader, run_time=0.14),
                FadeIn(pa6.chest_leader, run_time=0.14),
            ),
        )

        self.at("inner wrist too")
        self.play(
            FadeIn(pa6.inner_wrist, run_time=0.42),
            Create(pa6.wrist_leader, run_time=0.42),
            FadeIn(pa6.badge, shift=UP * 0.22, run_time=0.68),
        )
        self.at("too", lead=0.18)
        self.play(FadeIn(pa6.wrist_halo, scale=0.55), run_time=0.75)
        self.finish()


class S04PredictPause(NarratedScene):
    def construct(self):
        self.camera.background_color = SLATE
        im = picture("p6")
        pa = pulse_anchors(im, "p6")
        self.add(
            im, pa.artery_vis, pa.left_chest, pa.chest_leader,
            pa.inner_wrist, pa.wrist_leader, pa.badge, pa.wrist_halo,
            prediction_card(), schematic_tag(),
        )
        glow, beat = chest_pulse_anim(pa.heart_pt, self.narration_s, cycles=3, show_heart=True)
        self.add(glow)

        badge_rest = pa.badge.copy()

        def shimmer(mob, a):
            wave = np.sin(a * PI * 4) ** 2
            nxt = badge_rest.copy().scale(1.0 + 0.06 * wave)
            nxt[0].set_fill(SLATE_CARD, opacity=0.92)
            nxt[0].set_stroke(GOLD, width=2.8 + 1.8 * wave, opacity=0.70 + 0.30 * wave)
            nxt[1].set_fill(GOLD, opacity=1.0)
            mob.become(nxt)

        self.play(
            beat,
            UpdateFromAlphaFunc(pa.badge, shimmer, run_time=self.narration_s, rate_func=linear),
        )
        self.remove(glow)


class S05RevealPulse(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        im = picture("p6")
        pa = pulse_anchors(im, "p6")
        question = prediction_card()
        self.add(
            im, pa.artery_vis, pa.heart_glow, pa.left_chest, pa.chest_leader,
            pa.inner_wrist, pa.wrist_leader, pa.badge, pa.wrist_halo,
            question, schematic_tag(),
        )

        self.at("ages 8 to 10")
        age = label("Ages 8 to 10", 4.15, 3.10, TEXT, 38)
        self.play(FadeOut(question), FadeOut(pa.badge), FadeOut(pa.wrist_halo), run_time=0.25)
        self.play(FadeIn(age), run_time=0.42)
        self.remove(pa.heart_glow)
        glow, beat = chest_pulse_anim(pa.heart_pt, 1.75, cycles=2, show_heart=True)
        self.add(glow)
        self.play(beat)
        self.remove(glow)

        self.at("each beat pushes blood")
        pulse_arrivals(self, pa, 2.30, beats=2, show_heart=True)

        self.at("called a pulse")
        pulse_word = label("pulse", pa.wrist_pt[0] + 0.15, pa.wrist_pt[1] - 1.32, RED, 34)
        pulse_leader = Arrow(
            pulse_word.get_top() + UP * 0.06,
            pa.wrist_pt + DOWN * 0.12,
            buff=0.06, color=RED, stroke_width=3.0, tip_length=0.18,
        ).set_z_index(8)
        self.play(FadeIn(pulse_word), GrowArrow(pulse_leader), run_time=0.35)
        pulse_arrivals(self, pa, 2.65, beats=2, show_heart=True)

        self.at("light index and middle")
        pulse_arrivals(self, pa, 4.30, beats=3, crisp_tap=True, show_heart=True)

        self.at("lighten pressure")
        self.add(pa.heart_glow)
        lift_halo = Circle(radius=0.36, stroke_color=TEAL, stroke_width=3.6,
                           fill_color=TEAL, fill_opacity=0.18).move_to(pa.wrist_pt + UP * 0.12).set_z_index(7)
        self.play(FadeOut(pulse_word), FadeOut(pulse_leader),
                  FadeIn(lift_halo, shift=UP * 0.14), run_time=0.68)

        self.at("use the left chest")
        pa5 = pulse_anchors(im, "p5")
        im = crossfade_pose(
            self, im, "p5", run_time=0.14,
            during=(
                FadeOut(pa.artery_vis, run_time=0.14),
                FadeIn(pa5.artery_vis, run_time=0.14),
                FadeOut(pa.heart_glow, run_time=0.14),
                FadeOut(pa.chest_leader, run_time=0.14),
                FadeIn(pa5.chest_leader, run_time=0.14),
                FadeOut(lift_halo, run_time=0.14),
                FadeOut(pa.inner_wrist, run_time=0.14),
                FadeOut(pa.wrist_leader, run_time=0.14),
            ),
        )
        glow, beat = chest_pulse_anim(pa5.heart_pt, 1.45, cycles=2)
        self.add(glow)
        self.play(beat)
        self.remove(glow)
        self.add(pa5.heart_glow)

        self.at("no thumb or neck")
        caution = caution_pill("No thumb or neck").move_to(point(2.15, 3.05))
        self.play(FadeOut(age, run_time=0.25), FadeIn(caution, shift=DOWN * 0.12, run_time=0.68))
        self.finish()


class S06NervousSystem(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        im = picture("p1")
        ov = body_overlays(im, "p1")
        set_organ_opacity(ov.lung, 0.56, 0.72)
        ov.heart.set_fill(opacity=0.62).set_stroke(opacity=0.78)
        world = right_world()
        pen = lane_marker(world.sheet)
        self.add(im, ov.lung, ov.heart, world, pen, schematic_tag())

        self.at("what links those clues")
        pen_halo = tint_focus(pen.get_center(), TEAL, 1.60, 1.75).set_fill(opacity=0.48)
        self.play(FadeIn(pen_halo, scale=0.68), run_time=0.85)
        self.play(pen.animate(rate_func=there_and_back).shift(DOWN * 0.20), run_time=1.30)
        self.play(FadeOut(pen_halo), run_time=0.35)

        self.at("the nervous system")
        brain_halo = soft_glow(
            ov.brain_pt, GOLD, ov.brain.width * 1.45, ov.brain.height * 1.65, opacity=0.42
        ).set_z_index(5)
        self.play(FadeIn(ov.brain), FadeIn(brain_halo), run_time=0.95)

        self.at("brain spinal cord")
        cord_name = label("spinal cord", -5.45, 2.08, GOLD, 28)
        cord_leader = Line(
            cord_name.get_right() + RIGHT * 0.14,
            ov.spine_pts[1],
            color=GOLD, stroke_width=2.5,
        ).set_z_index(6)
        self.play(Create(ov.spine), run_time=0.65)
        self.play(FadeIn(cord_name), Create(cord_leader), run_time=0.52)

        self.at("nerves carrying messages")
        ns_name = label("nervous system", 1.85, 3.32, GOLD, 36)
        for r in ov.routes[:3]:
            r.set_stroke(width=3.0, opacity=0.92)
        for r in ov.routes[3:]:
            r.set_stroke(width=2.0, opacity=0.82)
        self.play(Create(ov.routes), FadeOut(brain_halo), run_time=0.55)
        dots, send = signals(ov.routes, 2.60, packets=2)
        self.add(dots)
        self.play(send, FadeIn(ns_name, run_time=0.44))
        self.remove(dots)

        self.at("it adjusts breathing")
        set_organ_opacity(ov.lung, 0.80, 0.92)
        lung_halo = soft_glow(ov.lung_pt, BLUE, 1.50, 1.25, opacity=0.44).set_z_index(5)
        dots, send = signals([ov.routes[0]], 1.08, packets=2)
        self.add(dots)
        self.play(send, FadeIn(lung_halo, run_time=0.38), flex(ov.lung, 0.28, 1, 1.08))
        self.remove(dots)

        self.at("heartbeats for activity")
        ov.heart.set_fill(opacity=0.88).set_stroke(opacity=0.95)
        heart_halo = soft_glow(ov.heart_pt, RED, 1.28, 1.12, opacity=0.50).set_z_index(5)
        dots, send = signals([ov.routes[1]], 1.58, packets=2)
        self.add(dots)
        self.play(
            send,
            FadeOut(lung_halo, run_time=0.36),
            FadeIn(heart_halo, run_time=0.44),
            flex(ov.heart, 0.34, 2, 1.58),
            FadeOut(VGroup(cord_name, cord_leader), run_time=0.42),
        )
        self.remove(dots)

        self.at("tells hand muscles")
        hand_glow = soft_glow(ov.hand_pt, GOLD, 0.72, 0.72, opacity=0.42).set_z_index(5)
        pen_glow = soft_glow(pen.get_center(), TEAL, 1.15, 1.15, opacity=0.32).set_z_index(3)
        dots, send = signals([ov.routes[2], ov.routes[3]], 2.45, packets=2)
        self.add(dots)
        self.play(
            send,
            FadeOut(heart_halo, run_time=0.38),
            Succession(FadeIn(hand_glow, run_time=0.40), Wait(1.55), FadeOut(hand_glow, run_time=0.50)),
            Succession(FadeIn(pen_glow, run_time=0.40), Wait(1.55), FadeOut(pen_glow, run_time=0.50)),
            pen.animate(run_time=2.45, rate_func=there_and_back).shift(DOWN * 0.26),
        )
        self.remove(dots)

        self.at("breathing heartbeats and hands")
        link_signals(self, ov, pen, 4.35)
        self.finish()


class S07SetupLanes(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        world = right_world()
        pen = lane_marker(world.sheet)
        self.add(world, pen, schematic_tag())
        sheet = world.sheet
        faint = paper(detail=True, taped=False)
        for track in faint.lanes:
            track.set_fill("#E3E8EB", opacity=0.22).set_stroke(GREY, width=1.6, opacity=0.38)
        plan = paper(detail=True, headings=True)
        closeup_desk = tabletop_closeup()

        self.at("to compare those clues")
        self.play(FadeOut(world.chart), FadeOut(sheet.tapes), FadeOut(pen), run_time=0.44)
        sheet.remove(sheet.tapes)
        world.remove(sheet)
        self.play(Transform(world.desk, closeup_desk), Transform(sheet, faint), run_time=1.25)

        self.at("draw four straight lanes")
        measure = ruler(plan.lanes[0].get_x() - 0.44)
        self.play(FadeIn(measure), run_time=0.24)
        for index, lane in enumerate(plan.lanes):
            if index:
                self.play(measure.animate.set_x(lane.get_x() - 0.44), run_time=0.20)
            self.play(Create(lane), FadeIn(plan.headings[index]), run_time=0.48)
        self.remove(*plan.headings)
        self.add(plan.headings)
        self.play(FadeOut(measure), FadeOut(sheet.lanes), run_time=0.28)

        lane = plan.lanes[0]
        h = lane.get_y()
        x = lane.get_x()
        length = dimension(point(x - 0.44, lane.get_bottom()[1]),
                           point(x - 0.44, lane.get_top()[1]))
        length_text = label("15 cm\nlong", -4.65, h, TEXT, 28)
        width_y = lane.get_bottom()[1] - 0.18
        width = dimension(point(lane.get_left()[0], width_y),
                          point(lane.get_right()[0], width_y), tick=0.08)
        width_text = label("1.5 cm wide", x + 0.28, width_y - 0.34, PAPER_INK, 24)

        self.at("each lane 15")
        self.play(Create(length), lane.animate.set_fill("#A7C9D4"), run_time=0.94)
        self.play(FadeIn(length_text), run_time=0.43)
        self.at("and 1 .5 centimeters")
        self.play(Create(width), *[track.animate.set_fill("#AED1DD") for track in plan.lanes],
                  run_time=0.91)
        self.play(FadeIn(width_text), run_time=0.49)
        self.at("tape the paper flat")
        self.play(FadeOut(VGroup(length, length_text, width, width_text)),
                  *[track.animate.set_fill("#E3E8EB") for track in plan.lanes], run_time=0.38)
        self.play(LaggedStart(*[FadeIn(tab, shift=direction * 0.15) for tab, direction in
                               zip(plan.tapes, (DR, DL, UR, UL))], lag_ratio=0.56), run_time=1.65)

        self.at("for ages 5 to 7")
        young = paper(detail=True, wide=True, headings=True)
        age = label("Ages 5–7: three rounds", 0.0, 3.30, TEXT, 32)
        self.play(FadeOut(plan.headings), Transform(plan.lanes, young.lanes), FadeIn(age), run_time=0.54)
        self.at("draw three lanes")
        self.play(FadeIn(young.headings), run_time=0.36)
        self.at("2 .5 centimeters wide", lead=0.42)
        young_width = label("2.5 cm wide", young.lanes[1].get_x(),
                            young.lanes[1].get_bottom()[1] - 0.50, PAPER_INK, 24)
        self.play(FadeIn(young_width), run_time=0.38)
        self.wait(1.50)
        self.play(FadeOut(young.headings), FadeOut(young_width), FadeOut(age), run_time=0.26)
        self.play(Transform(plan.lanes, paper(detail=True).lanes), run_time=0.46)
        self.play(FadeIn(plan.headings), run_time=0.28)
        self.finish()


class S08SameRoutine(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        im = picture("p7")
        Lp7 = L["p7"]
        sample_x = _lerp_px(Lp7["traced_lane_top_right"], Lp7["paper_top_right"], 0.35)[0]
        paper_col = sample_hex_px(im, sample_x, Lp7["traced_lane_center"][1])
        patch_top_l = _lerp_px(Lp7["traced_lane_top_left"], Lp7["traced_lane_top_right"], 0.14)
        patch_top_r = _lerp_px(Lp7["traced_lane_top_left"], Lp7["traced_lane_top_right"], 0.86)
        patch_bot_l = _lerp_px(Lp7["traced_lane_bottom_left"], Lp7["traced_lane_bottom_right"], 0.14)
        patch_bot_r = _lerp_px(Lp7["traced_lane_bottom_left"], Lp7["traced_lane_bottom_right"], 0.86)
        desk_patch = Polygon(
            px(im, patch_top_l[0], Lp7["trace_start"][1] + 2),
            px(im, patch_top_r[0], Lp7["trace_start"][1] + 2),
            px(im, patch_bot_r[0], Lp7["trace_end"][1] - 2),
            px(im, patch_bot_l[0], Lp7["trace_end"][1] - 2),
            fill_color=paper_col, fill_opacity=1.0, stroke_width=0,
        ).set_z_index(-4.5)
        self.add(im, desk_patch, schematic_tag())

        # Part 1: 10 s trace on p7 (lane boundary highlighted on desk; active tracing in zoomed inset).
        progress = ValueTracker(0.0)
        dial_center = point(4.65, 1.38)
        dial_card = tile(3.60, 2.35, point(4.65, 1.60), SLATE_CARD, GREY, 0.20).set_z_index(1)
        clock = dial(progress, dial_center, radius=0.98, color=TEAL, fmt="{:02.0f} s", scale=10, size=34).set_z_index(3)
        trace_lbl = label("10 s: trace", 4.65, 3.25, TEAL, 32)

        desk_lane_hi = Polygon(
            px(im, *Lp7["traced_lane_top_left"]),
            px(im, *Lp7["traced_lane_top_right"]),
            px(im, *Lp7["traced_lane_bottom_right"]),
            px(im, *Lp7["traced_lane_bottom_left"]),
            fill_color=TEAL, fill_opacity=0.16,
            stroke_color=TEAL, stroke_width=2.6, stroke_opacity=0.85,
        ).set_z_index(-4.2)

        inset_center = point(4.65, -1.30)
        inset_frame = tile(3.60, 2.75, inset_center, SLATE_CARD, TEAL, 0.20).set_z_index(1)
        inset_page = tile(2.15, 2.35, inset_center, PAPER, radius=0.10).set_z_index(2)
        inset_lane = tile(0.56, 1.98, inset_center, "#D8EAEC", GREY, 0.02).set_z_index(3)
        lane_top = inset_lane.get_top() + DOWN * 0.14
        lane_bot = inset_lane.get_bottom() + UP * 0.14
        inset_pen = marker(lane_top, TEAL, angle=-0.68, length=0.52).set_z_index(5)
        desk_lane_anchor = px(im, *Lp7["traced_lane_center"])
        inset_anchor = inset_frame.get_left() + DOWN * 0.25
        inset_dot = Dot(desk_lane_anchor, radius=0.065, color=TEAL).set_z_index(4)
        inset_leader = Line(
            inset_anchor,
            desk_lane_anchor,
            color=TEAL, stroke_width=2.8, stroke_opacity=0.88,
        ).set_z_index(3)
        inset_group = VGroup(
            desk_lane_hi, inset_frame, inset_page, inset_lane,
            inset_pen, inset_dot, inset_leader,
        )

        self.at("repeat the same checks")
        self.play(FadeIn(dial_card), FadeIn(clock), FadeIn(trace_lbl), FadeIn(inset_group), run_time=0.90)

        self.at("with wrist and elbow lifted")
        elbow_pt = px(im, *Lp7["elbow_left_bottom"])
        wrist_pt = px(im, *Lp7["wrist_left"])
        table_pt = px(im, *Lp7["table_surface_under_arm"])
        table_y = table_pt[1]
        bx = table_pt[0]
        gap_bracket = DoubleArrow(
            point(bx, table_y), point(bx, elbow_pt[1]),
            buff=0.0, color=GOLD, stroke_width=4.0, tip_length=0.18,
        ).set_z_index(6)
        elbow_guide = DashedLine(elbow_pt, point(bx, elbow_pt[1]), color=GOLD, stroke_width=2.4).set_z_index(5)
        wrist_guide = DashedLine(wrist_pt, point(bx, wrist_pt[1]), color=GOLD, stroke_width=2.4).set_z_index(5)
        lift_lbl = label("lifted clear", bx + 1.45, (table_y + elbow_pt[1]) / 2 + 0.15, GOLD, 28)
        clearance = VGroup(gap_bracket, elbow_guide, wrist_guide, lift_lbl)
        self.play(GrowFromCenter(gap_bracket), Create(elbow_guide), Create(wrist_guide),
                  FadeIn(lift_lbl), run_time=0.90)

        self.at("your child traces")
        trace_fracs = (0.0, 0.25, 0.50, 0.75, 1.0)
        trace_sway = (0.0, 0.012, -0.010, 0.008, 0.0)
        inset_pts = [
            lane_top + (lane_bot - lane_top) * f + RIGHT * (s * 1.10)
            for f, s in zip(trace_fracs, trace_sway)
        ]
        inset_trace = path(inset_pts, "#187684", width=5.2, smooth=True).set_z_index(4)
        inset_full = inset_trace.copy()
        inset_pen_offset = inset_pen.get_center() - lane_top

        def follow_inset(obj, alpha):
            obj.move_to(inset_full.point_from_proportion(alpha) + inset_pen_offset)

        self.play(
            Create(inset_trace, run_time=2.60, rate_func=linear),
            UpdateFromAlphaFunc(inset_pen, follow_inset, run_time=2.60, rate_func=linear),
            progress.animate(run_time=2.60, rate_func=linear).set_value(1.0),
        )

        # Part 2: Clear desk annotations & 10 s clock FIRST, then cut to relaxed p5 (left arm down) + RED dial.
        self.at("count heartbeats for 15")
        clock.clear_updaters(recursive=True)
        self.play(
            FadeOut(clearance),
            FadeOut(inset_group),
            FadeOut(inset_trace),
            FadeOut(clock),
            run_time=0.18,
        )
        self.remove(desk_patch)
        progress.set_value(0.0)
        red_clock = dial(progress, dial_center, radius=0.98, color=RED, fmt="{:02.0f} s", scale=15, size=34).set_z_index(3)
        beats_lbl = label("15 s: heartbeats", 4.65, 3.25, RED, 32)
        icon_card = tile(3.60, 2.55, inset_center, SLATE_CARD, RED, 0.20).set_z_index(1)
        small_heart = heart().scale(1.20).move_to(inset_center).set_z_index(3)
        im = cut_pose(
            self, im, "p5_relaxed", run_time=0.26,
            during=(
                swap(trace_lbl, beats_lbl, run_time=0.24),
                FadeIn(red_clock, run_time=0.24),
                FadeIn(icon_card, run_time=0.24),
                FadeIn(small_heart, run_time=0.24),
            ),
        )
        H_p5, W_p5 = im.pixel_array.shape[0], im.pixel_array.shape[1]
        heart_pt_p5 = px(im, 0.242 * W_p5, 0.574 * H_p5)
        heart_glow, beat_anim = chest_pulse_anim(heart_pt_p5, 1.20, cycles=2)
        self.add(heart_glow)
        self.play(
            progress.animate(run_time=1.20, rate_func=linear).set_value(1.0),
            beat_anim,
            flex(small_heart, 0.34, 2, 1.20),
        )
        self.remove(heart_glow)

        # Part 3: Clear RED dial & heart FIRST, then cut to calm seated p4 + right-third BLUE dial.
        self.at("then breaths for 15")
        red_clock.clear_updaters(recursive=True)
        self.play(
            FadeOut(red_clock),
            FadeOut(icon_card),
            FadeOut(small_heart),
            run_time=0.18,
        )
        progress.set_value(0.0)
        blue_clock = dial(progress, dial_center, radius=0.98, color=BLUE, fmt="{:02.0f} s", scale=15, size=34).set_z_index(3)
        breaths_lbl = label("15 s: breaths", 4.65, 3.25, BLUE, 32)
        blue_card = tile(3.60, 2.55, inset_center, SLATE_CARD, BLUE, 0.20).set_z_index(1)
        small_lungs = lungs().scale(0.84).move_to(inset_center).set_z_index(3)
        im = cut_pose(self, im, "p4")
        ov4 = body_overlays(im, "p4")
        lung_glow = soft_glow(ov4.lung_pt, BLUE, 1.50, 1.25, opacity=0.40).set_z_index(5)
        self.play(
            swap(beats_lbl, breaths_lbl, run_time=0.26),
            FadeIn(blue_clock, run_time=0.26),
            FadeIn(blue_card, run_time=0.26),
            FadeIn(small_lungs, run_time=0.26),
            FadeIn(lung_glow, run_time=0.26),
            FadeIn(ov4.lung, run_time=0.26),
        )
        self.play(
            progress.animate(run_time=1.55, rate_func=linear).set_value(1.0),
            flex(ov4.lung, 0.28, 1, 1.55),
            flex(lung_glow, 0.24, 1, 1.55),
            flex(small_lungs, 0.28, 1, 1.55),
        )

        # Part 4: Clean full observation chart (all cells '–'), small 4-lane sheet, border-touch example.
        self.at("record both counts")
        blue_clock.clear_updaters(recursive=True)
        chart = observation_chart("–", detail=True)
        carried_sheet = paper().shift(RIGHT * 1.00)
        small_lane = carried_sheet.lanes[0]
        small_trace = Line(small_lane.get_top() + DOWN * 0.18, small_lane.get_bottom() + UP * 0.17,
                           color="#187684", stroke_width=5.2).set_z_index(2)
        self.play(
            FadeOut(im, run_time=0.26),
            FadeOut(lung_glow, run_time=0.24),
            FadeOut(ov4.lung, run_time=0.24),
            FadeOut(VGroup(dial_card, blue_clock, blue_card, small_lungs, breaths_lbl), run_time=0.26),
            FadeIn(chart, run_time=0.38),
            FadeIn(carried_sheet, run_time=0.38),
            FadeIn(small_trace, run_time=0.38),
        )

        self.at("the lines look")
        self.play(small_trace.animate(rate_func=there_and_back).set_stroke(color=TEAL, width=8.0),
                  run_time=0.55)

        example = tile(0.88, 3.66, point(5.78, -0.24), PAPER, GREY, 0.06)
        touch = example.get_right() + UP * 0.29
        line = path([(5.66, 1.31), (5.70, 0.68), tuple(touch[:2]),
                     (5.72, -0.65), (5.76, -1.70)], "#187684", 5, smooth=False).set_z_index(2)
        self.at("edge hits")
        self.play(FadeIn(example, run_time=0.22), Create(line, run_time=0.62))

        self.at("called border touches")
        hit = Dot(touch, radius=0.11, color=DEEP_RED).set_z_index(4)
        border = label("border touch", 4.85, 3.02, TEXT, 30)
        self.play(FadeIn(hit, scale=0.6), FadeIn(border), run_time=0.42)
        self.wait(1.10)
        self.play(FadeOut(VGroup(example, line, hit, border)), run_time=0.40)
        self.finish()


class S09TheRounds(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        im = picture("p4")
        world = right_world(lane_marks="?")
        sheet = world.sheet
        self.add(im, world, schematic_tag())

        self.at("change what comes before")
        first_outline = lane_outline(sheet, 0)
        pen = lane_marker(sheet, 0)
        self.play(FadeIn(pen, shift=DOWN * 0.30), run_time=0.58)
        self.play(Create(first_outline), run_time=0.85)

        self.at("round one follows")
        round_1 = label("Round 1: quiet sitting", 0.70, 3.32, TEXT, 32)
        sit = label("1 min sit", 5.20, 3.32, TEAL, 32)
        calm_glow = soft_glow(px(im, *L["p4"]["lungs_center"]), BLUE, 1.25, 0.98, opacity=0.28).set_z_index(4)
        self.play(FadeIn(round_1), FadeIn(sit), FadeIn(calm_glow), run_time=0.55)
        self.play(flex(calm_glow, 0.16, 1, 1.65))

        self.at("round two follows")
        second_outline = lane_outline(sheet, 1)
        round_2 = label("Round 2: brisk moving", 0.70, 3.32, TEXT, 32)
        move = label("30 s move", 5.20, 3.32, ORANGE_MARKER, 32)
        im = cut_pose(
            self, im, "p2", run_time=0.40,
            during=(
                FadeOut(calm_glow, run_time=0.28),
                swap(round_1, round_2, 0.36),
                swap(sit, move, 0.36),
                FadeOut(first_outline, run_time=0.30),
                Create(second_outline, run_time=0.38),
                Transform(pen, lane_marker(sheet, 1), run_time=0.38),
            ),
        )
        im = march_poses(
            self, im, ["p3", "p2", "p3", "p2", "p3", "p2", "p3", "p2", "p3", "p2"],
            step_time=0.32,
        )

        self.at("round three adds")
        third_outline = lane_outline(sheet, 2)
        round_3 = label("Round 3: move + slow breaths", 0.95, 3.32, TEXT, 26)
        if round_3.width > 5.3:
            round_3.scale_to_fit_width(5.3)
        round_3.move_to(point(0.95, 3.32))
        im = cut_pose(
            self, im, "p3", run_time=0.30,
            during=(
                swap(round_2, round_3, 0.22),
                FadeOut(second_outline, run_time=0.22),
                Create(third_outline, run_time=0.28),
                Transform(pen, lane_marker(sheet, 2), run_time=0.28),
            ),
        )
        im = march_poses(self, im, ["p2", "p3", "p2"], step_time=0.30)

        self.at("seated minute")
        minute = label("1 min sit", 5.20, 3.32, TEAL, 32)
        im = cut_pose(self, im, "p4", run_time=0.42, during=(swap(move, minute, 0.40),))
        chest_pt = px(im, *L["p4"]["lungs_center"])
        ring = breath_ring(chest_pt)
        self.play(FadeIn(ring, scale=0.72), run_time=0.42)
        self.play(ring.animate(run_time=1.80, rate_func=there_and_back).scale(1.28).set_fill(opacity=0.44))

        self.at("count to three in")
        breath_in = label("1, 2, 3 in", 5.20, 3.32, BLUE, 32)
        breath_out = label("1, 2, 3 out", 5.20, 3.32, BLUE, 32)
        self.play(
            swap(minute, breath_in, 0.40),
            ring.animate(run_time=0.92).scale(1.26).set_fill(opacity=0.44),
        )

        self.at("three out like")
        self.play(
            swap(breath_in, breath_out, 0.42),
            ring.animate(run_time=1.85).scale(1 / 1.26).set_fill(opacity=0.22),
        )
        self.play(FadeOut(ring), run_time=0.30)
        self.finish()


class S10Round4AndSafety(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        im = picture("p4")
        world = right_world(lane_marks="?")
        sheet = world.sheet
        focus = lane_outline(sheet, 2)
        pen = lane_marker(sheet, 2)
        self.add(im, world, focus, pen, schematic_tag())

        self.at("round 3 mixes")
        sitting = boxed_label("sitting still", TEXT, 28).move_to(point(0.65, 3.32)).set_z_index(12)
        slow = boxed_label("slow breaths", BLUE, 28).move_to(point(3.65, 3.32)).set_z_index(12)
        self.play(FadeIn(sitting), run_time=0.55)

        self.at("and slow breathing")
        chest_pt = px(im, *L["p4"]["lungs_center"])
        ring = breath_ring(chest_pt)
        self.play(Create(ring), run_time=0.42)
        self.play(
            FadeIn(slow, run_time=0.45),
            ring.animate(run_time=1.62, rate_func=there_and_back).scale(1.22).set_fill(opacity=0.40),
        )

        self.at("order and effort")
        order = label("Order and effort", 2.20, 3.32, TEXT, 34)
        self.play(FadeOut(VGroup(sitting, slow, ring)), run_time=0.32)
        self.play(FadeIn(order), run_time=0.44)
        chart_frame = SurroundingRectangle(world.chart[1], buff=0.06, color=GOLD,
                                           stroke_width=4, corner_radius=0.16).set_z_index(4)
        self.play(Create(chart_frame), run_time=1.35)

        self.at("comparing round 4")
        fourth = lane_outline(sheet, 3, GOLD)
        fair = label("Round 4: fair test?", 2.20, 3.32, TEXT, 36)
        placeholder = sheet.marks[3]
        badge = boxed_label("?", PAPER_INK, 30, pad=0.08, stroke=0,
                            fill_opacity=0.22).move_to(placeholder).set_z_index(4)
        badge.box.set_fill(GOLD, opacity=0.32)
        self.play(FadeOut(order), FadeOut(chart_frame), FadeOut(focus), FadeOut(pen),
                  FadeOut(placeholder), run_time=0.38)
        self.play(FadeIn(fair), Create(fourth), run_time=0.60)
        self.play(FadeIn(badge, shift=DOWN * 0.45), run_time=0.68)

        self.at("slow breathing alone")
        underline = Line(fair.get_left() + DOWN * 0.28, fair.get_right() + DOWN * 0.28,
                         color=GOLD, stroke_width=4).set_z_index(12)
        self.play(Create(underline), run_time=1.25)

        self.at("stay close")
        stay = label("Stay close", 1.80, 3.32, TEXT, 36)
        self.play(
            FadeOut(fair, run_time=0.24),
            FadeOut(underline, run_time=0.24),
            FadeOut(fourth, run_time=0.24),
            swap(badge, placeholder, 0.26),
        )
        self.play(FadeIn(stay, run_time=0.26))

        toy, ball = floor_items()
        self.at("clear the floor")
        self.add(toy, ball)
        self.play(toy.animate.shift(LEFT * 0.75), ball.animate.shift(DOWN * 0.55 + RIGHT * 0.45), run_time=0.78)
        self.play(FadeOut(toy), FadeOut(ball), run_time=0.22)

        self.at("gentle marching if")
        gentle = label("Gentle marching", 1.80, 3.32, TEXT, 35)
        im = cut_pose(self, im, "p_gentle_l", run_time=0.44, during=(swap(stay, gentle, 0.36),))
        im = march_poses(self, im, ["p1", "p_gentle_r", "p1", "p_gentle_l"], step_time=0.42)

        self.at("keep breaths soft")
        im = cut_pose(self, im, "p4", run_time=0.42, during=(FadeOut(gentle, run_time=0.36),))
        ring = breath_ring(px(im, *L["p4"]["lungs_center"]))
        self.add(ring)
        self.play(ring.animate(run_time=1.45, rate_func=there_and_back).scale(1.22).set_fill(opacity=0.38))

        self.at("stop right away")
        stop = label("Stop if uncomfortable", 1.90, 3.32, TEXT, 35)
        mark_at = point(-1.12, 0.75)
        pause = VGroup(
            Circle(radius=0.36, stroke_color=BLUE, stroke_width=4).move_to(mark_at),
            *[tile(0.072, 0.32, mark_at + point(dx, 0), BLUE, radius=0.030) for dx in (-0.085, 0.085)],
        ).set_z_index(8)
        self.play(FadeOut(ring, run_time=0.45), FadeIn(pause, scale=0.82, run_time=0.55), FadeIn(stop, run_time=0.55))
        self.finish()


class S11WrapupReturn(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        im = picture("p4")
        world = right_world()
        sheet, chart = world.sheet, world.chart
        self.add(im, world, schematic_tag())

        self.at("when testing ends")
        traces = schematic_traces(sheet)
        for i, (trace, lane) in enumerate(zip(traces, sheet.lanes)):
            tint = "#F4DBC2" if i == 1 else "#C9E3E7"
            self.play(Create(trace), lane.animate.set_fill(tint), run_time=0.58)

        self.at("beside the chart")
        chart_frame = SurroundingRectangle(chart[1], buff=0.07, color=GOLD,
                                           stroke_width=4, corner_radius=0.17).set_z_index(4)
        self.play(Create(chart_frame), chart[1].animate.set_fill("#E6C77F"), run_time=1.00)

        self.at("children's counts can differ")
        first_rows = VGroup(*[SurroundingRectangle(row, buff=0.10, color=TEAL,
                                                  corner_radius=0.07, stroke_width=3).set_z_index(4)
                              for row in chart.rows[:2]])
        self.play(FadeOut(chart_frame), chart[1].animate.set_fill(PAPER),
                  LaggedStart(*[Create(row) for row in first_rows], lag_ratio=0.42),
                  run_time=1.25)

        self.at("rounds can match or vary")
        third = lane_outline(sheet, 2)
        fourth = lane_outline(sheet, 3)
        self.play(FadeOut(first_rows), Create(third), sheet.lanes[2].animate.set_fill("#86C3CB"),
                  run_time=0.60)
        self.play(Create(fourth), sheet.lanes[3].animate.set_fill("#86C3CB"), run_time=0.65)
        self.play(FadeOut(VGroup(third, fourth)),
                  *[lane.animate.set_fill("#C9E3E7") for lane in sheet.lanes[2:]], run_time=0.60)

        self.at("this game compares")
        name = label("One child’s own rounds", 2.46, 3.32, TEXT, 36)
        compare = SurroundingRectangle(VGroup(sheet.page, chart[1]), buff=0.11, color=GOLD,
                                       stroke_width=3.6, corner_radius=0.18).set_z_index(4)
        self.play(FadeIn(name, run_time=0.68), Create(compare), run_time=2.20)
        self.play(FadeOut(compare), run_time=0.52)

        self.at("one steady setup")
        ov = body_overlays(im, "p4")
        pen = lane_marker(sheet, 0)
        self.play(
            FadeOut(name, run_time=0.32),
            FadeIn(ov.lung, run_time=0.65),
            FadeIn(ov.heart, run_time=0.65),
            FadeIn(ov.brain, run_time=0.65),
            Create(ov.spine, run_time=0.65),
            Create(ov.routes, run_time=0.65),
            FadeIn(pen, run_time=0.55),
            run_time=0.78,
        )

        self.at("lets lungs heart")
        link_signals(self, ov, pen, 3.70, below_face=True)
        self.finish()


class S12End(EndCard):
    LINE = "Compare breaths, heartbeats, and tracing to see what changes across rounds."
