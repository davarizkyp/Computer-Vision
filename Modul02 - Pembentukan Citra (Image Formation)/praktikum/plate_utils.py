import cv2
import numpy as np
import os
import hashlib


def _order_points(pts):
    rect = np.zeros((4, 2), dtype="float32")
    s = pts.sum(axis=1)
    rect[0] = pts[np.argmin(s)]
    rect[2] = pts[np.argmax(s)]
    diff = np.diff(pts, axis=1)
    rect[1] = pts[np.argmin(diff)]
    rect[3] = pts[np.argmax(diff)]
    return rect


def correct_perspective(img, pts_src, output_size=None):
    """Warp perspektif dari quad `pts_src` ke tampilan tegak.
    Mengembalikan (warped_image, H).
    """
    rect = _order_points(pts_src)
    (tl, tr, br, bl) = rect
    widthA = np.linalg.norm(br - bl)
    widthB = np.linalg.norm(tr - tl)
    maxWidth = max(int(widthA), int(widthB))
    heightA = np.linalg.norm(tr - br)
    heightB = np.linalg.norm(tl - bl)
    maxHeight = max(int(heightA), int(heightB))

    # Enforce minimum sizes to avoid extremely thin results
    maxWidth = max(64, maxWidth)
    maxHeight = max(24, maxHeight)

    dst = np.array([[0, 0], [maxWidth - 1, 0], [maxWidth - 1, maxHeight - 1], [0, maxHeight - 1]], dtype="float32")
    M = cv2.getPerspectiveTransform(rect, dst)
    warped = cv2.warpPerspective(img, M, (maxWidth, maxHeight), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    return warped, M


def _is_informative(img):
    if img is None:
        return False
    if len(img.shape) == 3:
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    else:
        gray = img
    # If nearly uniform or too dark/bright, consider uninformative
    if gray.size == 0:
        return False
    v = float(np.var(gray))
    if v < 20.0:
        return False
    # Enough unique intensities
    uniq = np.unique(gray)
    if uniq.size < 20:
        return False
    return True


def _has_text_like_structure(img):
    """Heuristic: check if warped plate contains multiple character-like blobs.
    Returns True if we see a plausible number of character blobs.
    """
    if img is None:
        return False
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY) if len(img.shape) == 3 else img
    # normalize size for analysis
    h, w = gray.shape
    if h == 0 or w == 0:
        return False
    scale = max(1.0, 180.0 / float(max(w, h)))
    small = cv2.resize(gray, (int(w * scale), int(h * scale)), interpolation=cv2.INTER_AREA)
    # adaptive threshold and morphological ops to isolate characters
    th = cv2.adaptiveThreshold(small, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY_INV, 15, 9)
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3))
    th = cv2.morphologyEx(th, cv2.MORPH_OPEN, kernel)
    contours, _ = cv2.findContours(th, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    char_like = 0
    sw, sh = small.shape[1], small.shape[0]
    for c in contours:
        x, y, ww, hh = cv2.boundingRect(c)
        if ww < 3 or hh < 8:
            continue
        aspect = ww / float(hh)
        # character-like bounding boxes are usually tall-ish
        if 0.1 <= aspect <= 1.2 and hh > 0.08 * sh and ww < 0.4 * sw:
            char_like += 1
    # plausibility: plates usually have 4..10 characters
    return 3 <= char_like <= 12


def fallback_crop_from_contour(img, pts_src, pad_ratio=0.05):
    """Crop bounding rect around contour pts_src with small padding."""
    rect = _order_points(pts_src)
    xs = rect[:, 0]
    ys = rect[:, 1]
    h_img, w_img = img.shape[:2]
    x0 = max(0, int(np.min(xs) - pad_ratio * w_img))
    x1 = min(w_img, int(np.max(xs) + pad_ratio * w_img))
    y0 = max(0, int(np.min(ys) - pad_ratio * h_img))
    y1 = min(h_img, int(np.max(ys) + pad_ratio * h_img))
    crop = img[y0:y1, x0:x1].copy()
    return crop


def detect_plate(img, debug=False):
    """Detect plate area with heuristics; try rotations/scales if needed.
    Returns (plate_img_or_None, pts_or_None).
    """
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    gray = cv2.bilateralFilter(gray, 9, 75, 75)
    edged = cv2.Canny(gray, 50, 200)

    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (5, 5))
    closed = cv2.morphologyEx(edged, cv2.MORPH_CLOSE, kernel)
    contours, _ = cv2.findContours(closed, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    candidates = []
    h, w = gray.shape
    for cnt in contours:
        area = cv2.contourArea(cnt)
        if area < (w * h) * 0.001:
            continue
        peri = cv2.arcLength(cnt, True)
        approx = cv2.approxPolyDP(cnt, 0.03 * peri, True)
        if len(approx) == 4:
            pts = approx.reshape(4, 2)
            rect = _order_points(pts)
            (tl, tr, br, bl) = rect
            widthA = np.linalg.norm(br - bl)
            widthB = np.linalg.norm(tr - tl)
            heightA = np.linalg.norm(tr - br)
            heightB = np.linalg.norm(tl - bl)
            width = max(int(widthA), int(widthB))
            height = max(int(heightA), int(heightB))
            if height == 0:
                continue
            aspect = float(width) / float(height)
            if 2.0 <= aspect <= 6.0 and width > 50 and height > 12:
                candidates.append((area, rect.astype(np.float32)))

    if candidates:
        candidates.sort(key=lambda x: x[0], reverse=True)
        _, best = candidates[0]
        plate, H = correct_perspective(img, best)
        # require both informative image and presence of text-like structure
        if _is_informative(plate) and _has_text_like_structure(plate):
            return plate, best
        fb = fallback_crop_from_contour(img, best)
        if _is_informative(fb) and _has_text_like_structure(fb):
            return fb, best

    # try rotations / scales
    rotations = [-25, -15, -8, 8, 15, 25]
    scales = [1.0, 0.85, 0.7]
    for s in scales:
        if s != 1.0:
            h0, w0 = img.shape[:2]
            img_s = cv2.resize(img, (int(w0 * s), int(h0 * s)), interpolation=cv2.INTER_AREA)
        else:
            img_s = img
        for ang in rotations:
            (h_s, w_s) = img_s.shape[:2]
            M = cv2.getRotationMatrix2D((w_s // 2, h_s // 2), ang, 1.0)
            img_r = cv2.warpAffine(img_s, M, (w_s, h_s), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
            gray_r = cv2.cvtColor(img_r, cv2.COLOR_BGR2GRAY)
            gray_r = cv2.bilateralFilter(gray_r, 9, 75, 75)
            edged_r = cv2.Canny(gray_r, 50, 200)
            closed_r = cv2.morphologyEx(edged_r, cv2.MORPH_CLOSE, kernel)
            contours_r, _ = cv2.findContours(closed_r, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            cand_list = []
            for cnt in contours_r:
                area = cv2.contourArea(cnt)
                if area < (w_s * h_s) * 0.001:
                    continue
                peri = cv2.arcLength(cnt, True)
                approx = cv2.approxPolyDP(cnt, 0.03 * peri, True)
                if len(approx) == 4:
                    pts = approx.reshape(4, 2)
                    rect = _order_points(pts)
                    (tl, tr, br, bl) = rect
                    widthA = np.linalg.norm(br - bl)
                    widthB = np.linalg.norm(tr - tl)
                    heightA = np.linalg.norm(tr - br)
                    heightB = np.linalg.norm(tl - bl)
                    width = max(int(widthA), int(widthB))
                    height = max(int(heightA), int(heightB))
                    if height == 0:
                        continue
                    aspect = float(width) / float(height)
                    if 2.0 <= aspect <= 6.0 and width > 40 and height > 10:
                        cand_list.append((area, rect.astype(np.float32)))
                if cand_list:
                    cand_list.sort(key=lambda x: x[0], reverse=True)
                    _, best_r = cand_list[0]
                    plate_r, H = correct_perspective(img_r, best_r)
                    if _is_informative(plate_r) and _has_text_like_structure(plate_r):
                        return plate_r, None
                    fb = fallback_crop_from_contour(img_r, best_r)
                    if _is_informative(fb) and _has_text_like_structure(fb):
                        return fb, None

    return None, None


def gamma_correction(img, gamma=1.5):
    inv = 1.0 / float(gamma)
    table = np.array([((i / 255.0) ** inv) * 255 for i in np.arange(256)]).astype('uint8')
    return cv2.LUT(img, table)


def make_plate_id(img):
    # create short id from resized grayscale bytes
    if img is None:
        return 'none'
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY) if len(img.shape) == 3 else img
    small = cv2.resize(gray, (120, 40), interpolation=cv2.INTER_AREA)
    bh = hashlib.sha1(small.tobytes()).hexdigest()[:10]
    return bh


def save_plate(img, plate_id, output_dir, prefix="plate", timestamp=None):
    os.makedirs(output_dir, exist_ok=True)
    from datetime import datetime
    tsfn = datetime.now().strftime("%Y%m%d_%H%M%S")
    fname = f"{prefix}_{plate_id}_{tsfn}.png"
    path = os.path.join(output_dir, fname)
    h, w = img.shape[:2]
    target_h = max(60, h)
    if h < target_h and h > 0:
        scale = target_h / float(h)
        img = cv2.resize(img, (int(w * scale), int(target_h)), interpolation=cv2.INTER_CUBIC)
    # overlay timestamp text if provided
    img_out = img.copy()
    if timestamp:
        try:
            font = cv2.FONT_HERSHEY_SIMPLEX
            txt = str(timestamp)
            (tw, th), _ = cv2.getTextSize(txt, font, 0.6, 2)
            pad = 6
            x = 6
            y = img_out.shape[0] - 6
            # draw semi-transparent rectangle
            rect_btm = img_out.shape[0] - (th + pad * 2)
            cv2.rectangle(img_out, (0, rect_btm), (tw + pad * 2, img_out.shape[0]), (255, 255, 255), -1)
            cv2.putText(img_out, txt, (x + pad, y - pad), font, 0.6, (0, 0, 0), 2, cv2.LINE_AA)
        except Exception:
            pass
    cv2.imwrite(path, img_out)
    return path

