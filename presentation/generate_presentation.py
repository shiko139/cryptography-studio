"""Generate the editable 15-slide Cryptography Studio PowerPoint presentation.

Matches the dark Cybersecurity / Mathematics Laboratory theme of the Streamlit app,
embeds real application screenshots (aspect-ratio preserved), native editable diagrams,
tables, and complete presenter speaker notes on all 15 slides.
"""

from __future__ import annotations

from pathlib import Path

from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

ROOT = Path(__file__).resolve().parent.parent
SHOT_DIR = Path(__file__).resolve().parent / "screenshots"
OUT_PATH = Path(__file__).resolve().parent / "Cryptography_Studio_Presentation.pptx"

# Brand Palette
BG = RGBColor(0x0B, 0x10, 0x20)          # #0B1020
CARD = RGBColor(0x15, 0x1D, 0x32)        # #151D32
CARD_ALT = RGBColor(0x1B, 0x26, 0x42)    # #1B2642
BORDER = RGBColor(0x28, 0x36, 0x58)      # #283658
CYAN = RGBColor(0x38, 0xBD, 0xF8)        # #38BDF8
VIOLET = RGBColor(0x8B, 0x5C, 0xF6)      # #8B5CF6
GREEN = RGBColor(0x22, 0xC5, 0x5E)       # #22C55E
AMBER = RGBColor(0xF5, 0x9E, 0x0B)       # #F59E0B
RED = RGBColor(0xEF, 0x44, 0x44)         # #EF4444
TEXT = RGBColor(0xF8, 0xFA, 0xFC)        # #F8FAFC
MUTED = RGBColor(0x94, 0xA3, 0xB8)       # #94A3B8
SOFT = RGBColor(0xCB, 0xD5, 0xE1)        # #CBD5E1
DARK_GREEN = RGBColor(0x0D, 0x23, 0x1C)

FONT = "Segoe UI"
MONO = "Consolas"

SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)


def set_bg(slide, color=BG) -> None:
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_rect(
    slide,
    left: float,
    top: float,
    width: float,
    height: float,
    fill_color=CARD,
    border_color=BORDER,
    border_pt: float = 1.0,
    shape_type=MSO_SHAPE.ROUNDED_RECTANGLE,
):
    shp = slide.shapes.add_shape(shape_type, Inches(left), Inches(top), Inches(width), Inches(height))
    shp.fill.solid()
    shp.fill.fore_color.rgb = fill_color
    if border_color is None:
        shp.line.fill.background()
    else:
        shp.line.color.rgb = border_color
        shp.line.width = Pt(border_pt)
    if shape_type == MSO_SHAPE.ROUNDED_RECTANGLE:
        try:
            shp.adjustments[0] = 0.06
        except Exception:
            pass
    shp.shadow.inherit = False
    return shp


def add_text(
    slide,
    left: float,
    top: float,
    width: float,
    height: float,
    text: str,
    size: int = 16,
    color=TEXT,
    bold: bool = False,
    italic: bool = False,
    align=PP_ALIGN.LEFT,
    valign=MSO_ANCHOR.TOP,
    font_name: str = FONT,
):
    tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = valign
    tf.margin_left = Inches(0.06)
    tf.margin_right = Inches(0.06)
    tf.margin_top = Inches(0.04)
    tf.margin_bottom = Inches(0.04)
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.name = font_name
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = color
    return tb


def add_bullets(
    slide,
    left: float,
    top: float,
    width: float,
    height: float,
    items: list[tuple[str, str] | str],
    size: int = 14,
    space_after: int = 8,
    accent=CYAN,
):
    tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.06)
    tf.margin_right = Inches(0.06)
    tf.margin_top = Inches(0.04)
    tf.margin_bottom = Inches(0.04)
    for idx, item in enumerate(items):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.space_after = Pt(space_after)
        bullet = p.add_run()
        bullet.text = "▸ "
        bullet.font.name = FONT
        bullet.font.size = Pt(size)
        bullet.font.bold = True
        bullet.font.color.rgb = accent
        if isinstance(item, tuple):
            lead, body = item
            r1 = p.add_run()
            r1.text = lead + " "
            r1.font.name = FONT
            r1.font.size = Pt(size)
            r1.font.bold = True
            r1.font.color.rgb = TEXT
            r2 = p.add_run()
            r2.text = body
            r2.font.name = FONT
            r2.font.size = Pt(size)
            r2.font.color.rgb = SOFT
        else:
            r = p.add_run()
            r.text = item
            r.font.name = FONT
            r.font.size = Pt(size)
            r.font.color.rgb = SOFT
    return tb


def add_header(slide, slide_num: int, section: str, title: str, speaker: str, accent=CYAN) -> None:
    set_bg(slide)
    # Top accent bar
    add_rect(slide, 0, 0, 13.333, 0.08, fill_color=accent, border_color=None, shape_type=MSO_SHAPE.RECTANGLE)
    # Section pill text
    add_text(slide, 0.65, 0.28, 8.5, 0.32, section.upper(), size=11, color=accent, bold=True)
    # Main title
    add_text(slide, 0.65, 0.56, 11.2, 0.62, title, size=29, color=TEXT, bold=True)
    # Thin divider
    add_rect(slide, 0.65, 1.24, 12.03, 0.025, fill_color=BORDER, border_color=None, shape_type=MSO_SHAPE.RECTANGLE)
    # Footer bar
    add_rect(slide, 0, 7.02, 13.333, 0.48, fill_color=RGBColor(0x0E, 0x15, 0x28), border_color=None, shape_type=MSO_SHAPE.RECTANGLE)
    add_text(slide, 0.65, 7.09, 7.5, 0.32, f"Cryptography Studio  ·  Discrete Mathematics  ·  Presenter: {speaker}", size=10, color=MUTED)
    add_text(slide, 11.6, 7.09, 1.08, 0.32, f"Slide {slide_num} / 15", size=10, color=accent, bold=True, align=PP_ALIGN.RIGHT)


def add_card(slide, left: float, top: float, width: float, height: float, accent=CYAN, fill=CARD):
    add_rect(slide, left, top, width, height, fill_color=fill, border_color=BORDER, border_pt=1.0)
    add_rect(slide, left + 0.02, top, width - 0.04, 0.06, fill_color=accent, border_color=None, shape_type=MSO_SHAPE.RECTANGLE)


def add_image_fit(slide, img_path: Path, left: float, top: float, box_w: float, box_h: float, label: str = "") -> None:
    # Draw dark frame
    add_rect(slide, left - 0.05, top - 0.05, box_w + 0.1, box_h + 0.1, fill_color=CARD, border_color=BORDER, border_pt=1.2)
    if not img_path.exists():
        add_text(slide, left, top, box_w, box_h, f"[Missing screenshot: {img_path.name}]", size=12, color=AMBER, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        return
    with Image.open(img_path) as im:
        iw, ih = im.size
    scale = min(box_w / iw, box_h / ih)
    nw = iw * scale
    nh = ih * scale
    ox = left + (box_w - nw) / 2
    oy = top + (box_h - nh) / 2
    slide.shapes.add_picture(str(img_path), Inches(ox), Inches(oy), Inches(nw), Inches(nh))
    if label:
        add_text(slide, left, top + box_h + 0.08, box_w, 0.28, label, size=10, color=MUTED, italic=True, align=PP_ALIGN.CENTER)


def add_table(slide, left: float, top: float, width: float, height: float, headers: list[str], rows: list[list[str]], col_widths: list[float] | None = None, font_size: int = 11, header_fill=RGBColor(0x1E, 0x2B, 0x4A)):
    n_rows = len(rows) + 1
    n_cols = len(headers)
    tbl_shape = slide.shapes.add_table(n_rows, n_cols, Inches(left), Inches(top), Inches(width), Inches(height))
    tbl = tbl_shape.table
    if col_widths:
        for i, cw in enumerate(col_widths):
            tbl.columns[i].width = Inches(cw)

    # Header row
    for c, h in enumerate(headers):
        cell = tbl.cell(0, c)
        cell.fill.solid()
        cell.fill.fore_color.rgb = header_fill
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = cell.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.LEFT if c == 0 else PP_ALIGN.CENTER
        r = p.add_run()
        r.text = h
        r.font.name = FONT
        r.font.size = Pt(font_size)
        r.font.bold = True
        r.font.color.rgb = CYAN

    # Data rows
    for r_idx, row_vals in enumerate(rows, start=1):
        bg_c = CARD if r_idx % 2 == 1 else CARD_ALT
        for c_idx, val in enumerate(row_vals):
            cell = tbl.cell(r_idx, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = bg_c
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.LEFT if c_idx == 0 else PP_ALIGN.CENTER
            run = p.add_run()
            run.text = val
            run.font.name = FONT
            run.font.size = Pt(font_size)
            run.font.bold = (c_idx == 0)
            run.font.color.rgb = TEXT if c_idx == 0 else SOFT
    return tbl_shape


def add_arrow(slide, x: float, y: float, w: float = 0.38, h: float = 0.28, color=CYAN, direction="right"):
    shp_type = MSO_SHAPE.RIGHT_ARROW if direction == "right" else MSO_SHAPE.DOWN_ARROW
    arr = slide.shapes.add_shape(shp_type, Inches(x), Inches(y), Inches(w), Inches(h))
    arr.fill.solid()
    arr.fill.fore_color.rgb = color
    arr.line.fill.background()
    arr.shadow.inherit = False
    return arr


def set_notes(slide, text: str) -> None:
    slide.notes_slide.notes_text_frame.text = text.strip()


def build_presentation() -> None:
    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H
    blank = prs.slide_layouts[6]

    # =========================================================================
    # SLIDE 1 — TITLE SLIDE (Shady Ehab El Sayed)
    # =========================================================================
    s1 = prs.slides.add_slide(blank)
    set_bg(s1)
    # Decorative geometric accent bars
    add_rect(s1, 0, 0, 13.333, 0.12, fill_color=CYAN, border_color=None, shape_type=MSO_SHAPE.RECTANGLE)
    add_rect(s1, 0, 0.12, 0.16, 7.38, fill_color=VIOLET, border_color=None, shape_type=MSO_SHAPE.RECTANGLE)
    add_rect(s1, 8.9, -1.2, 5.6, 5.6, fill_color=RGBColor(0x11, 0x1A, 0x33), border_color=BORDER, border_pt=1.5, shape_type=MSO_SHAPE.OVAL)
    add_rect(s1, 9.7, -0.4, 4.0, 4.0, fill_color=RGBColor(0x16, 0x22, 0x44), border_color=RGBColor(0x2F, 0x4A, 0x7A), border_pt=1.2, shape_type=MSO_SHAPE.OVAL)

    add_text(s1, 0.85, 0.75, 8.5, 0.4, "FAYOUM UNIVERSITY  ·  FACULTY OF ENGINEERING", size=13, color=CYAN, bold=True)
    add_text(s1, 0.85, 1.08, 8.5, 0.35, "Department of Computer and Communication Engineering", size=12, color=MUTED)

    add_text(s1, 0.85, 1.95, 9.5, 1.15, "Cryptography Studio", size=50, color=TEXT, bold=True)
    add_text(s1, 0.85, 2.95, 9.2, 0.65, "An Interactive Discrete Mathematics Educational Application", size=22, color=CYAN, bold=False)

    # Course & Instructor card
    add_card(s1, 0.85, 3.85, 5.6, 1.25, accent=VIOLET)
    add_text(s1, 1.12, 4.06, 5.1, 0.36, "Course: Discrete Mathematics", size=16, color=TEXT, bold=True)
    add_text(s1, 1.12, 4.48, 5.1, 0.36, "Instructor: Dr. Ahmed Ragab", size=16, color=SOFT)

    # Formula badge motif on right
    add_card(s1, 9.2, 1.65, 3.45, 2.1, accent=CYAN, fill=RGBColor(0x12, 0x1B, 0x34))
    add_text(s1, 9.45, 1.9, 2.95, 0.35, "C = (P + k) mod 26", size=15, color=CYAN, bold=True, font_name=MONO, align=PP_ALIGN.CENTER)
    add_text(s1, 9.45, 2.42, 2.95, 0.35, "C = (aP + b) mod 26", size=15, color=VIOLET, bold=True, font_name=MONO, align=PP_ALIGN.CENTER)
    add_text(s1, 9.45, 2.94, 2.95, 0.38, "C = Mᵉ mod n", size=16, color=GREEN, bold=True, font_name=MONO, align=PP_ALIGN.CENTER)

    # Team members panel
    add_card(s1, 0.85, 5.42, 11.75, 1.42, accent=GREEN)
    add_text(s1, 1.12, 5.58, 4.0, 0.3, "TEAM MEMBERS", size=11, color=GREEN, bold=True)
    team_names = [
        "1. Shady Ehab El Sayed",
        "2. Mohamed Yasser Taha",
        "3. Ammar Mostafa",
        "4. Ahmed Hossam El Din",
        "5. Eyad Akram",
    ]
    positions = [(1.12, 5.95), (4.85, 5.95), (8.6, 5.95), (1.12, 6.38), (4.85, 6.38)]
    for name, (px, py) in zip(team_names, positions):
        add_text(s1, px, py, 3.6, 0.36, name, size=14, color=TEXT, bold=True)

    set_notes(
        s1,
        "Good morning, Dr. Ahmed, and hello everyone. We are a team of five students from the Department "
        "of Computer and Communication Engineering at Fayoum University, and today we are presenting our "
        "Discrete Mathematics project: Cryptography Studio. Our team members are Shady Ehab El Sayed, "
        "Mohamed Yasser Taha, Ammar Mostafa, Ahmed Hossam El Din, and Eyad Akram. Our project is a real, "
        "locally run Python and Streamlit web application that connects Discrete Mathematics theory directly "
        "to interactive cryptography. Let's start with the problem statement and our project objectives.",
    )

    # =========================================================================
    # SLIDE 2 — PROBLEM STATEMENT (Shady Ehab El Sayed)
    # =========================================================================
    s2 = prs.slides.add_slide(blank)
    add_header(s2, 2, "Section 1 · Introduction", "Problem Statement & Project Objectives", "Shady Ehab El Sayed", CYAN)

    add_card(s2, 0.65, 1.62, 5.85, 2.35, accent=AMBER)
    add_text(s2, 0.92, 1.82, 5.3, 0.36, "Why This Project Matters", size=18, color=AMBER, bold=True)
    add_bullets(
        s2,
        0.92,
        2.25,
        5.3,
        1.55,
        [
            "Modern security (HTTPS, banking, signatures) relies on Discrete Mathematics.",
            "Manual paper calculations for RSA and Extended GCD are slow and error-prone.",
            "Students need to see why invalid keys fail — not just memorize formulas.",
        ],
        size=14,
        accent=AMBER,
    )

    add_card(s2, 6.82, 1.62, 5.85, 2.35, accent=VIOLET)
    add_text(s2, 7.09, 1.82, 5.3, 0.36, "Connection to Discrete Mathematics", size=18, color=VIOLET, bold=True)
    add_bullets(
        s2,
        7.09,
        2.25,
        5.3,
        1.55,
        [
            ("Modular Arithmetic:", "Cyclic wrap-around in Z₂₆ and Zₙ."),
            ("GCD & Bézout's Identity:", "Finding modular inverses for Affine & RSA."),
            ("Primes & Euler's φ(n):", "Basis for RSA key generation & decryption."),
            ("Binary Exponentiation:", "Fast computation of aᵇ mod m."),
        ],
        size=14,
        accent=VIOLET,
    )

    add_card(s2, 0.65, 4.25, 12.02, 2.35, accent=GREEN)
    add_text(s2, 0.92, 4.46, 11.4, 0.36, "Core Project Objectives", size=18, color=GREEN, bold=True)
    objs = [
        ("01  Interactive Lab", "Encrypt, decrypt, and generate keys with instant feedback and validation."),
        ("02  Transparent Math", "Show real step-by-step division, inverse, and repeated-squaring tables."),
        ("03  Side-by-Side Comparison", "Contrast classical substitution ciphers with public-key RSA."),
        ("04  Educational Clarity", "Clearly distinguish textbook RSA from 2048-bit production security."),
    ]
    for i, (t, d) in enumerate(objs):
        ox = 0.92 + i * 2.93
        add_rect(s2, ox, 4.95, 2.7, 1.4, fill_color=CARD_ALT, border_color=BORDER)
        add_text(s2, ox + 0.14, 5.1, 2.42, 0.36, t, size=13, color=CYAN, bold=True)
        add_text(s2, ox + 0.14, 5.48, 2.42, 0.78, d, size=11.5, color=SOFT)

    set_notes(
        s2,
        "When students study cryptography in Discrete Mathematics, formulas often remain on paper, and "
        "manual calculations for algorithms like Extended GCD and RSA repeated squaring can hide the big "
        "picture. Cryptography Studio addresses this by turning every concept—modular arithmetic, coprimality, "
        "Euler's totient function, and binary exponentiation—into an interactive lab. Our four objectives are "
        "hands-on experimentation, transparent step-by-step calculations, clear algorithm comparison, and "
        "keeping a strict distinction between educational textbook RSA and real-world production security. "
        "Next, let's examine the system architecture.",
    )

    # =========================================================================
    # SLIDE 3 — SYSTEM OVERVIEW (Shady Ehab El Sayed)
    # =========================================================================
    s3 = prs.slides.add_slide(blank)
    add_header(s3, 3, "Section 1 · Architecture", "System Overview & Application Architecture", "Shady Ehab El Sayed", CYAN)

    # Native editable 3-layer architecture diagram
    add_text(s3, 0.65, 1.48, 12.0, 0.35, "Three-Layer Local Architecture  (Startup: streamlit run app.py)", size=14, color=SOFT, bold=True)

    # Layer 1: UI
    add_card(s3, 0.65, 1.92, 3.65, 3.6, accent=CYAN)
    add_text(s3, 0.9, 2.1, 3.15, 0.36, "UI Layer  ·  app.py", size=16, color=CYAN, bold=True)
    add_text(s3, 0.9, 2.46, 3.15, 0.3, "Streamlit + Plotly + Pandas", size=11, color=MUTED)
    ui_items = [
        "1. Home Dashboard",
        "2. Caesar Cipher",
        "3. Affine Cipher",
        "4. RSA Cryptosystem",
        "5. Modular Arithmetic Toolkit",
        "6. Fast Modular Exponentiation",
        "7. Algorithm Comparison",
        "8. About / Team",
    ]
    add_bullets(s3, 0.9, 2.84, 3.15, 2.55, ui_items, size=12, space_after=4, accent=CYAN)

    add_arrow(s3, 4.38, 3.55, 0.42, 0.3, color=CYAN)

    # Layer 2: Modules
    add_card(s3, 4.86, 1.92, 3.65, 3.6, accent=VIOLET)
    add_text(s3, 5.1, 2.1, 3.15, 0.36, "Math Engine  ·  modules/", size=16, color=VIOLET, bold=True)
    add_text(s3, 5.1, 2.46, 3.15, 0.3, "Pure Python 3.11+ Logic", size=11, color=MUTED)
    mod_items = [
        ("caesar.py", "Shift mod 26 & steps"),
        ("affine.py", "Linear map & collisions"),
        ("rsa.py", "Keys, blocks, round-trip"),
        ("modular_arithmetic.py", "GCD, LCM, Inv, LC, φ(n)"),
        ("fast_modular.py", "Binary repeated squaring"),
    ]
    add_bullets(s3, 5.1, 2.9, 3.15, 2.45, mod_items, size=12, space_after=10, accent=VIOLET)

    add_arrow(s3, 8.58, 3.55, 0.42, 0.3, color=VIOLET)

    # Layer 3: Utils & Tests
    add_card(s3, 9.06, 1.92, 3.62, 3.6, accent=GREEN)
    add_text(s3, 9.3, 2.1, 3.15, 0.36, "Validation & QA", size=16, color=GREEN, bold=True)
    add_text(s3, 9.3, 2.46, 3.15, 0.3, "utils/  &  tests/", size=11, color=MUTED)
    qa_items = [
        ("validation.py", "Primality, gcd checks, educational errors"),
        ("formatting.py", "A=00..Z=25 & zero padding"),
        ("tests/*.py", "41 pytest unit tests (0.16s)"),
    ]
    add_bullets(s3, 9.3, 2.9, 3.15, 2.45, qa_items, size=12, space_after=12, accent=GREEN)

    # Bottom workflow strip
    add_card(s3, 0.65, 5.75, 12.03, 0.98, accent=AMBER)
    workflow = ["Select Module", "Enter or Load Sample", "Validate Inputs", "Compute & Verify", "Inspect Steps & Charts"]
    for i, step in enumerate(workflow):
        wx = 0.85 + i * 2.38
        add_rect(s3, wx, 5.98, 2.02, 0.54, fill_color=CARD_ALT, border_color=CYAN if i == 3 else BORDER)
        add_text(s3, wx + 0.05, 6.06, 1.92, 0.38, step, size=11.5, color=TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        if i < len(workflow) - 1:
            add_arrow(s3, wx + 2.07, 6.13, 0.25, 0.22, color=AMBER)

    set_notes(
        s3,
        "We designed Cryptography Studio with a clean three-layer architecture that runs 100% locally with "
        "`streamlit run app.py`. On the left, the UI layer in `app.py` organizes eight sections with Plotly "
        "charts and Pandas step tables. In the middle, five pure-Python modules implement every mathematical "
        "algorithm cleanly. On the right, shared utilities validate inputs before computation, and our pytest "
        "suite verifies correctness with 41 passing tests. No databases, cloud services, or paid APIs are "
        "used. Next, my teammate Mohamed Yasser Taha will present classical cryptography.",
    )

    # =========================================================================
    # SLIDE 4 — CAESAR CIPHER (Mohamed Yasser Taha)
    # =========================================================================
    s4 = prs.slides.add_slide(blank)
    add_header(s4, 4, "Section 2 · Classical Cryptography", "Caesar Cipher", "Mohamed Yasser Taha", CYAN)

    # Formula cards
    add_card(s4, 0.65, 1.55, 5.8, 1.45, accent=CYAN)
    add_text(s4, 0.9, 1.72, 5.3, 0.32, "ENCRYPTION FORMULA  (A = 0, …, Z = 25)", size=11, color=CYAN, bold=True)
    add_text(s4, 0.9, 2.1, 5.3, 0.6, "C = (P + k) mod 26", size=28, color=TEXT, bold=True, font_name=MONO, align=PP_ALIGN.CENTER)

    add_card(s4, 6.85, 1.55, 5.82, 1.45, accent=VIOLET)
    add_text(s4, 7.1, 1.72, 5.3, 0.32, "DECRYPTION FORMULA", size=11, color=VIOLET, bold=True)
    add_text(s4, 7.1, 2.1, 5.3, 0.6, "P = (C − k) mod 26", size=28, color=TEXT, bold=True, font_name=MONO, align=PP_ALIGN.CENTER)

    # Visual Worked Example: HELLO -> KHOOR
    add_text(s4, 0.65, 3.24, 12.0, 0.35, "Worked Example: Plaintext = HELLO,  Shift Key k = 3", size=16, color=TEXT, bold=True)
    letters = [("H", 7, 10, "K"), ("E", 4, 7, "H"), ("L", 11, 14, "O"), ("L", 11, 14, "O"), ("O", 14, 17, "R")]
    for i, (ch, p_n, c_n, out_ch) in enumerate(letters):
        bx = 0.85 + i * 2.38
        add_card(s4, bx, 3.68, 2.08, 1.85, accent=GREEN)
        add_text(s4, bx + 0.1, 3.84, 1.88, 0.42, f"{ch}  ({p_n})", size=20, color=TEXT, bold=True, font_name=MONO, align=PP_ALIGN.CENTER)
        add_text(s4, bx + 0.1, 4.3, 1.88, 0.35, f"({p_n} + 3) mod 26", size=11.5, color=MUTED, font_name=MONO, align=PP_ALIGN.CENTER)
        add_text(s4, bx + 0.1, 4.65, 1.88, 0.28, "↓", size=16, color=CYAN, bold=True, align=PP_ALIGN.CENTER)
        add_text(s4, bx + 0.1, 4.96, 1.88, 0.44, f"{out_ch}  ({c_n})", size=20, color=GREEN, bold=True, font_name=MONO, align=PP_ALIGN.CENTER)

    add_card(s4, 0.65, 5.78, 12.02, 0.96, accent=CYAN)
    add_text(s4, 0.92, 5.96, 11.4, 0.6,
             "Result:  HELLO  →  KHOOR     |     Key Space: 26 keys (25 non-trivial shifts)     |     "
             "Our app preserves letter case, spaces, punctuation, and plots an interactive alphabet-shift chart.",
             size=13.5, color=SOFT, valign=MSO_ANCHOR.MIDDLE)

    set_notes(
        s4,
        "Thank you, Shady. I'll begin with the Caesar Cipher. Each English letter is mapped to an integer "
        "from 0 to 25. Encryption shifts forward modulo 26: C = (P + k) mod 26. Decryption reverses it with "
        "P = (C - k) mod 26. For HELLO with shift k = 3, H(7) becomes K(10), E(4) becomes H(7), L(11) becomes "
        "O(14), and O(14) becomes R(17), producing KHOOR. Because modulo 26 wraps around, X, Y, and Z cycle "
        "back to A, B, and C. Our app preserves case, spaces, and punctuation, and displays both a step table "
        "and a shift visualization. Next, let's see how the Affine Cipher extends this idea.",
    )

    # =========================================================================
    # SLIDE 5 — AFFINE CIPHER (Mohamed Yasser Taha)
    # =========================================================================
    s5 = prs.slides.add_slide(blank)
    add_header(s5, 5, "Section 2 · Classical Cryptography", "Affine Cipher & Modular Inverse Requirement", "Mohamed Yasser Taha", VIOLET)

    add_card(s5, 0.65, 1.55, 5.8, 1.38, accent=CYAN)
    add_text(s5, 0.9, 1.72, 5.3, 0.3, "ENCRYPTION", size=11, color=CYAN, bold=True)
    add_text(s5, 0.9, 2.05, 5.3, 0.58, "C = (aP + b) mod 26", size=26, color=TEXT, bold=True, font_name=MONO, align=PP_ALIGN.CENTER)

    add_card(s5, 6.85, 1.55, 5.82, 1.38, accent=VIOLET)
    add_text(s5, 7.1, 1.72, 5.3, 0.3, "DECRYPTION  (requires gcd(a, 26) = 1)", size=11, color=VIOLET, bold=True)
    add_text(s5, 7.1, 2.05, 5.3, 0.58, "P = a⁻¹(C − b) mod 26", size=26, color=TEXT, bold=True, font_name=MONO, align=PP_ALIGN.CENTER)

    # Left: Valid Example
    add_card(s5, 0.65, 3.2, 6.2, 3.45, accent=GREEN)
    add_text(s5, 0.92, 3.42, 5.65, 0.36, "Valid Example:  a = 5,  b = 8  (HELLO → RCLLA)", size=16, color=GREEN, bold=True)
    add_bullets(
        s5,
        0.92,
        3.86,
        5.65,
        1.1,
        [
            "Check coprimality: gcd(5, 26) = 1  ✓",
            "Inverse via Extended Euclidean: 5⁻¹ ≡ 21 (mod 26)",
            "Verify: 5 × 21 = 105 ≡ 1 (mod 26)",
        ],
        size=13,
        space_after=5,
        accent=GREEN,
    )
    add_table(
        s5, 0.92, 4.98, 5.65, 1.42,
        ["Letter", "P", "(5P + 8) mod 26", "Cipher"],
        [
            ["H", "7", "(35 + 8) mod 26 = 17", "R"],
            ["E", "4", "(20 + 8) mod 26 = 2", "C"],
            ["L", "11", "(55 + 8) mod 26 = 11", "L"],
            ["O", "14", "(70 + 8) mod 26 = 0", "A"],
        ],
        col_widths=[1.0, 0.7, 2.95, 1.0],
        font_size=11,
    )

    # Right: Why invalid keys fail
    add_card(s5, 7.12, 3.2, 5.55, 3.45, accent=RED)
    add_text(s5, 7.38, 3.42, 5.05, 0.36, "Why Invalid Keys Fail  (e.g., a = 4)", size=16, color=RED, bold=True)
    add_bullets(
        s5,
        7.38,
        3.88,
        5.05,
        2.5,
        [
            ("No Inverse:", "gcd(4, 26) = 2 ≠ 1, so 4⁻¹ mod 26 does not exist."),
            ("Collision:", "Plaintext letters A (0) and N (13) both encrypt to I (8) when b = 8."),
            ("Ambiguous Decrypt:", "Unique reversal is mathematically impossible."),
            ("Only 12 Valid 'a':", "1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25."),
            ("Total Key Space:", "φ(26) × 26 = 12 × 26 = 312 keys."),
        ],
        size=13,
        space_after=9,
        accent=RED,
    )

    set_notes(
        s5,
        "The Affine Cipher generalizes Caesar by introducing a multiplier 'a': C = (aP + b) mod 26. Caesar "
        "is just the special case where a = 1. To decrypt, we need the modular inverse a⁻¹ mod 26, which "
        "exists only when gcd(a, 26) = 1. With a = 5 and b = 8, the Extended Euclidean Algorithm gives "
        "5⁻¹ = 21 modulo 26, and HELLO encrypts cleanly to RCLLA. If someone picks an invalid key like a = 4, "
        "gcd(4, 26) = 2, so multiple letters collide onto the same ciphertext—for instance A and N both map "
        "to I when b = 8—making unique decryption impossible. Our app catches this and plots the collisions.",
    )

    # =========================================================================
    # SLIDE 6 — CLASSICAL CIPHER DEMONSTRATION (Mohamed Yasser Taha)
    # =========================================================================
    s6 = prs.slides.add_slide(blank)
    add_header(s6, 6, "Section 2 · Live Application Screenshots", "Classical Cipher Demonstration & Comparison", "Mohamed Yasser Taha", CYAN)

    add_image_fit(s6, SHOT_DIR / "02_caesar_cipher.png", 0.65, 1.52, 5.85, 3.28, "Live App Screenshot — Caesar Cipher (HELLO → KHOOR, k = 3)")
    add_image_fit(s6, SHOT_DIR / "03_affine_cipher.png", 6.82, 1.52, 5.85, 3.28, "Live App Screenshot — Affine Cipher (HELLO → RCLLA, a = 5, b = 8, a⁻¹ = 21)")

    add_table(
        s6, 0.65, 5.24, 12.02, 1.52,
        ["Property", "Caesar Cipher", "Affine Cipher"],
        [
            ["Formula", "C = (P + k) mod 26", "C = (aP + b) mod 26"],
            ["Key Validity", "Any integer k", "gcd(a, 26) = 1  (12 valid values of a)"],
            ["Key Space", "26 keys (trivial brute force)", "312 keys (weak to frequency analysis)"],
            ["Educational Value", "Modular wrap-around & cyclic shifts", "Shows modular inverses & bijection collisions"],
        ],
        col_widths=[2.6, 4.4, 5.02],
        font_size=11.5,
    )

    set_notes(
        s6,
        "These are real screenshots from our running Cryptography Studio. On the left, the Caesar Cipher "
        "transforms HELLO into KHOOR with shift 3. On the right, the Affine Cipher displays the multiplier, "
        "shift, computed modular inverse 21, and ciphertext RCLLA. Below, the comparison summarizes how both "
        "are symmetric substitution ciphers with tiny key spaces—excellent for teaching modular arithmetic and "
        "bijections, though not secure for real-world communication. Now Ammar Mostafa will present the "
        "mathematical foundations that power both Affine decryption and RSA.",
    )

    # =========================================================================
    # SLIDE 7 — MODULAR ARITHMETIC (Ammar Mostafa)
    # =========================================================================
    s7 = prs.slides.add_slide(blank)
    add_header(s7, 7, "Section 3 · Mathematical Foundations", "Modular Arithmetic & Euler's Totient", "Ammar Mostafa", VIOLET)

    add_card(s7, 0.65, 1.55, 5.85, 2.38, accent=CYAN)
    add_text(s7, 0.92, 1.76, 5.3, 0.36, "Congruence Definition", size=18, color=CYAN, bold=True)
    add_text(s7, 0.92, 2.2, 5.3, 0.48, "a ≡ b (mod m)  ⟺  m | (a − b)", size=20, color=TEXT, bold=True, font_name=MONO, align=PP_ALIGN.CENTER)
    add_bullets(
        s7, 0.92, 2.8, 5.3, 1.0,
        [
            "a and b leave the same remainder when divided by m.",
            "Example: 105 ≡ 1 (mod 26) because 105 − 1 = 104 = 4 × 26.",
        ],
        size=13, space_after=5, accent=CYAN,
    )

    add_card(s7, 6.82, 1.55, 5.85, 2.38, accent=VIOLET)
    add_text(s7, 7.09, 1.76, 5.3, 0.36, "Euler's Totient Function  φ(n)", size=18, color=VIOLET, bold=True)
    add_text(s7, 7.09, 2.2, 5.3, 0.48, "φ(p × q) = (p − 1)(q − 1)", size=20, color=TEXT, bold=True, font_name=MONO, align=PP_ALIGN.CENTER)
    add_bullets(
        s7, 7.09, 2.8, 5.3, 1.0,
        [
            "Counts integers in 1..n coprime to n: gcd(k, n) = 1.",
            "RSA example: φ(3233) = φ(53 × 61) = 52 × 60 = 3120.",
        ],
        size=13, space_after=5, accent=VIOLET,
    )

    add_text(s7, 0.65, 4.18, 12.0, 0.35, "Why Modular Arithmetic Powers Cryptography", size=16, color=TEXT, bold=True)
    pillars = [
        ("Bounded Values", "Results always stay within 0..m−1 — preventing uncontrolled growth.", CYAN),
        ("Exact Reversibility", "Modular inverses undo multiplication precisely when gcd(a, m) = 1.", GREEN),
        ("Trapdoor Hardness", "Operations mod n are fast; factoring huge n = pq is infeasible.", AMBER),
        ("5 Toolkit Tabs", "GCD, LCM, Inverse, Linear Congruence & φ(n) live in our app.", VIOLET),
    ]
    for i, (title, body, col) in enumerate(pillars):
        px = 0.65 + i * 3.06
        add_card(s7, px, 4.62, 2.85, 2.02, accent=col)
        add_text(s7, px + 0.18, 4.86, 2.49, 0.38, title, size=14.5, color=col, bold=True)
        add_text(s7, px + 0.18, 5.32, 2.49, 1.15, body, size=12.5, color=SOFT)

    set_notes(
        s7,
        "Thank you, Mohamed. Modular arithmetic is the language behind both classical and modern cryptography. "
        "We write a ≡ b (mod m) when m divides (a - b), meaning both leave the same remainder modulo m. "
        "This keeps every calculation bounded inside 0 to m-1 and makes operations reversible whenever an "
        "inverse exists. A key concept for RSA is Euler's Totient Function φ(n), which counts integers from "
        "1 to n coprime to n. For two distinct primes p and q, φ(p×q) = (p-1)(q-1)—for example φ(3233) = 3120. "
        "Next, let's look at the Euclidean and Extended Euclidean algorithms.",
    )

    # =========================================================================
    # SLIDE 8 — EUCLIDEAN & EXTENDED EUCLIDEAN (Ammar Mostafa)
    # =========================================================================
    s8 = prs.slides.add_slide(blank)
    add_header(s8, 8, "Section 3 · Mathematical Foundations", "Euclidean & Extended Euclidean Algorithms", "Ammar Mostafa", CYAN)

    # Left: Euclidean GCD
    add_card(s8, 0.65, 1.55, 5.8, 3.25, accent=CYAN)
    add_text(s8, 0.9, 1.74, 5.3, 0.36, "Euclidean Algorithm:  gcd(252, 198)", size=16, color=CYAN, bold=True)
    add_table(
        s8, 0.9, 2.18, 5.3, 2.0,
        ["Step", "Division Equation", "Remainder"],
        [
            ["1", "252 = 198 × 1 + 54", "54"],
            ["2", "198 = 54 × 3 + 36", "36"],
            ["3", "54 = 36 × 1 + 18", "18"],
            ["4", "36 = 18 × 2 + 0", "0"],
        ],
        col_widths=[0.8, 3.2, 1.3],
        font_size=12,
    )
    add_text(s8, 0.9, 4.3, 5.3, 0.36, "Last non-zero remainder = 18  →  gcd(252, 198) = 18", size=12.5, color=GREEN, bold=True)

    # Right: Extended Euclidean & Inverse
    add_card(s8, 6.72, 1.55, 5.95, 3.25, accent=VIOLET)
    add_text(s8, 6.98, 1.74, 5.45, 0.36, "Extended Euclidean:  ax + by = gcd(a, b)", size=16, color=VIOLET, bold=True)
    add_bullets(
        s8, 6.98, 2.18, 5.45, 1.15,
        [
            "Tracks Bézout coefficients (s, t) alongside remainders.",
            "When gcd(a, m) = 1, x mod m is the unique inverse a⁻¹ mod m.",
        ],
        size=12.5, space_after=5, accent=VIOLET,
    )
    add_rect(s8, 6.98, 3.25, 5.42, 1.32, fill_color=CARD_ALT, border_color=GREEN)
    add_text(s8, 7.18, 3.38, 5.02, 0.32, "WORKED INVERSE EXAMPLES IN OUR APP", size=10.5, color=GREEN, bold=True)
    add_text(s8, 7.18, 3.74, 5.02, 0.32, "Affine:  5⁻¹ mod 26 = 21   (5×21 = 105 ≡ 1)", size=12.5, color=TEXT, font_name=MONO)
    add_text(s8, 7.18, 4.12, 5.02, 0.32, "RSA:     17⁻¹ mod 3120 = 2753  (d = 2753)", size=12.5, color=TEXT, font_name=MONO)

    # Bottom: Linear Congruence Solver example
    add_card(s8, 0.65, 5.05, 12.02, 1.65, accent=AMBER)
    add_text(s8, 0.92, 5.24, 11.4, 0.36, "Linear Congruence Solver:  ax ≡ b (mod m)", size=16, color=AMBER, bold=True)
    add_text(s8, 0.92, 5.66, 6.3, 0.38, "Course Example:   55x ≡ 34 (mod 89)", size=15, color=TEXT, bold=True, font_name=MONO)
    add_text(s8, 0.92, 6.08, 6.6, 0.36, "gcd(55, 89) = 1  ·  55⁻¹ ≡ 34 (mod 89)  ·  34 × 34 = 1156 ≡ 88 (mod 89)", size=12, color=SOFT)
    add_rect(s8, 8.15, 5.45, 4.2, 0.92, fill_color=DARK_GREEN, border_color=GREEN)
    add_text(s8, 8.3, 5.62, 3.9, 0.56, "x ≡ 88 (mod 89)", size=22, color=GREEN, bold=True, font_name=MONO, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    set_notes(
        s8,
        "The Euclidean Algorithm finds gcd(a, b) via repeated division until the remainder is zero. For "
        "gcd(252, 198), four steps yield the last non-zero remainder 18. The Extended Euclidean Algorithm "
        "extends this by tracking Bézout coefficients x and y such that ax + by = gcd(a, b). Whenever "
        "gcd(a, m) = 1, x mod m gives the exact modular inverse—giving 21 for the Affine key 5 mod 26, and "
        "2753 for the RSA private exponent 17⁻¹ mod 3120. Our toolkit also solves linear congruences like "
        "55x ≡ 34 (mod 89), yielding the unique verified solution x ≡ 88 (mod 89). Next, let's see how we "
        "compute huge modular powers efficiently.",
    )

    # =========================================================================
    # SLIDE 9 — FAST MODULAR EXPONENTIATION (Ammar Mostafa)
    # =========================================================================
    s9 = prs.slides.add_slide(blank)
    add_header(s9, 9, "Section 3 · Efficient Computation", "Fast Modular Exponentiation (Repeated Squaring)", "Ammar Mostafa", GREEN)

    add_card(s9, 0.65, 1.52, 12.02, 1.05, accent=VIOLET)
    add_text(s9, 0.92, 1.66, 11.4, 0.34, "Worked Example:   7¹²¹ mod 13     (Avoids a 103-digit intermediate number!)", size=17, color=TEXT, bold=True)
    add_text(s9, 0.92, 2.06, 11.4, 0.34, "Binary Exponent:  121 = (1111001)₂ = 64 + 32 + 16 + 8 + 1   →   Only 7 squaring steps (O(log₂ b))", size=14, color=CYAN, font_name=MONO, bold=True)

    # Exact verified squaring table for 7^121 mod 13
    add_table(
        s9, 0.65, 2.8, 7.25, 3.35,
        ["i", "Power 2^i", "Bit", "Calculation (mod 13)", "Residue", "Used?"],
        [
            ["0", "1", "1", "7 mod 13", "7", "✓ Yes"],
            ["1", "2", "0", "7² = 49 mod 13", "10", "—"],
            ["2", "4", "0", "10² = 100 mod 13", "9", "—"],
            ["3", "8", "1", "9² = 81 mod 13", "3", "✓ Yes"],
            ["4", "16", "1", "3² = 9 mod 13", "9", "✓ Yes"],
            ["5", "32", "1", "9² = 81 mod 13", "3", "✓ Yes"],
            ["6", "64", "1", "3² = 81 mod 13", "9", "✓ Yes"],
        ],
        col_widths=[0.55, 1.15, 0.65, 2.75, 1.05, 1.1],
        font_size=11.5,
    )

    # Right panel: Combining selected terms
    add_card(s9, 8.15, 2.8, 4.52, 3.35, accent=GREEN)
    add_text(s9, 8.4, 3.0, 4.0, 0.35, "Multiply Selected Powers", size=16, color=GREEN, bold=True)
    mult_lines = [
        "1 × 7   ≡ 7   (mod 13)",
        "7 × 3   = 21  ≡ 8  (mod 13)",
        "8 × 9   = 72  ≡ 7  (mod 13)",
        "7 × 3   = 21  ≡ 8  (mod 13)",
        "8 × 9   = 72  ≡ 7  (mod 13)",
    ]
    for idx, line in enumerate(mult_lines):
        add_text(s9, 8.4, 3.5 + idx * 0.38, 4.0, 0.34, line, size=12.5, color=SOFT, font_name=MONO)
    add_rect(s9, 8.4, 5.42, 4.0, 0.56, fill_color=DARK_GREEN, border_color=GREEN)
    add_text(s9, 8.4, 5.48, 4.0, 0.44, "7¹²¹ mod 13 = 7", size=18, color=GREEN, bold=True, font_name=MONO, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(s9, 0.65, 6.32, 12.02, 0.52, accent=CYAN)
    add_text(s9, 0.9, 6.4, 11.5, 0.36, "Why This Matters for RSA:  RSA computes Mᵉ mod n and Cᵈ mod n using this exact algorithm — cross-checked against Python pow(a, b, m).", size=12, color=SOFT, valign=MSO_ANCHOR.MIDDLE)

    set_notes(
        s9,
        "If you try to compute 7 to the power 121 directly, you get a 103-digit number before taking mod 13. "
        "Fast Modular Exponentiation solves this in O(log₂ b) steps. First convert 121 into binary: 1111001₂, "
        "which equals 64 + 32 + 16 + 8 + 1. Then repeatedly square modulo 13 just 7 times, keeping every value "
        "under 13². Finally, multiply only the rows whose binary bit is 1: 7 × 3 × 9 × 3 × 9 ≡ 7 (mod 13). "
        "This is the exact computational engine behind RSA. Now Ahmed Hossam El Din will introduce the RSA Cryptosystem.",
    )

    # =========================================================================
    # SLIDE 10 — INTRODUCTION TO RSA (Ahmed Hossam El Din)
    # =========================================================================
    s10 = prs.slides.add_slide(blank)
    add_header(s10, 10, "Section 4 · RSA Cryptosystem", "Introduction to RSA & Key-Generation Flowchart", "Ahmed Hossam El Din", CYAN)

    add_card(s10, 0.65, 1.52, 5.8, 1.25, accent=CYAN)
    add_text(s10, 0.9, 1.68, 5.3, 0.34, "Public Key (n, e)  — Shared Openly", size=15, color=CYAN, bold=True)
    add_text(s10, 0.9, 2.08, 5.3, 0.5, "Example:  (3233, 17)   ·   Used to encrypt messages", size=13.5, color=SOFT, font_name=MONO)

    add_card(s10, 6.85, 1.52, 5.82, 1.25, accent=AMBER)
    add_text(s10, 7.1, 1.68, 5.3, 0.34, "Private Key (n, d)  — Kept Secret", size=15, color=AMBER, bold=True)
    add_text(s10, 7.1, 2.08, 5.3, 0.5, "Example:  (3233, 2753)   ·   Used to decrypt ciphertext", size=13.5, color=SOFT, font_name=MONO)

    # Native editable 5-step horizontal RSA key-generation flowchart
    add_text(s10, 0.65, 3.0, 12.0, 0.35, "RSA Key-Generation Process  (Course Example: p = 53, q = 61, e = 17)", size=16, color=TEXT, bold=True)
    steps = [
        ("STEP 1", "Pick Distinct\nPrimes p, q", "p = 53\nq = 61", CYAN),
        ("STEP 2", "Compute\nModulus n", "n = p × q\n= 3233", VIOLET),
        ("STEP 3", "Compute\nTotient φ(n)", "(p−1)(q−1)\n= 3120", VIOLET),
        ("STEP 4", "Choose e\ncoprime to φ(n)", "1 < e < 3120\ne = 17", GREEN),
        ("STEP 5", "Find Private d\ne·d ≡ 1 mod φ(n)", "Ext. Euclid\nd = 2753", AMBER),
    ]
    for i, (tag, desc, val, col) in enumerate(steps):
        sx = 0.65 + i * 2.48
        add_card(s10, sx, 3.5, 2.08, 2.05, accent=col)
        add_text(s10, sx + 0.1, 3.68, 1.88, 0.28, tag, size=10.5, color=col, bold=True, align=PP_ALIGN.CENTER)
        add_text(s10, sx + 0.1, 4.0, 1.88, 0.65, desc, size=12.5, color=TEXT, bold=True, align=PP_ALIGN.CENTER)
        add_rect(s10, sx + 0.18, 4.74, 1.72, 0.62, fill_color=CARD_ALT, border_color=col)
        add_text(s10, sx + 0.18, 4.78, 1.72, 0.54, val, size=11.5, color=SOFT, font_name=MONO, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        if i < len(steps) - 1:
            add_arrow(s10, sx + 2.13, 4.38, 0.29, 0.26, color=CYAN)

    add_card(s10, 0.65, 5.82, 12.02, 0.92, accent=AMBER)
    add_text(s10, 0.92, 5.96, 11.5, 0.64,
             "Security Note:  Textbook RSA uses small primes (n = 3233) so every step is transparent for learning.  "
             "Real-world RSA uses 2048–4096-bit primes and OAEP padding because factoring large moduli is computationally hard.",
             size=12.5, color=RGBColor(0xFD, 0xE6, 0x8A), valign=MSO_ANCHOR.MIDDLE)

    set_notes(
        s10,
        "Thank you, Ammar. Unlike Caesar and Affine, RSA is an asymmetric public-key cryptosystem. Anyone "
        "can use the public key (n, e) to encrypt, while only the owner of the private key (n, d) can decrypt. "
        "Walking through the flowchart: first choose distinct primes p = 53 and q = 61; multiply them to get "
        "n = 3233; compute Euler's totient φ(n) = 52 × 60 = 3120; select e = 17 coprime to 3120; and apply "
        "the Extended Euclidean Algorithm to find d = 2753 such that 17 × 2753 ≡ 1 (mod 3120). Our app "
        "validates every rule and clearly notes that small primes are for education only, not real-world security.",
    )

    # =========================================================================
    # SLIDE 11 — RSA ENCRYPTION (Ahmed Hossam El Din)
    # =========================================================================
    s11 = prs.slides.add_slide(blank)
    add_header(s11, 11, "Section 4 · RSA Cryptosystem", "RSA Encryption:  UPLOAD → 2545 2757 1211", "Ahmed Hossam El Din", GREEN)

    add_card(s11, 0.65, 1.5, 5.85, 1.15, accent=GREEN)
    add_text(s11, 0.9, 1.66, 5.35, 0.3, "ENCRYPTION FORMULA  (A=00, B=01, …, Z=25)", size=10.5, color=GREEN, bold=True)
    add_text(s11, 0.9, 2.0, 5.35, 0.48, "C = Mᵉ mod n   (require 0 ≤ M < n)", size=19, color=TEXT, bold=True, font_name=MONO, align=PP_ALIGN.CENTER)

    add_table(
        s11, 0.65, 2.86, 5.85, 2.45,
        ["Block", "Letters", "M (4-digit)", "Computation (mod 3233)", "C"],
        [
            ["1", "UP", "2015", "2015¹⁷ mod 3233", "2545"],
            ["2", "LO", "1114", "1114¹⁷ mod 3233", "2757"],
            ["3", "AD", "0003", "0003¹⁷ mod 3233", "1211"],
        ],
        col_widths=[0.65, 0.85, 1.1, 2.35, 0.9],
        font_size=11.5,
    )

    add_card(s11, 0.65, 5.52, 5.85, 1.15, accent=CYAN)
    add_text(s11, 0.9, 5.68, 5.35, 0.3, "KEY ENCODING DETAILS", size=10.5, color=CYAN, bold=True)
    add_text(s11, 0.9, 6.02, 5.35, 0.55,
             "• n = 3233 > 2525 (ZZ), so 2 letters/block fit safely.\n"
             "• Leading zeros preserved: AD → 0003 (never dropped!).",
             size=12, color=SOFT)

    # Right: Real Screenshot
    add_image_fit(s11, SHOT_DIR / "06_rsa_encrypt.png", 6.78, 1.5, 5.9, 4.82, "Live App Screenshot — RSA Encrypt UPLOAD (p=53, q=61, e=17)")

    set_notes(
        s11,
        "To encrypt text with textbook RSA, we map each letter to two digits from A = 00 to Z = 25, group "
        "pairs of letters into 4-digit blocks, and compute C = Mᵉ mod n. For Course Example 1, we encrypt "
        "UPLOAD with n = 3233 and e = 17. UP becomes 2015, which encrypts to 2545. LO becomes 1114, giving "
        "2757. And AD becomes 0003—preserving the leading zeros—giving 1211. The final ciphertext is "
        "2545 2757 1211. On the right is a real screenshot from our app showing the exact output and block table, "
        "with expandable repeated-squaring steps underneath.",
    )

    # =========================================================================
    # SLIDE 12 — RSA DECRYPTION (Ahmed Hossam El Din)
    # =========================================================================
    s12 = prs.slides.add_slide(blank)
    add_header(s12, 12, "Section 4 · RSA Cryptosystem", "RSA Decryption:  SQUIRREL  &  SILVER", "Ahmed Hossam El Din", VIOLET)

    add_card(s12, 0.65, 1.5, 5.85, 1.12, accent=VIOLET)
    add_text(s12, 0.9, 1.66, 5.35, 0.28, "DECRYPTION FORMULA  (d = 2753 mod 3120)", size=10.5, color=VIOLET, bold=True)
    add_text(s12, 0.9, 1.98, 5.35, 0.48, "M = Cᵈ mod n", size=22, color=TEXT, bold=True, font_name=MONO, align=PP_ALIGN.CENTER)

    add_table(
        s12, 0.65, 2.8, 5.85, 2.38,
        ["Block C", "Computation (mod 3233)", "M (4-digit)", "Letters"],
        [
            ["3185", "3185²⁷⁵³ mod 3233", "1816", "SQ"],
            ["2038", "2038²⁷⁵³ mod 3233", "2008", "UI"],
            ["2460", "2460²⁷⁵³ mod 3233", "1717", "RR"],
            ["2550", "2550²⁷⁵³ mod 3233", "0411", "EL"],
        ],
        col_widths=[1.05, 2.4, 1.25, 1.15],
        font_size=11.5,
    )

    add_card(s12, 0.65, 5.38, 5.85, 1.32, accent=GREEN)
    add_text(s12, 0.9, 5.54, 5.35, 0.28, "ALSO VERIFIED — EXAMPLE 3 (SILVER)", size=10.5, color=GREEN, bold=True)
    add_text(s12, 0.9, 5.86, 5.35, 0.68,
             "p = 43, q = 59, e = 13  →  n = 2537, φ(n) = 2436, d = 937\n"
             "0667 1947 0671  →  1808 1121 0417  →  SILVER  (✓ leading zeros)",
             size=11.5, color=SOFT, font_name=MONO)

    add_image_fit(s12, SHOT_DIR / "07_rsa_decrypt.png", 6.78, 1.5, 5.9, 4.82, "Live App Screenshot — Decrypt SQUIRREL + Round-Trip Verified")

    set_notes(
        s12,
        "RSA decryption applies M = Cᵈ mod n using the secret private exponent d. Because e·d ≡ 1 (mod φ(n)), "
        "Euler's theorem guarantees we recover the original block M. In Example 2, with p = 53, q = 61, e = 17, "
        "and d = 2753, the ciphertext 3185 2038 2460 2550 decrypts to 1816, 2008, 1717, and 0411, spelling "
        "SQUIRREL. Our app also verifies Example 3—decrypting 0667 1947 0671 with d = 937 to SILVER while "
        "preserving leading zeros in 0417. On the right, notice the green round-trip verification banner "
        "confirming re-encryption matches the original ciphertext identically. Now Eyad Akram will present "
        "our implementation, testing results, and conclusions.",
    )

    # =========================================================================
    # SLIDE 13 — SOFTWARE IMPLEMENTATION (Eyad Akram)
    # =========================================================================
    s13 = prs.slides.add_slide(blank)
    add_header(s13, 13, "Section 5 · Implementation", "Software Implementation & Live Dashboard UI", "Eyad Akram", CYAN)

    add_image_fit(s13, SHOT_DIR / "01_home_dashboard.png", 0.65, 1.52, 5.85, 3.3, "Live App Screenshot — Home Dashboard (Dark Math Lab Theme)")
    add_image_fit(s13, SHOT_DIR / "05_fast_modular.png", 6.82, 1.52, 5.85, 3.3, "Live App Screenshot — Fast Modular Exponentiation (7¹²¹ mod 13)")

    # Bottom tech stack badges
    techs = [
        ("Python 3.11+", "Verified on 3.13.7\nClean modular code", CYAN),
        ("Streamlit UI", "8 dashboard sections\nRuns 100% locally", VIOLET),
        ("Plotly + Pandas", "Interactive dark charts\nStep-by-step tables", GREEN),
        ("UX Polish", "Sample & Reset buttons\nCopyable outputs", AMBER),
    ]
    for i, (t, d, col) in enumerate(techs):
        tx = 0.65 + i * 3.06
        add_card(s13, tx, 5.3, 2.85, 1.4, accent=col)
        add_text(s13, tx + 0.16, 5.5, 2.53, 0.34, t, size=14.5, color=col, bold=True)
        add_text(s13, tx + 0.16, 5.88, 2.53, 0.7, d, size=12, color=SOFT)

    set_notes(
        s13,
        "Thank you, Ahmed. Here are two real screenshots showing our completed user interface: the Home "
        "Dashboard on the left and the Fast Modular Exponentiation module on the right. We styled the app "
        "with a dark Cybersecurity and Mathematics Lab theme so formulas, tables, and Plotly charts remain "
        "easy to read on a classroom projector. Every module includes a concept note, formulas, sample buttons, "
        "reset controls, expandable step tables, and copy-friendly outputs—and every intermediate value is "
        "computed live in Python.",
    )

    # =========================================================================
    # SLIDE 14 — TESTING & RESULTS (Eyad Akram)
    # =========================================================================
    s14 = prs.slides.add_slide(blank)
    add_header(s14, 14, "Section 5 · Quality Assurance", "Automated Testing & Verification Results", "Eyad Akram", GREEN)

    kpis = [
        ("41 / 41", "PYTEST TESTS PASSED", GREEN),
        ("0.16 s", "TOTAL EXECUTION TIME", CYAN),
        ("3 / 3", "RSA TEXTBOOK EXAMPLES", VIOLET),
        ("15 / 15", "INVALID 'a' KEYS REJECTED", AMBER),
    ]
    for i, (val, lbl, col) in enumerate(kpis):
        kx = 0.65 + i * 3.06
        add_card(s14, kx, 1.54, 2.85, 1.28, accent=col)
        add_text(s14, kx + 0.1, 1.72, 2.65, 0.56, val, size=30, color=col, bold=True, font_name=MONO, align=PP_ALIGN.CENTER)
        add_text(s14, kx + 0.1, 2.34, 2.65, 0.3, lbl, size=10, color=MUTED, bold=True, align=PP_ALIGN.CENTER)

    add_table(
        s14, 0.65, 3.08, 12.02, 3.55,
        ["Test Suite", "Key Verified Scenarios", "Result"],
        [
            ["tests/test_caesar.py", "HELLO ↔ KHOOR (k=3), case/punctuation preserved, negative & large shifts, invalid args", "PASS ✓"],
            ["tests/test_affine.py", "HELLO ↔ RCLLA (a=5, b=8, a⁻¹=21), all 12 valid a round-trips, 15 invalid a rejected, collisions", "PASS ✓"],
            ["tests/test_rsa.py", "UPLOAD→2545 2757 1211, SQUIRREL (d=2753), SILVER (d=937), padding, small n, invalid keys/blocks", "PASS ✓"],
            ["tests/test_modular.py", "GCD(0,0)/negatives, zero-safe LCM, Bézout identity, inverse failure, 55x≡34(89)→88, multi/none, φ(n)", "PASS ✓"],
            ["tests/test_fast_modular.py", "7¹²¹ mod 13 = 7, every squaring row verified vs pow(), RSA exponents, b=0, m=1, invalid inputs", "PASS ✓"],
        ],
        col_widths=[2.85, 7.65, 1.52],
        font_size=11.5,
    )

    set_notes(
        s14,
        "To guarantee mathematical accuracy, we built a comprehensive automated pytest suite across five test "
        "files. Running `pytest -v` executes 41 unit tests, and all 41 passed in 0.16 seconds. We tested "
        "standard encryption and decryption, all three RSA textbook examples, leading-zero preservation, "
        "round-trip re-encryption, rejection of all 15 invalid Affine multipliers from 0 to 26, invalid RSA "
        "primes and exponents, zero and negative edge cases, multiple and no-solution linear congruences, "
        "and row-by-row agreement between our repeated-squaring code and Python's built-in pow().",
    )

    # =========================================================================
    # SLIDE 15 — CONCLUSION & FUTURE IMPROVEMENTS (Eyad Akram)
    # =========================================================================
    s15 = prs.slides.add_slide(blank)
    add_header(s15, 15, "Section 5 · Conclusion", "Conclusion, Future Improvements & Thank You", "Eyad Akram", CYAN)

    add_card(s15, 0.65, 1.55, 5.85, 3.05, accent=GREEN)
    add_text(s15, 0.92, 1.76, 5.3, 0.36, "What Cryptography Studio Demonstrates", size=17, color=GREEN, bold=True)
    add_bullets(
        s15, 0.92, 2.24, 5.3, 2.15,
        [
            "Direct bridge from Discrete Mathematics formulas to live working code.",
            "Visual intuition for modular wrap-around, inverse collisions, and binary squaring.",
            "Accurate, transparent textbook RSA with leading-zero preservation & round-trip checks.",
            "Clean, reproducible, locally run Python project verified by 41 passing tests.",
        ],
        size=13, space_after=9, accent=GREEN,
    )

    add_card(s15, 6.82, 1.55, 5.85, 3.05, accent=VIOLET)
    add_text(s15, 7.09, 1.76, 5.3, 0.36, "Future Improvements", size=17, color=VIOLET, bold=True)
    add_bullets(
        s15, 7.09, 2.24, 5.3, 2.15,
        [
            "Diffie-Hellman key exchange interactive module.",
            "Frequency-analysis & brute-force cracker demo for Caesar/Affine.",
            "Miller-Rabin primality testing for larger RSA primes.",
            "Digital signature mode (S = H(M)ᵈ mod n) & PDF/CSV step export.",
            "Optional bilingual English / Arabic interface toggle.",
        ],
        size=13, space_after=8, accent=VIOLET,
    )

    # Thank you banner
    add_card(s15, 0.65, 4.9, 12.02, 1.82, accent=CYAN, fill=RGBColor(0x12, 0x1E, 0x3A))
    add_text(s15, 0.9, 5.14, 11.5, 0.58, "Thank You for Listening!", size=32, color=TEXT, bold=True, align=PP_ALIGN.CENTER)
    add_text(s15, 0.9, 5.76, 11.5, 0.36, "Questions & Discussion  ·  Dr. Ahmed Ragab  ·  Discrete Mathematics  ·  Fayoum University", size=14, color=CYAN, align=PP_ALIGN.CENTER)
    add_text(s15, 0.9, 6.18, 11.5, 0.32, "Shady Ehab El Sayed  ·  Mohamed Yasser Taha  ·  Ammar Mostafa  ·  Ahmed Hossam El Din  ·  Eyad Akram", size=12, color=SOFT, align=PP_ALIGN.CENTER)

    set_notes(
        s15,
        "In conclusion, Cryptography Studio transforms Discrete Mathematics from abstract equations into an "
        "interactive, visual, and verifiable learning experience. It shows how modular arithmetic, Euclidean "
        "algorithms, Euler's totient, and repeated squaring combine into real encryption workflows—while "
        "reminding students why educational RSA differs from production security. In the future, we could add "
        "Diffie-Hellman key exchange, classical cryptanalysis demos, Miller-Rabin primality testing, digital "
        "signatures, and step exports. Thank you very much, Dr. Ahmed, and thank you everyone for listening. "
        "We are happy to answer your questions.",
    )

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(OUT_PATH))
    print(f"Saved presentation to {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build_presentation()
