import cv2
import numpy as np

# ── Palette (BGR) ─────────────────────────────────────────────────────────────
C_BG        = ( 8,  10,  16)   # deep space black
C_PANEL     = (14,  18,  28)   # card background
C_BORDER    = ( 0, 220, 255)   # electric cyan border
C_HEADER_BG = (20,  28,  50)   # header band
C_ACCENT    = ( 0, 200, 255)   # gold/amber – value text
C_LABEL     = (120, 160, 180)  # muted blue-grey – label
C_WHITE     = (235, 240, 245)  # header text
C_DIVIDER   = ( 35,  50,  80)  # row divider
C_GLOW_VAL  = (  0,  50,  70)  # glow behind values
C_GLOW_HDR  = (  0,  40,  20)  # glow behind header
C_TICK      = ( 0, 200, 255)   # left accent tick

FT = cv2.FONT_HERSHEY_DUPLEX
FM = cv2.FONT_HERSHEY_SIMPLEX


# ── Helpers ───────────────────────────────────────────────────────────────────
def _fill(img, x1, y1, x2, y2, color, alpha=1.0):
    if alpha >= 1.0:
        cv2.rectangle(img, (x1,y1), (x2,y2), color, -1)
    else:
        ov = img.copy()
        cv2.rectangle(ov, (x1,y1), (x2,y2), color, -1)
        cv2.addWeighted(ov, alpha, img, 1-alpha, 0, img)

def _border(img, x1, y1, x2, y2, color, r=10, t=2):
    segs = [((x1+r,y1),(x2-r,y1)),((x2,y1+r),(x2,y2-r)),
            ((x2-r,y2),(x1+r,y2)),((x1,y2-r),(x1,y1+r))]
    arcs = [(x2-r,y1+r,270,360),(x2-r,y2-r,0,90),
            (x1+r,y2-r,90,180),(x1+r,y1+r,180,270)]
    for p,q in segs: cv2.line(img,p,q,color,t,cv2.LINE_AA)
    for cx,cy,s,e in arcs: cv2.ellipse(img,(cx,cy),(r,r),0,s,e,color,t,cv2.LINE_AA)

def _brackets(img, x1, y1, x2, y2, color, L=20, t=3):
    segs = [((x1,y1),(x1+L,y1)),((x1,y1),(x1,y1+L)),
            ((x2-L,y1),(x2,y1)),((x2,y1),(x2,y1+L)),
            ((x1,y2-L),(x1,y2)),((x1,y2),(x1+L,y2)),
            ((x2-L,y2),(x2,y2)),((x2,y2-L),(x2,y2))]
    for p,q in segs: cv2.line(img,p,q,color,t,cv2.LINE_AA)

def _glow(img, text, pos, font, scale, color, t, glow_col, spread=4):
    x,y = pos
    for d in [spread, spread//2]:
        cv2.putText(img,text,(x,y),font,scale,glow_col,t+d,cv2.LINE_AA)
    cv2.putText(img,text,(x,y),font,scale,color,t,cv2.LINE_AA)

def _scan(img, x1, y1, x2, y2, step=3, alpha=0.06):
    ov = img.copy()
    for y in range(y1,y2,step): cv2.line(ov,(x1,y),(x2,y),(0,0,0),1)
    cv2.addWeighted(ov,alpha,img,1-alpha,0,img)

def _tw(text, font, scale, t=1):
    (w,_),_ = cv2.getTextSize(text,font,scale,t)
    return w

def _th(font, scale, t=1):
    (_,h),_ = cv2.getTextSize("Ag",font,scale,t)
    return h


# ── Main ──────────────────────────────────────────────────────────────────────
def draw_plate_results(img: np.ndarray, results: list, webcam=False) -> np.ndarray:
    """
    Returns a NEW image = original car image + a premium info banner appended below.
    The car image itself is only annotated with clean corner brackets on the plate.
    """
    ih, iw = img.shape[:2]

    # ── 1. Annotate plate on the car image (brackets only, no panel) ──────────
    for r in results:
        x1,y1,x2,y2 = r["bbox"]
        # subtle glow fill inside plate box
        box_color = C_BORDER

        if r.get(
            "watchlist",
            False
        ):
            box_color = (
                0,
                0,
                255
            )

        _fill(
            img,
            x1,y1,x2,y2,
            box_color,
            alpha=0.12
        )

        _brackets(
            img,
            x1,y1,x2,y2,
            box_color,
            L=18,
            t=3
        )

        _border(
            img,
            x1,y1,x2,y2,
            box_color,
            r=5,
            t=1
        )
        # small label above plate
        track_id = r.get(
            "track_id",
            "-"
        )

        label_txt = (
            f"#{track_id}"
        )
        lw = _tw(label_txt, FM, 0.45)
        lx = x1 + (x2-x1-lw)//2
        ly = max(y1-8, 14)
        cv2.putText(img, label_txt, (lx, ly), FM, 0.45, C_BORDER, 1, cv2.LINE_AA)

    # ── 2. Build the info banner ───────────────────────────────────────────────
    # Layout constants
    COLS       = 2       # number of columns in the grid
    HPAD       = 18         # horizontal padding inside each cell
    VPAD       = 10         # vertical padding inside each cell
    HDR_H      = 52         # header strip height
    CELL_H     = 58         # height of each data cell
    BORDER_T   = 2
    SEP        = 1          # column separator thickness

    # Collect all rows from all results
    all_rows = []

    for r in results:
        det   = r.get("details", {})
        valid = det.get("valid", False)
        plate = r.get("plate","UNKNOWN")
        if valid:
            all_rows += [

                ("PLATE NUMBER", plate),

                ("STATE",
                det.get("state_name","—")),

                ("RTO OFFICE",
                det.get("office","—")),

                ("DISTRICT",
                det.get("district","—")),

                ("SERIES",
                det.get("series","—")),

                ("NUMBER",
                str(det.get("number","—"))),

                ("CONFIDENCE",
                f"{r.get('confidence',0):.1f}%"),

                ("MAP",
                "AVAILABLE"
                if (
                    det.get("lat")
                    and
                    det.get("lon")
                )
                else "N/A")
            ]
        else:
            all_rows += [
                ("PLATE NUMBER", plate),
                ("STATUS",       "UNRECOGNISED"),
            ]

    if not all_rows:

            all_rows = [

                ("STATUS",
                "NO VEHICLE DETECTED")

            ]

    # How many rows do we need?  lay them in COLS columns
    MAX_ROWS = 24
    all_rows = all_rows[:MAX_ROWS]
    n = len(all_rows)
    rows_per_col = int(np.ceil(n / COLS))
    # Banner width = same as image width (or at least 640)
    BW = iw
    CELL_W = BW // COLS

    BH = max(
        340,
        HDR_H + rows_per_col * CELL_H + BORDER_T * 2 + 6
    )

    # Build blank banner
    banner = np.zeros((BH, BW, 3), dtype=np.uint8)
    banner[:] = C_BG

    # scanlines
    _scan(banner, 0, 0, BW, BH, step=3, alpha=0.10)

    # ── 2a. Header strip ──────────────────────────────────────────────────────
    _fill(banner, 0, 0, BW, HDR_H, C_HEADER_BG, alpha=1.0)
    cv2.line(banner, (0, HDR_H), (BW, HDR_H), C_BORDER, 2, cv2.LINE_AA)

    # [>] icon
    _glow(banner, "[>]", (18, 36), FT, 0.78, C_BORDER, 1, C_GLOW_HDR, 5)
    # Title
    _glow(banner, "PLATE  DETAILS", (80, 36), FT, 0.88, C_WHITE, 1, (10,10,30), 4)

    # Status dot top-right
    dx, dy = BW-28, HDR_H//2
    cv2.circle(banner,(dx,dy), 9, C_BORDER,-1,cv2.LINE_AA)
    cv2.circle(banner,(dx,dy),13, C_BORDER, 1,cv2.LINE_AA)
    cv2.circle(banner,(dx,dy), 4, C_WHITE, -1,cv2.LINE_AA)

    # ── 2b. Column separators ─────────────────────────────────────────────────
    for col in range(1, COLS):
        cx = col * CELL_W
        cv2.line(banner, (cx, HDR_H), (cx, BH), C_DIVIDER, 1, cv2.LINE_AA)

    # ── 2c. Data cells ────────────────────────────────────────────────────────
    for idx, (label, value) in enumerate(all_rows):
        col  = idx % COLS
        row  = idx // COLS
        cx1  = col  * CELL_W
        cx2  = cx1  + CELL_W
        cy1  = HDR_H + BORDER_T + row * CELL_H
        cy2  = cy1  + CELL_H

        # alternating row shade (per visual row, all columns)
        shade = (18,24,38) if row%2==0 else (12,16,26)
        _fill(banner, cx1+1, cy1, cx2-1, cy2, shade, alpha=1.0)

        # bottom divider
        cv2.line(banner,(cx1+8,cy2-1),(cx2-8,cy2-1), C_DIVIDER, 1, cv2.LINE_AA)

        # left accent bar
        cv2.rectangle(banner,(cx1+2,cy1+8),(cx1+5,cy2-8), C_BORDER,-1)

        # label – top of cell, small muted
        cv2.putText(banner, label,
                    (cx1+HPAD, cy1+VPAD+12),
                    FM, 0.37, C_LABEL, 1, cv2.LINE_AA)

        # value – bottom of cell, large gold, right-aligned within cell
        VAL_SC = 0.60
        vw = _tw(value, FT, VAL_SC)
        # if value is too wide, shrink scale
        max_w = CELL_W - HPAD*2 - 10
        sc = VAL_SC
        while vw > max_w and sc > 0.30:
            sc -= 0.04
            vw = _tw(value, FT, sc)
        vx = cx2 - HPAD - vw
        vy = cy2 - VPAD - 4
        _glow(banner, value, (vx, vy), FT, sc, C_ACCENT, 1, C_GLOW_VAL, 3)

    # ── 2d. Outer border on banner ────────────────────────────────────────────
    cv2.putText(

        banner,

        "[M] MAP   [R] REPORT   [S] SAVE   [D] DASHBOARD",

        (20, BH - 20),

        FM,

        0.55,

        C_BORDER,

        1,

        cv2.LINE_AA

    )
    cv2.rectangle(banner, (0,0), (BW-1,BH-1), C_BORDER, 2)

    # ── 3. Stack: car image on top, banner below ───────────────────────────────

    # thin separator line between image and banner
    sep_line = np.full(
        (3, BW, 3),
        C_BORDER,
        dtype=np.uint8
    )

    if webcam:

        banner = cv2.resize(
            banner,
            (
                img.shape[1],
                180
            )
        )

        result = np.vstack([
            img,
            banner
        ])

    else:

        result = np.vstack([
            img,
            sep_line,
            banner
        ])

    return result


# ── Standalone test ────────────────────────────────────────────────────────────
if __name__ == "__main__":
    import os
    from utils.plate_reader import PlateReader

    MODEL_PATH = "models/best.pt"
    IMAGE_PATH = input("Enter image path: ").strip()

    reader = PlateReader(MODEL_PATH)
    img    = cv2.imread(IMAGE_PATH)
    if img is None:
        print("Image not found:", IMAGE_PATH); exit()

    results = reader.detect(img)
    out     = draw_plate_results(img, results)

    print("\n" + "="*60)
    for r in results:
        print("Plate   :", r["plate"])
        print("Details :", r["details"])
        print("="*60)

    os.makedirs("outputs", exist_ok=True)
    path = "outputs/result.jpg"
    cv2.imwrite(path, out, [cv2.IMWRITE_JPEG_QUALITY, 97])
    print("\nSaved:", path)
    cv2.imshow("Result", out); cv2.waitKey(0); cv2.destroyAllWindows()