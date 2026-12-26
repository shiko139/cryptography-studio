"""Cryptography Studio: An Interactive Discrete Mathematics Educational Application.

University: Fayoum University — Faculty of Engineering
Department: Computer and Communication Engineering
Course: Discrete Mathematics | Instructor: Dr. Ahmed Ragab
"""

from __future__ import annotations

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from modules.affine import (
    VALID_A_VALUES,
    affine_collision_preview,
    affine_decrypt,
    affine_encrypt,
)
from modules.caesar import caesar_decrypt, caesar_encrypt
from modules.fast_modular import fast_modular_exponentiation
from modules.modular_arithmetic import (
    compute_lcm,
    euclidean_gcd,
    euler_totient,
    extended_gcd,
    modular_inverse,
    solve_linear_congruence,
)
from modules.rsa import (
    generate_rsa_keys,
    rsa_decrypt_blocks,
    rsa_encrypt_text,
    rsa_verify_roundtrip,
)

# ---------------------------------------------------------------------------
# Page Config & Theme Styling
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="Cryptography Studio | Discrete Mathematics",
    page_icon="🔐",
    layout="wide",
    initial_sidebar_state="expanded",
)

COLORS = {
    "bg": "#0B1020",
    "card": "#151D32",
    "card_alt": "#1A2440",
    "border": "#263354",
    "primary": "#38BDF8",
    "secondary": "#8B5CF6",
    "success": "#22C55E",
    "warning": "#F59E0B",
    "danger": "#EF4444",
    "text": "#F8FAFC",
    "muted": "#94A3B8",
}

TEAM_MEMBERS = [
    ("Shady Ehab El Sayed", "Project Introduction & System Architecture", "Slides 1–3 · Scene 1"),
    ("Mohamed Yasser Taha", "Classical Cryptography (Caesar & Affine)", "Slides 4–6 · Scene 2"),
    ("Ammar Mostafa", "Modular Arithmetic & Fast Exponentiation", "Slides 7–9 · Scene 3"),
    ("Ahmed Hossam El Din", "RSA Cryptosystem", "Slides 10–12 · Scene 4"),
    ("Eyad Akram", "Implementation, Testing & Conclusion", "Slides 13–15 · Scene 5"),
]

NAV_ITEMS = [
    "🏠 Home Dashboard",
    "🔤 Caesar Cipher",
    "✖️ Affine Cipher",
    "🔑 RSA Cryptosystem",
    "🧮 Modular Arithmetic Toolkit",
    "⚡ Fast Modular Exponentiation",
    "📊 Algorithm Comparison",
    "👥 About the Project / Team",
]

st.markdown(
    f"""
    <style>
        .stApp {{
            background-color: {COLORS['bg']};
            color: {COLORS['text']};
        }}
        section[data-testid="stSidebar"] {{
            background-color: #0F1629;
            border-right: 1px solid {COLORS['border']};
        }}
        section[data-testid="stSidebar"] .stRadio > label {{
            font-weight: 600;
            color: {COLORS['muted']};
        }}
        .hero-card {{
            background: linear-gradient(135deg, #151D32 0%, #172342 55%, #1E1B4B 100%);
            border: 1px solid {COLORS['border']};
            border-left: 5px solid {COLORS['primary']};
            border-radius: 14px;
            padding: 1.5rem 1.8rem;
            margin-bottom: 1.2rem;
            box-shadow: 0 8px 24px rgba(0, 0, 0, 0.35);
        }}
        .hero-title {{
            font-size: 2.05rem;
            font-weight: 800;
            margin: 0 0 0.35rem 0;
            background: linear-gradient(90deg, #F8FAFC, #38BDF8, #8B5CF6);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }}
        .hero-subtitle {{
            color: #CBD5E1;
            font-size: 1.02rem;
            margin: 0;
        }}
        .studio-card {{
            background-color: {COLORS['card']};
            border: 1px solid {COLORS['border']};
            border-radius: 12px;
            padding: 1.1rem 1.25rem;
            margin-bottom: 0.9rem;
            height: 100%;
        }}
        .studio-card h4 {{
            color: {COLORS['primary']};
            margin: 0 0 0.4rem 0;
            font-size: 1.02rem;
        }}
        .studio-card p {{
            color: #CBD5E1;
            margin: 0;
            font-size: 0.9rem;
            line-height: 1.48;
        }}
        .kpi-card {{
            background-color: {COLORS['card']};
            border: 1px solid {COLORS['border']};
            border-top: 3px solid {COLORS['primary']};
            border-radius: 10px;
            padding: 0.85rem 1rem;
            text-align: center;
            margin-bottom: 0.7rem;
        }}
        .kpi-card.violet {{ border-top-color: {COLORS['secondary']}; }}
        .kpi-card.green {{ border-top-color: {COLORS['success']}; }}
        .kpi-card.amber {{ border-top-color: {COLORS['warning']}; }}
        .kpi-label {{
            font-size: 0.78rem;
            text-transform: uppercase;
            letter-spacing: 0.06em;
            color: {COLORS['muted']};
            margin-bottom: 0.25rem;
        }}
        .kpi-value {{
            font-size: 1.45rem;
            font-weight: 700;
            color: {COLORS['text']};
            font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
        }}
        .result-banner {{
            background-color: #0D231C;
            border: 1px solid #1E5A3A;
            border-left: 5px solid {COLORS['success']};
            border-radius: 10px;
            padding: 1rem 1.25rem;
            margin: 0.6rem 0;
        }}
        .result-banner .label {{
            font-size: 0.8rem;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            color: #86EFAC;
            font-weight: 600;
        }}
        .result-banner .value {{
            font-size: 1.4rem;
            font-weight: 700;
            color: #F8FAFC;
            font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
            margin-top: 0.2rem;
            word-break: break-word;
        }}
        .badge-row {{
            display: flex;
            flex-wrap: wrap;
            gap: 0.45rem;
            margin-top: 0.8rem;
        }}
        .badge {{
            background-color: rgba(56, 189, 248, 0.14);
            border: 1px solid rgba(56, 189, 248, 0.38);
            color: #7DD3FC;
            border-radius: 999px;
            padding: 0.2rem 0.7rem;
            font-size: 0.78rem;
            font-weight: 600;
        }}
        .badge.violet {{
            background-color: rgba(139, 92, 246, 0.16);
            border-color: rgba(139, 92, 246, 0.45);
            color: #C4B5FD;
        }}
        .badge.green {{
            background-color: rgba(34, 197, 94, 0.14);
            border-color: rgba(34, 197, 94, 0.4);
            color: #86EFAC;
        }}
        .disclaimer-box {{
            background-color: rgba(245, 158, 11, 0.09);
            border: 1px solid rgba(245, 158, 11, 0.35);
            border-left: 4px solid {COLORS['warning']};
            border-radius: 10px;
            padding: 0.8rem 1rem;
            font-size: 0.88rem;
            color: #FDE68A;
            margin: 0.75rem 0;
        }}
        .section-tag {{
            display: inline-block;
            color: {COLORS['primary']};
            font-size: 0.78rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            margin-bottom: 0.25rem;
        }}
        .member-card {{
            background-color: {COLORS['card']};
            border: 1px solid {COLORS['border']};
            border-top: 3px solid {COLORS['secondary']};
            border-radius: 12px;
            padding: 1rem 1.15rem;
            margin-bottom: 0.8rem;
            height: 100%;
        }}
        .member-name {{
            color: {COLORS['text']};
            font-size: 1.05rem;
            font-weight: 700;
            margin-bottom: 0.2rem;
        }}
        .member-role {{
            color: {COLORS['primary']};
            font-size: 0.86rem;
            margin-bottom: 0.35rem;
        }}
        .member-meta {{
            color: {COLORS['muted']};
            font-size: 0.8rem;
        }}
    </style>
    """,
    unsafe_allow_html=True,
)


def _dark_layout(title: str, height: int = 340) -> dict:
    return {
        "title": {"text": title, "font": {"color": COLORS["text"], "size": 15}},
        "paper_bgcolor": "rgba(0,0,0,0)",
        "plot_bgcolor": "rgba(21,29,50,0.65)",
        "font": {"color": COLORS["text"], "size": 12},
        "height": height,
        "margin": {"l": 45, "r": 25, "t": 50, "b": 45},
        "xaxis": {"gridcolor": COLORS["border"], "zerolinecolor": COLORS["border"]},
        "yaxis": {"gridcolor": COLORS["border"], "zerolinecolor": COLORS["border"]},
    }


def _kpi(label: str, value: str, tone: str = "") -> None:
    st.markdown(
        f"""
        <div class="kpi-card {tone}">
            <div class="kpi-label">{label}</div>
            <div class="kpi-value">{value}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def _result_banner(label: str, value: str) -> None:
    st.markdown(
        f"""
        <div class="result-banner">
            <div class="label">{label}</div>
            <div class="value">{value}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def _page_header(tag: str, title: str, subtitle: str) -> None:
    st.markdown(
        f"""
        <div class="hero-card">
            <div class="section-tag">{tag}</div>
            <h1 class="hero-title">{title}</h1>
            <p class="hero-subtitle">{subtitle}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ---------------------------------------------------------------------------
# Sidebar Navigation
# ---------------------------------------------------------------------------
with st.sidebar:
    st.markdown(
        """
        <div style="padding: 0.4rem 0 0.9rem 0; border-bottom: 1px solid #263354; margin-bottom: 0.9rem;">
            <div style="font-size: 1.3rem; font-weight: 800; color: #38BDF8;">🔐 Cryptography Studio</div>
            <div style="font-size: 0.8rem; color: #94A3B8; margin-top: 0.15rem;">Discrete Mathematics Lab</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    page = st.radio("Navigation", NAV_ITEMS, key="nav_page")

    st.markdown("---")
    st.markdown(
        """
        <div style="font-size: 0.8rem; color: #CBD5E1; line-height: 1.55;">
            <strong style="color: #38BDF8;">Fayoum University</strong><br>
            Faculty of Engineering<br>
            Computer &amp; Communication Eng.<br><br>
            <strong>Course:</strong> Discrete Mathematics<br>
            <strong>Instructor:</strong> Dr. Ahmed Ragab<br><br>
            <span style="color: #94A3B8; font-size: 0.74rem;">
                Educational simulator — not for production security.
            </span>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ---------------------------------------------------------------------------
# Session State Defaults
# ---------------------------------------------------------------------------
DEFAULTS = {
    # Caesar
    "caesar_text": "HELLO",
    "caesar_shift": 3,
    "caesar_mode": "Encrypt",
    # Affine
    "affine_text": "HELLO",
    "affine_a": 5,
    "affine_b": 8,
    "affine_mode": "Encrypt",
    # RSA
    "rsa_p": 53,
    "rsa_q": 61,
    "rsa_e": 17,
    "rsa_plain": "UPLOAD",
    "rsa_cipher": "3185 2038 2460 2550",
    # Modular Toolkit
    "gcd_a": 252,
    "gcd_b": 198,
    "lcm_a": 12,
    "lcm_b": 18,
    "inv_a": 17,
    "inv_m": 3120,
    "lc_a": 55,
    "lc_b": 34,
    "lc_m": 89,
    "phi_n": 3233,
    # Fast Modular
    "fme_a": 7,
    "fme_b": 121,
    "fme_m": 13,
    "fme_show_details": True,
}
for k, v in DEFAULTS.items():
    st.session_state.setdefault(k, v)


# ---------------------------------------------------------------------------
# 1. HOME DASHBOARD
# ---------------------------------------------------------------------------
def render_home() -> None:
    st.markdown(
        """
        <div class="hero-card">
            <div class="section-tag">Fayoum University · Faculty of Engineering · Discrete Mathematics</div>
            <h1 class="hero-title">Cryptography Studio</h1>
            <p class="hero-subtitle">
                An interactive Discrete Mathematics laboratory connecting number theory, modular arithmetic,
                and step-by-step encryption algorithms — built for clear classroom explanation and exploration.
            </p>
            <div class="badge-row">
                <span class="badge">Python 3.11+</span>
                <span class="badge">Streamlit Dashboard</span>
                <span class="badge violet">Instructor: Dr. Ahmed Ragab</span>
                <span class="badge green">100% Verified Math Steps</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    k1, k2, k3, k4 = st.columns(4)
    with k1:
        _kpi("Interactive Modules", "6", "")
    with k2:
        _kpi("RSA Textbook Examples", "3", "violet")
    with k3:
        _kpi("Modular Tools", "5", "green")
    with k4:
        _kpi("Team Members", "5", "amber")

    st.subheader("Explore Laboratory Modules")
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown(
            """
            <div class="studio-card">
                <h4>🔤 Caesar Cipher</h4>
                <p>Additive shift cipher modulo 26 with full character-by-character transformation table and interactive alphabet-shift chart.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown(
            """
            <div class="studio-card">
                <h4>🧮 Modular Arithmetic Toolkit</h4>
                <p>Euclidean GCD, LCM, Extended Euclidean modular inverse, Linear Congruence solver, and Euler's Totient φ(n).</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with c2:
        st.markdown(
            """
            <div class="studio-card">
                <h4>✖️ Affine Cipher</h4>
                <p>Linear cipher C = (aP + b) mod 26 with coprimality validation, collision visualization for invalid keys, and inverse steps.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown(
            """
            <div class="studio-card">
                <h4>⚡ Fast Modular Exponentiation</h4>
                <p>Binary exponent decomposition and repeated squaring tables powering efficient RSA encryption and decryption.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with c3:
        st.markdown(
            """
            <div class="studio-card">
                <h4>🔑 RSA Cryptosystem</h4>
                <p>Public-key generation, 4-digit block encoding (A=00..Z=25), leading-zero preservation, repeated-squaring steps, and round-trip checks.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown(
            """
            <div class="studio-card">
                <h4>📊 Algorithm Comparison</h4>
                <p>Side-by-side analysis comparing Caesar, Affine, and RSA across formulas, key types, complexity, and real-world security.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.subheader("Mathematical Pillars Behind Cryptography")
    p1, p2, p3, p4 = st.columns(4)
    pillars = [
        ("Congruence Arithmetic", "a ≡ b (mod m)", "Wraps numbers into a finite ring Z_m, enabling reversible ciphers and bounded computation."),
        ("GCD & Bézout's Identity", "ax + by = gcd(a, b)", "Guarantees when multiplicative inverses exist so Affine and RSA decryption remain unique."),
        ("Euler's Totient φ(n)", "φ(pq) = (p-1)(q-1)", "Counts integers coprime to n, forming the trapdoor basis for computing RSA private exponent d."),
        ("Repeated Squaring", "O(log b) multiplications", "Decomposes huge exponents into powers of two, making large modular powers practical."),
    ]
    for col, (title, formula, desc) in zip((p1, p2, p3, p4), pillars):
        with col:
            st.markdown(
                f"""
                <div class="studio-card">
                    <h4>{title}</h4>
                    <div style="font-family: ui-monospace, monospace; color: #C4B5FD; font-size: 0.85rem; margin-bottom: 0.35rem;">{formula}</div>
                    <p>{desc}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.subheader("Preloaded Course Examples Quick Reference")
    ref_df = pd.DataFrame(
        [
            {"Module": "Caesar Cipher", "Operation": "Encrypt", "Parameters": "k = 3", "Input": "HELLO", "Verified Output": "KHOOR"},
            {"Module": "Affine Cipher", "Operation": "Encrypt", "Parameters": "a = 5, b = 8 (a⁻¹ = 21)", "Input": "HELLO", "Verified Output": "RCLLA"},
            {"Module": "RSA Example 1", "Operation": "Encrypt", "Parameters": "p=53, q=61, e=17 (n=3233)", "Input": "UPLOAD", "Verified Output": "2545 2757 1211"},
            {"Module": "RSA Example 2", "Operation": "Decrypt", "Parameters": "p=53, q=61, e=17 (d=2753)", "Input": "3185 2038 2460 2550", "Verified Output": "SQUIRREL"},
            {"Module": "RSA Example 3", "Operation": "Decrypt", "Parameters": "p=43, q=59, e=13 (d=937)", "Input": "0667 1947 0671", "Verified Output": "SILVER"},
            {"Module": "Linear Congruence", "Operation": "Solve", "Parameters": "55x ≡ 34 (mod 89)", "Input": "a=55, b=34, m=89", "Verified Output": "x ≡ 88 (mod 89)"},
            {"Module": "Fast Mod. Exp.", "Operation": "Compute", "Parameters": "7¹²¹ mod 13", "Input": "a=7, b=121, m=13", "Verified Output": "7"},
        ]
    )
    st.dataframe(ref_df, width='stretch', hide_index=True)

    st.markdown(
        """
        <div class="disclaimer-box">
            <strong>Educational Scope Notice:</strong> Cryptography Studio is an academic Discrete Mathematics
            simulator designed for learning and visualization. Small primes and unpadded textbook block encoding
            make every intermediate step transparent, but they are <strong>not secure</strong> for real-world communication.
            Production RSA uses 2048–4096-bit primes and randomized padding schemes such as OAEP.
        </div>
        """,
        unsafe_allow_html=True,
    )


# ---------------------------------------------------------------------------
# 2. CAESAR CIPHER
# ---------------------------------------------------------------------------
def _caesar_sample() -> None:
    st.session_state["caesar_text"] = "HELLO"
    st.session_state["caesar_shift"] = 3
    st.session_state["caesar_mode"] = "Encrypt"


def _caesar_decrypt_sample() -> None:
    st.session_state["caesar_text"] = "KHOOR"
    st.session_state["caesar_shift"] = 3
    st.session_state["caesar_mode"] = "Decrypt"


def _caesar_reset() -> None:
    st.session_state["caesar_text"] = ""
    st.session_state["caesar_shift"] = 3
    st.session_state["caesar_mode"] = "Encrypt"


def render_caesar() -> None:
    _page_header(
        "Module 1 · Classical Substitution",
        "Caesar Cipher",
        "A monoalphabetic shift cipher where every letter is mapped to 0–25 (A=0, …, Z=25) and shifted modulo 26.",
    )

    f1, f2 = st.columns(2)
    with f1:
        st.latex(r"C = (P + k) \pmod{26}")
        st.caption("Encryption formula — shift forward by k")
    with f2:
        st.latex(r"P = (C - k) \pmod{26}")
        st.caption("Decryption formula — shift backward by k")

    b1, b2, b3, _ = st.columns([1.4, 1.4, 1.0, 2.2])
    b1.button("📥 Sample: HELLO (k=3)", on_click=_caesar_sample, width='stretch')
    b2.button("🔓 Sample: Decrypt KHOOR", on_click=_caesar_decrypt_sample, width='stretch')
    b3.button("🔄 Reset", on_click=_caesar_reset, width='stretch')

    c1, c2, c3 = st.columns([3, 1.2, 1.3])
    with c1:
        text = st.text_input("Plaintext / Ciphertext", key="caesar_text", placeholder="Type a message (spaces and punctuation are preserved)")
    with c2:
        shift = st.number_input("Shift key k", min_value=-1000, max_value=1000, step=1, key="caesar_shift")
    with c3:
        mode = st.radio("Operation", ["Encrypt", "Decrypt"], horizontal=True, key="caesar_mode")

    st.button("⚡ Calculate Transformation", type="primary")

    if text == "":
        st.info("Enter text above or click **Sample: HELLO (k=3)** to see the transformation.")
        return

    res = caesar_encrypt(text, int(shift)) if mode == "Encrypt" else caesar_decrypt(text, int(shift))
    _result_banner(
        f"{'Ciphertext' if mode == 'Encrypt' else 'Decrypted Plaintext'}  ·  {res['formula']}  (effective shift: {res['effective_shift']})",
        res["output_text"],
    )
    st.caption("Copyable output:")
    st.code(res["output_text"], language="text")

    with st.expander("📋 Step-by-Step Character Transformation Table", expanded=True):
        rows = []
        for s in res["steps"]:
            rows.append(
                {
                    "Index": s["index"],
                    "Original": s["original_char"],
                    "Num (P/C)": "—" if s["original_num"] is None else s["original_num"],
                    "Operation": s["operation"],
                    "Result Num": "—" if s["result_num"] is None else s["result_num"],
                    "Output": s["result_char"],
                }
            )
        st.dataframe(pd.DataFrame(rows), width='stretch', hide_index=True)

    with st.expander("🔄 Interactive Alphabet-Shift Visualization", expanded=True):
        mapping = res["alphabet_mapping"]
        plain_letters = [m["plain_letter"] for m in mapping]
        shifted_letters = [m["cipher_letter"] for m in mapping]
        shifted_nums = [m["cipher_num"] for m in mapping]

        fig = go.Figure()
        fig.add_trace(
            go.Bar(
                x=plain_letters,
                y=[m["plain_num"] for m in mapping],
                name="Original Index (0–25)",
                marker_color=COLORS["secondary"],
                opacity=0.45,
                hovertemplate="Input: %{x} (%{y})<extra></extra>",
            )
        )
        fig.add_trace(
            go.Scatter(
                x=plain_letters,
                y=shifted_nums,
                mode="lines+markers+text",
                name="Mapped Index",
                line={"color": COLORS["primary"], "width": 2.5},
                marker={"size": 10, "color": COLORS["primary"]},
                text=shifted_letters,
                textposition="top center",
                textfont={"color": "#7DD3FC", "size": 11},
                hovertemplate="Input: %{x} → Output: %{text} (%{y})<extra></extra>",
            )
        )
        layout = _dark_layout(f"Alphabet Shift Mapping — {res['formula']}", height=350)
        layout["yaxis"]["range"] = [-1, 29]
        layout["xaxis"]["title"] = "Input Letter (A–Z)"
        layout["yaxis"]["title"] = "Numeric Value (0–25)"
        layout["legend"] = {"orientation": "h", "y": 1.12, "x": 0}
        fig.update_layout(**layout)
        st.plotly_chart(fig, width='stretch')

        map_df = pd.DataFrame(
            {
                "Input": plain_letters,
                "→": ["→"] * 26,
                "Output": shifted_letters,
            }
        ).T
        st.dataframe(map_df, width='stretch')


# ---------------------------------------------------------------------------
# 3. AFFINE CIPHER
# ---------------------------------------------------------------------------
def _affine_valid_sample() -> None:
    st.session_state["affine_text"] = "HELLO"
    st.session_state["affine_a"] = 5
    st.session_state["affine_b"] = 8
    st.session_state["affine_mode"] = "Encrypt"


def _affine_invalid_sample() -> None:
    st.session_state["affine_text"] = "HELLO"
    st.session_state["affine_a"] = 4
    st.session_state["affine_b"] = 8
    st.session_state["affine_mode"] = "Encrypt"


def _affine_reset() -> None:
    st.session_state["affine_text"] = ""
    st.session_state["affine_a"] = 5
    st.session_state["affine_b"] = 8
    st.session_state["affine_mode"] = "Encrypt"


def render_affine() -> None:
    _page_header(
        "Module 2 · Classical Linear Cipher",
        "Affine Cipher",
        "Combines multiplication and addition modulo 26. Unique decryption requires gcd(a, 26) = 1 so the modular inverse a⁻¹ exists.",
    )

    f1, f2 = st.columns(2)
    with f1:
        st.latex(r"C = (aP + b) \pmod{26}")
        st.caption("Encryption — requires gcd(a, 26) = 1")
    with f2:
        st.latex(r"P = a^{-1}(C - b) \pmod{26}")
        st.caption("Decryption — uses modular inverse a⁻¹ mod 26")

    b1, b2, b3, _ = st.columns([1.6, 1.6, 1.0, 1.8])
    b1.button("📥 Valid Sample (a=5, b=8)", on_click=_affine_valid_sample, width='stretch')
    b2.button("⚠️ Test Invalid Key (a=4, b=8)", on_click=_affine_invalid_sample, width='stretch')
    b3.button("🔄 Reset", on_click=_affine_reset, width='stretch')

    c1, c2, c3, c4 = st.columns([2.8, 1.0, 1.0, 1.4])
    with c1:
        text = st.text_input("Plaintext / Ciphertext", key="affine_text", placeholder="Enter message...")
    with c2:
        a = st.number_input("Multiplier a", min_value=-200, max_value=200, step=1, key="affine_a")
    with c3:
        b = st.number_input("Shift b", min_value=-200, max_value=200, step=1, key="affine_b")
    with c4:
        mode = st.radio("Operation", ["Encrypt", "Decrypt"], horizontal=True, key="affine_mode")

    st.caption(
        "Valid values of `a` (mod 26): "
        + ", ".join(str(v) for v in VALID_A_VALUES)
        + "  (exactly 12 values since φ(26) = 12 → 12 × 26 = 312 total keys)."
    )

    st.button("⚡ Calculate Affine Cipher", type="primary")

    try:
        res = (
            affine_encrypt(text, int(a), int(b))
            if mode == "Encrypt"
            else affine_decrypt(text, int(a), int(b))
        )
    except ValueError as err:
        st.error(f"**Invalid Key — Unique Decryption Impossible**\n\n{err}")
        st.markdown("#### Why Collisions Break Decryption")
        preview = affine_collision_preview(int(a), int(b))
        preview_df = pd.DataFrame(preview)
        fig = go.Figure()
        fig.add_trace(
            go.Scatter(
                x=preview_df["plain_letter"],
                y=preview_df["cipher_num"],
                mode="markers+text",
                text=preview_df["cipher_letter"],
                textposition="top center",
                marker={
                    "size": 12,
                    "color": [
                        COLORS["danger"] if c > 1 else COLORS["primary"]
                        for c in preview_df["collision_count"]
                    ],
                },
                customdata=preview_df["collides_with"],
                hovertemplate=(
                    "Plain: %{x} → Cipher: %{text} (%{y})<br>"
                    "Plaintext letters mapping here: %{customdata}<extra></extra>"
                ),
            )
        )
        layout = _dark_layout(f"Non-Invertible Mapping for a = {a}, b = {b} (Red = Collisions)", height=330)
        layout["xaxis"]["title"] = "Plaintext Letter"
        layout["yaxis"]["title"] = "Ciphertext Value (0–25)"
        layout["yaxis"]["range"] = [-1, 29]
        fig.update_layout(**layout)
        st.plotly_chart(fig, width='stretch')
        return

    k1, k2, k3 = st.columns(3)
    with k1:
        _kpi("Multiplier a", str(res["a"]))
    with k2:
        _kpi("Shift b", str(res["b"]), "violet")
    with k3:
        _kpi("Modular Inverse a⁻¹ mod 26", str(res["a_inv"]), "green")

    if text == "":
        st.info("Key is valid! Enter text above to encrypt or decrypt.")
    else:
        _result_banner(
            f"{'Ciphertext' if mode == 'Encrypt' else 'Decrypted Plaintext'}  ·  {res['formula']}",
            res["output_text"],
        )
        st.caption("Copyable output:")
        st.code(res["output_text"], language="text")

        with st.expander("📋 Step-by-Step Character Transformation Table", expanded=True):
            rows = [
                {
                    "Index": s["index"],
                    "Original": s["original_char"],
                    "Num (P/C)": "—" if s["original_num"] is None else s["original_num"],
                    "Operation": s["operation"],
                    "Result Num": "—" if s["result_num"] is None else s["result_num"],
                    "Output": s["result_char"],
                }
                for s in res["steps"]
            ]
            st.dataframe(pd.DataFrame(rows), width='stretch', hide_index=True)

    with st.expander(f"🧮 Modular Inverse Calculation: {int(a)}⁻¹ mod 26 (Extended Euclidean Algorithm)"):
        inv = res["inverse_info"]
        st.write(inv["explanation"])
        st.success(f"Verification: {inv['verification']}")
        st.dataframe(pd.DataFrame(inv["steps"]), width='stretch', hide_index=True)

    with st.expander("📈 Affine Bijection Mapping & Comparison with Caesar Cipher"):
        map_df = pd.DataFrame(res["mapping_table"])
        fig = go.Figure()
        fig.add_trace(
            go.Scatter(
                x=map_df["plain_letter"],
                y=map_df["cipher_num"],
                mode="markers+text",
                text=map_df["cipher_letter"],
                textposition="top center",
                marker={"size": 11, "color": COLORS["success"]},
                hovertemplate="Plain: %{x} → Cipher: %{text} (%{y})<extra></extra>",
            )
        )
        layout = _dark_layout(f"One-to-One Bijection for a = {a}, b = {b} (All 26 Outputs Unique)", height=310)
        layout["xaxis"]["title"] = "Plaintext Letter (A–Z)"
        layout["yaxis"]["title"] = "Ciphertext Index (0–25)"
        layout["yaxis"]["range"] = [-1, 29]
        fig.update_layout(**layout)
        st.plotly_chart(fig, width='stretch')

        cmp_df = pd.DataFrame(
            [
                {"Feature": "Formula", "Caesar Cipher": "C = (P + k) mod 26", "Affine Cipher": "C = (aP + b) mod 26"},
                {"Feature": "Key Condition", "Caesar Cipher": "Any integer k", "Affine Cipher": "gcd(a, 26) = 1; any integer b"},
                {"Feature": "Key Space (mod 26)", "Caesar Cipher": "26 keys", "Affine Cipher": "φ(26) × 26 = 12 × 26 = 312 keys"},
                {"Feature": "Relationship", "Caesar Cipher": "Special case of Affine with a = 1", "Affine Cipher": "Generalizes Caesar using multiplication"},
                {"Feature": "Security", "Caesar Cipher": "Trivial brute force", "Affine Cipher": "Still weak to brute force & frequency analysis"},
            ]
        )
        st.dataframe(cmp_df, width='stretch', hide_index=True)


# ---------------------------------------------------------------------------
# 4. RSA CRYPTOSYSTEM
# ---------------------------------------------------------------------------
def _rsa_ex1() -> None:
    st.session_state["rsa_p"] = 53
    st.session_state["rsa_q"] = 61
    st.session_state["rsa_e"] = 17
    st.session_state["rsa_plain"] = "UPLOAD"


def _rsa_ex2() -> None:
    st.session_state["rsa_p"] = 53
    st.session_state["rsa_q"] = 61
    st.session_state["rsa_e"] = 17
    st.session_state["rsa_cipher"] = "3185 2038 2460 2550"


def _rsa_ex3() -> None:
    st.session_state["rsa_p"] = 43
    st.session_state["rsa_q"] = 59
    st.session_state["rsa_e"] = 13
    st.session_state["rsa_cipher"] = "0667 1947 0671"


def _rsa_reset() -> None:
    st.session_state["rsa_p"] = 53
    st.session_state["rsa_q"] = 61
    st.session_state["rsa_e"] = 17
    st.session_state["rsa_plain"] = ""
    st.session_state["rsa_cipher"] = ""


def _render_fme_trace_inline(fme: dict, title: str) -> None:
    st.markdown(f"**{title}**")
    st.write(
        f"Binary exponent: `({fme['binary_exponent']})₂`  ·  "
        f"Powers of two: `{fme['decomposition_str']}`"
    )
    if fme["squaring_table"]:
        sq_df = pd.DataFrame(
            [
                {
                    "i": r["bit_index"],
                    "2^i": r["power_of_two"],
                    "Bit": r["bit"],
                    "Squaring Calculation": r["calculation"],
                    "Result mod m": r["square_mod"],
                    "Used?": "✓ Yes" if r["selected"] else "No",
                }
                for r in fme["squaring_table"]
            ]
        )
        st.dataframe(sq_df, width='stretch', hide_index=True)
    if fme["multiplication_steps"]:
        m_df = pd.DataFrame(
            [
                {
                    "Step": m["step"],
                    "Selected 2^i": m["power_of_two"],
                    "Factor": m["factor"],
                    "Modular Product": m["calculation"],
                    "Running Total": m["running_after"],
                }
                for m in fme["multiplication_steps"]
            ]
        )
        st.dataframe(m_df, width='stretch', hide_index=True)
    st.success(f"Final result: **{fme['base']}^{fme['exponent']} mod {fme['modulus']} = {fme['result']}**")


def render_rsa() -> None:
    _page_header(
        "Module 3 · Public-Key Cryptography",
        "RSA Cryptosystem",
        "Interactive educational simulator demonstrating key generation, A=00..Z=25 block encoding, repeated-squaring encryption/decryption, and round-trip verification.",
    )

    st.markdown(
        """
        <div class="disclaimer-box">
            <strong>Textbook RSA vs. Production RSA:</strong> This module uses small primes and deterministic
            letter-to-number blocks (A=00, …, Z=25) so every step can be checked by hand. Real-world RSA uses
            primes with 1024+ bits (2048–4096-bit modulus <em>n</em>) and randomized padding (OAEP) to prevent
            factoring and structural attacks.
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("**Quick-Load Course Examples:**")
    q1, q2, q3, q4 = st.columns([1.45, 1.55, 1.45, 0.85])
    q1.button("📥 Ex 1: Encrypt UPLOAD", on_click=_rsa_ex1, width='stretch')
    q2.button("🔓 Ex 2: Decrypt SQUIRREL", on_click=_rsa_ex2, width='stretch')
    q3.button("🔓 Ex 3: Decrypt SILVER", on_click=_rsa_ex3, width='stretch')
    q4.button("🔄 Reset", on_click=_rsa_reset, width='stretch')

    st.subheader("Step A — RSA Key Generation")
    kf1, kf2 = st.columns(2)
    with kf1:
        st.latex(r"n = p \times q, \qquad \varphi(n) = (p - 1)(q - 1)")
    with kf2:
        st.latex(r"e \cdot d \equiv 1 \pmod{\varphi(n)}")

    pc1, pc2, pc3 = st.columns(3)
    with pc1:
        p = st.number_input("Prime p", min_value=2, max_value=100_000, step=1, key="rsa_p")
    with pc2:
        q = st.number_input("Prime q", min_value=2, max_value=100_000, step=1, key="rsa_q")
    with pc3:
        e = st.number_input("Public exponent e", min_value=1, max_value=10_000_000, step=1, key="rsa_e")

    try:
        keys = generate_rsa_keys(int(p), int(q), int(e))
    except ValueError as err:
        st.error(f"**Invalid RSA Key Parameters**\n\n{err}")
        return

    k1, k2, k3, k4, k5, k6 = st.columns(6)
    with k1:
        _kpi("Prime p", str(keys["p"]))
    with k2:
        _kpi("Prime q", str(keys["q"]))
    with k3:
        _kpi("Modulus n", str(keys["n"]), "violet")
    with k4:
        _kpi("Totient φ(n)", str(keys["phi_n"]), "violet")
    with k5:
        _kpi("Public e", str(keys["e"]), "green")
    with k6:
        _kpi("Private d", str(keys["d"]), "amber")

    pk1, pk2 = st.columns(2)
    with pk1:
        _result_banner("Public Key (n, e)", f"({keys['n']}, {keys['e']})")
    with pk2:
        _result_banner("Private Key (n, d)", f"({keys['n']}, {keys['d']})")

    st.info(f"**Block Format:** {keys['block_format_explanation']}  (`{keys['verification']}`)")

    with st.expander(f"🧮 Extended Euclidean Algorithm for d = {keys['e']}⁻¹ mod {keys['phi_n']}"):
        d_info = keys["d_inverse_info"]
        st.write(d_info["explanation"])
        st.success(f"Verification: {d_info['verification']}")
        st.dataframe(pd.DataFrame(d_info["steps"]), width='stretch', hide_index=True)

    st.subheader("Step B — Encrypt & Decrypt Messages")
    tab_enc, tab_dec = st.tabs(["🔒 Encrypt Plaintext", "🔓 Decrypt Ciphertext Blocks"])

    with tab_enc:
        st.latex(r"C = M^{e} \pmod{n}")
        plain_input = st.text_input(
            "Plaintext message (English letters A–Z; non-letters ignored)",
            key="rsa_plain",
            placeholder="e.g., UPLOAD",
        )
        st.button("🔒 Encrypt Message", type="primary", key="btn_rsa_encrypt")

        if plain_input.strip() == "":
            st.info("Enter plaintext above or click **Ex 1: Encrypt UPLOAD**.")
        elif keys["letters_per_block"] == 0:
            st.error(keys["block_format_explanation"])
        else:
            try:
                enc = rsa_encrypt_text(
                    plain_input, keys["n"], keys["e"], letters_per_block=keys["letters_per_block"]
                )
            except ValueError as err:
                st.error(str(err))
            else:
                if enc["removed_chars"]:
                    st.caption(f"Ignored non-letter characters: `{enc['removed_chars']}`")
                if enc["padded"]:
                    st.caption(
                        f"Message length was odd for 2-letter blocks — padded with `X` to `{enc['padded_text']}`."
                    )

                _result_banner(
                    f"Encrypted Ciphertext Blocks (n={enc['n']}, e={enc['e']})",
                    enc["ciphertext_output"],
                )
                st.caption("Copyable ciphertext:")
                st.code(enc["ciphertext_output"], language="text")

                summary_df = pd.DataFrame(
                    [
                        {
                            "Block #": r["block_index"],
                            "Letters": r["letters"],
                            "Plain Block M": r["m_str"],
                            "Computation": r["formula"],
                            "Cipher Block C": r["c_str"],
                        }
                        for r in enc["block_results"]
                    ]
                )
                st.dataframe(summary_df, width='stretch', hide_index=True)

                with st.expander("🔍 Step-by-Step Repeated Squaring (Encryption)"):
                    for r in enc["block_results"]:
                        _render_fme_trace_inline(
                            r["fme_steps"],
                            f"Block {r['block_index']} ('{r['letters']}' → {r['m_str']}): "
                            f"{r['m_value']}^{enc['e']} mod {enc['n']} = {r['c_str']}",
                        )
                        st.markdown("---")

    with tab_dec:
        st.latex(r"M = C^{d} \pmod{n}")
        cipher_input = st.text_input(
            "Ciphertext blocks (space- or comma-separated integers)",
            key="rsa_cipher",
            placeholder="e.g., 3185 2038 2460 2550",
        )
        st.button("🔓 Decrypt Blocks", type="primary", key="btn_rsa_decrypt")

        if cipher_input.strip() == "":
            st.info("Enter ciphertext blocks above or click **Ex 2: Decrypt SQUIRREL** / **Ex 3: Decrypt SILVER**.")
        elif keys["letters_per_block"] == 0:
            st.error(keys["block_format_explanation"])
        else:
            try:
                dec = rsa_decrypt_blocks(
                    cipher_input, keys["n"], keys["d"], letters_per_block=keys["letters_per_block"]
                )
            except ValueError as err:
                st.error(str(err))
            else:
                _result_banner(
                    f"Decrypted Plaintext (n={dec['n']}, d={dec['d']})",
                    dec["plaintext_output"],
                )
                st.caption("Copyable plaintext:")
                st.code(dec["plaintext_output"], language="text")

                summary_df = pd.DataFrame(
                    [
                        {
                            "Block #": r["block_index"],
                            "Cipher Block C": r["c_str"],
                            "Computation": r["formula"],
                            "Plain Block M": r["m_str"],
                            "Decoded Letters": r["letters"],
                        }
                        for r in dec["block_results"]
                    ]
                )
                st.dataframe(summary_df, width='stretch', hide_index=True)

                # Round-trip re-encryption verification
                verify = rsa_verify_roundtrip(
                    dec["plaintext_output"],
                    dec["ciphertext_blocks_int"],
                    keys["n"],
                    keys["e"],
                    dec["letters_per_block"],
                )
                if verify["matches"]:
                    st.success(
                        f"**{verify['explanation']}**\n\n"
                        f"Original: `{verify['original_str']}`  ==  Re-encrypted: `{verify['reencrypted_str']}`"
                    )
                else:
                    st.error(verify["explanation"])

                with st.expander("🔍 Step-by-Step Repeated Squaring (Decryption)"):
                    for r in dec["block_results"]:
                        _render_fme_trace_inline(
                            r["fme_steps"],
                            f"Block {r['block_index']} ({r['c_str']} → '{r['letters']}'): "
                            f"{r['c_value']}^{dec['d']} mod {dec['n']} = {r['m_str']}",
                        )
                        st.markdown("---")


# ---------------------------------------------------------------------------
# 5. MODULAR ARITHMETIC TOOLKIT
# ---------------------------------------------------------------------------
def _set_state(**kwargs) -> None:
    for k, v in kwargs.items():
        st.session_state[k] = v


def render_modular_toolkit() -> None:
    _page_header(
        "Module 4 · Number Theory Engine",
        "Modular Arithmetic Toolkit",
        "Five core Discrete Mathematics calculators with exact division steps, Bézout coefficients, and cryptographic explanations.",
    )

    t_gcd, t_lcm, t_inv, t_lc, t_phi = st.tabs(
        [
            "A. GCD (Euclidean)",
            "B. LCM",
            "C. Modular Inverse",
            "D. Linear Congruence",
            "E. Euler Totient φ(n)",
        ]
    )

    # A. GCD
    with t_gcd:
        st.markdown("Computes the Greatest Common Divisor using the **Euclidean Algorithm**.")
        st.latex(r"\gcd(a, b) = \gcd(b,\; a \bmod b)")
        b1, b2, _ = st.columns([1.4, 1.0, 3.0])
        b1.button("📥 Sample (252, 198)", on_click=_set_state, kwargs={"gcd_a": 252, "gcd_b": 198}, width='stretch')
        b2.button("🔄 Reset", on_click=_set_state, kwargs={"gcd_a": 0, "gcd_b": 0}, key="gcd_reset", width='stretch')

        c1, c2 = st.columns(2)
        ga = c1.number_input("Integer a", step=1, key="gcd_a")
        gb = c2.number_input("Integer b", step=1, key="gcd_b")
        st.button("⚡ Calculate GCD", type="primary", key="btn_gcd")

        res = euclidean_gcd(int(ga), int(gb))
        _result_banner(f"gcd({int(ga)}, {int(gb)})", str(res["gcd"]))
        st.write(res["explanation"])
        with st.expander("📋 Euclidean Division Steps", expanded=True):
            if res["steps"]:
                st.dataframe(pd.DataFrame(res["steps"]), width='stretch', hide_index=True)
            else:
                st.info("No division steps required.")

    # B. LCM
    with t_lcm:
        st.markdown("Computes the Least Common Multiple using its exact relationship to GCD.")
        st.latex(r"\operatorname{lcm}(a, b) = \frac{|a \cdot b|}{\gcd(a, b)}")
        b1, b2, _ = st.columns([1.4, 1.0, 3.0])
        b1.button("📥 Sample (12, 18)", on_click=_set_state, kwargs={"lcm_a": 12, "lcm_b": 18}, width='stretch')
        b2.button("🔄 Reset", on_click=_set_state, kwargs={"lcm_a": 0, "lcm_b": 0}, key="lcm_reset", width='stretch')

        c1, c2 = st.columns(2)
        la = c1.number_input("Integer a", step=1, key="lcm_a")
        lb = c2.number_input("Integer b", step=1, key="lcm_b")
        st.button("⚡ Calculate LCM", type="primary", key="btn_lcm")

        res = compute_lcm(int(la), int(lb))
        k1, k2 = st.columns(2)
        with k1:
            _kpi("gcd(a, b)", str(res["gcd"]))
        with k2:
            _kpi("lcm(a, b)", str(res["lcm"]), "green")
        st.write(res["explanation"])
        st.code(res["formula"], language="text")
        with st.expander("📋 Underlying GCD Division Steps"):
            if res["gcd_steps"]:
                st.dataframe(pd.DataFrame(res["gcd_steps"]), width='stretch', hide_index=True)
            else:
                st.info("Handled directly because at least one input is 0.")

    # C. Modular Inverse
    with t_inv:
        st.markdown("Finds `x` such that `a·x ≡ 1 (mod m)` using the **Extended Euclidean Algorithm**.")
        st.latex(r"a x \equiv 1 \pmod{m} \iff \gcd(a, m) = 1")
        b1, b2, b3, _ = st.columns([1.6, 1.5, 1.0, 1.9])
        b1.button("📥 RSA Sample (17, 3120)", on_click=_set_state, kwargs={"inv_a": 17, "inv_m": 3120}, width='stretch')
        b2.button("⚠️ No-Inverse (6, 26)", on_click=_set_state, kwargs={"inv_a": 6, "inv_m": 26}, width='stretch')
        b3.button("🔄 Reset", on_click=_set_state, kwargs={"inv_a": 1, "inv_m": 26}, key="inv_reset", width='stretch')

        c1, c2 = st.columns(2)
        ia = c1.number_input("Integer a", step=1, key="inv_a")
        im = c2.number_input("Modulus m (≥ 2)", min_value=2, step=1, key="inv_m")
        st.button("⚡ Find Modular Inverse", type="primary", key="btn_inv")

        res = modular_inverse(int(ia), int(im))
        if res["exists"]:
            _result_banner(f"Modular Inverse of {int(ia)} mod {int(im)}", str(res["inverse"]))
            st.success(f"Verification: {res['verification']}  ·  Bézout: `{res['bezout_equation']}`")
        else:
            st.error(f"**No Modular Inverse Exists**\n\n{res['explanation']}")

        with st.expander("📋 Extended Euclidean Algorithm Steps", expanded=True):
            st.write(res["explanation"])
            st.dataframe(pd.DataFrame(res["steps"]), width='stretch', hide_index=True)

    # D. Linear Congruence Solver
    with t_lc:
        st.markdown("Solves linear congruences of the form `a·x ≡ b (mod m)`, handling unique, multiple, and no-solution cases.")
        st.latex(r"a x \equiv b \pmod{m}")
        b1, b2, b3, b4 = st.columns([1.65, 1.5, 1.45, 0.9])
        b1.button("📥 Sample: 55x ≡ 34 (mod 89)", on_click=_set_state, kwargs={"lc_a": 55, "lc_b": 34, "lc_m": 89}, width='stretch')
        b2.button("🔢 Multi: 6x ≡ 10 (mod 14)", on_click=_set_state, kwargs={"lc_a": 6, "lc_b": 10, "lc_m": 14}, width='stretch')
        b3.button("🚫 None: 6x ≡ 5 (mod 14)", on_click=_set_state, kwargs={"lc_a": 6, "lc_b": 5, "lc_m": 14}, width='stretch')
        b4.button("🔄 Reset", on_click=_set_state, kwargs={"lc_a": 1, "lc_b": 0, "lc_m": 26}, key="lc_reset", width='stretch')

        c1, c2, c3 = st.columns(3)
        lca = c1.number_input("Coefficient a", step=1, key="lc_a")
        lcb = c2.number_input("Right-hand side b", step=1, key="lc_b")
        lcm = c3.number_input("Modulus m (≥ 2)", min_value=2, step=1, key="lc_m")
        st.button("⚡ Solve Congruence", type="primary", key="btn_lc")

        res = solve_linear_congruence(int(lca), int(lcb), int(lcm))
        if not res["has_solution"]:
            st.error(f"**No Solution Exists**\n\n{res['explanation']}")
        else:
            sol_display = ", ".join(str(s) for s in res["solutions"][:30])
            if len(res["solutions"]) > 30:
                sol_display += f", … ({len(res['solutions'])} total)"
            _result_banner(
                f"{res['general_form']}  ({res['num_solutions']} incongruent solution{'s' if res['num_solutions'] != 1 else ''} mod {int(lcm)})",
                f"x ≡ {sol_display} (mod {int(lcm)})",
            )
            st.write(res["explanation"])

        with st.expander("📋 Detailed Solution Steps & Verification", expanded=True):
            st.write(f"**gcd({int(lca)}, {int(lcm)}) = {res['gcd']}**")
            if res["reduced_congruence"]:
                st.write(f"Reduced congruence: `{res['reduced_congruence']}`")
            if res["gcd_steps"]:
                st.markdown("Euclidean GCD steps:")
                st.dataframe(pd.DataFrame(res["gcd_steps"]), width='stretch', hide_index=True)
            if res["inverse_info"] and res["inverse_info"]["steps"]:
                st.markdown("Extended Euclidean steps for reduced inverse:")
                st.dataframe(pd.DataFrame(res["inverse_info"]["steps"]), width='stretch', hide_index=True)
            if res["verifications"]:
                st.markdown("Verification:")
                for v in res["verifications"]:
                    st.code(v, language="text")

    # E. Euler Totient
    with t_phi:
        st.markdown("Counts how many positive integers from `1` to `n` are coprime to `n`.")
        st.latex(r"\varphi(n) = n \prod_{p \mid n} \left(1 - \frac{1}{p}\right)")
        b1, b2, b3, _ = st.columns([1.45, 1.4, 1.0, 2.15])
        b1.button("📥 RSA n = 3233", on_click=_set_state, kwargs={"phi_n": 3233}, width='stretch')
        b2.button("📥 Small n = 26", on_click=_set_state, kwargs={"phi_n": 26}, width='stretch')
        b3.button("🔄 Reset", on_click=_set_state, kwargs={"phi_n": 12}, key="phi_reset", width='stretch')

        n_val = st.number_input("Positive integer n (1 to 10,000,000)", min_value=1, max_value=10_000_000, step=1, key="phi_n")
        st.button("⚡ Calculate φ(n)", type="primary", key="btn_phi")

        res = euler_totient(int(n_val))
        k1, k2, k3 = st.columns(3)
        with k1:
            _kpi("n", str(res["n"]))
        with k2:
            _kpi("Prime Factorization", res["factorization_str"], "violet")
        with k3:
            _kpi("φ(n)", str(res["phi"]), "green")

        st.code(res["formula_steps"], language="text")
        st.info(f"**Connection to RSA:** {res['rsa_note']}")

        if res["coprimes"] is not None:
            with st.expander(f"📋 All {res['phi']} Integers Coprime to {res['n']}", expanded=True):
                st.write(", ".join(str(c) for c in res["coprimes"]))


# ---------------------------------------------------------------------------
# 6. FAST MODULAR EXPONENTIATION
# ---------------------------------------------------------------------------
def _fme_sample() -> None:
    st.session_state["fme_a"] = 7
    st.session_state["fme_b"] = 121
    st.session_state["fme_m"] = 13
    st.session_state["fme_show_details"] = True


def _fme_rsa_sample() -> None:
    st.session_state["fme_a"] = 2015
    st.session_state["fme_b"] = 17
    st.session_state["fme_m"] = 3233
    st.session_state["fme_show_details"] = True


def _fme_reset() -> None:
    st.session_state["fme_a"] = 2
    st.session_state["fme_b"] = 10
    st.session_state["fme_m"] = 13
    st.session_state["fme_show_details"] = True


def render_fast_modular() -> None:
    _page_header(
        "Module 5 · Efficient Computation",
        "Fast Modular Exponentiation",
        "Computes aᵇ mod m in O(log₂ b) modular multiplications using binary decomposition and repeated squaring — the exact engine behind RSA.",
    )

    st.latex(r"a^{b} \bmod m = \prod_{\substack{i:\; b_i = 1}} \left(a^{2^i} \bmod m\right) \pmod{m}")

    b1, b2, b3, _ = st.columns([1.6, 1.8, 1.0, 1.6])
    b1.button("📥 Sample: 7¹²¹ mod 13", on_click=_fme_sample, width='stretch')
    b2.button("🔑 RSA Block: 2015¹⁷ mod 3233", on_click=_fme_rsa_sample, width='stretch')
    b3.button("🔄 Reset", on_click=_fme_reset, width='stretch')

    c1, c2, c3 = st.columns(3)
    with c1:
        base = st.number_input("Base a", step=1, key="fme_a")
    with c2:
        exp = st.number_input("Exponent b (≥ 0)", min_value=0, step=1, key="fme_b")
    with c3:
        mod = st.number_input("Modulus m (≥ 1)", min_value=1, step=1, key="fme_m")

    show_details = st.checkbox("Show Detailed Calculation", key="fme_show_details")
    st.button("⚡ Compute aᵇ mod m", type="primary", key="btn_fme")

    res = fast_modular_exponentiation(int(base), int(exp), int(mod))

    k1, k2, k3 = st.columns(3)
    with k1:
        _kpi("Binary Exponent (b)₂", res["binary_exponent"], "violet")
    with k2:
        _kpi("Squaring Steps", str(len(res["squaring_table"])), "")
    with k3:
        _kpi(f"{int(base)}^{int(exp)} mod {int(mod)}", str(res["result"]), "green")

    _result_banner(
        f"Final Result  ·  Verified against Python pow({int(base)}, {int(exp)}, {int(mod)})",
        f"{int(base)}^{int(exp)} mod {int(mod)} = {res['result']}",
    )

    if show_details:
        st.markdown("#### 1. Binary Representation & Powers-of-Two Decomposition")
        st.code(f"{int(exp)} = ({res['binary_exponent']})₂ = {res['decomposition_str']}", language="text")

        if res["squaring_table"]:
            st.markdown("#### 2. Repeated Squaring Table")
            sq_df = pd.DataFrame(
                [
                    {
                        "Bit Index i": r["bit_index"],
                        "Power 2^i": r["power_of_two"],
                        "Binary Bit": r["bit"],
                        "Calculation": r["calculation"],
                        "Value mod m": r["square_mod"],
                        "Selected": "✓ Yes" if r["selected"] else "—",
                    }
                    for r in res["squaring_table"]
                ]
            )
            st.dataframe(sq_df, width='stretch', hide_index=True)

            st.markdown("#### 3. Selected Powers & Modular Multiplication Steps")
            sel_str = " × ".join(f"{int(base)}^{r['power_of_two']}" for r in res["selected_powers"])
            val_str = " × ".join(str(r["square_mod"]) for r in res["selected_powers"])
            st.write(f"**Selected terms:** `{sel_str} ≡ {val_str} (mod {int(mod)})`")

            mult_df = pd.DataFrame(
                [
                    {
                        "Step": m["step"],
                        "Power 2^i": m["power_of_two"],
                        "Selected Residue": m["factor"],
                        "Modular Multiplication": m["calculation"],
                        "Running Result": m["running_after"],
                    }
                    for m in res["multiplication_steps"]
                ]
            )
            st.dataframe(mult_df, width='stretch', hide_index=True)

            # Plotly visualization of squaring residues
            fig = go.Figure()
            fig.add_trace(
                go.Bar(
                    x=[f"2^{r['bit_index']}={r['power_of_two']}" for r in res["squaring_table"]],
                    y=[r["square_mod"] for r in res["squaring_table"]],
                    marker_color=[
                        COLORS["success"] if r["selected"] else "#334155"
                        for r in res["squaring_table"]
                    ],
                    text=[f"{r['square_mod']} ({'used' if r['selected'] else 'skip'})" for r in res["squaring_table"]],
                    textposition="outside",
                    hovertemplate="Power: %{x}<br>Residue mod m: %{y}<extra></extra>",
                )
            )
            layout = _dark_layout(
                f"Residues of {int(base)}^(2^i) mod {int(mod)} (Green = Selected by Binary Bit 1)",
                height=340,
            )
            layout["xaxis"]["title"] = "Power of Two"
            layout["yaxis"]["title"] = "Residue (mod m)"
            fig.update_layout(**layout)
            st.plotly_chart(fig, width='stretch')

        st.info(
            f"**Summary:** {res['explanation']}  "
            f"Direct exponentiation of `{int(base)}^{int(exp)}` would produce a huge intermediate number, "
            f"whereas repeated squaring only needs **{len(res['squaring_table'])} squaring iterations** — "
            f"which is why RSA encryption/decryption is fast even for large exponents."
        )


# ---------------------------------------------------------------------------
# 7. ALGORITHM COMPARISON
# ---------------------------------------------------------------------------
def render_comparison() -> None:
    _page_header(
        "Module 6 · Synthesis & Evaluation",
        "Algorithm Comparison",
        "Comparing classical symmetric substitution ciphers (Caesar & Affine) against asymmetric public-key cryptography (RSA).",
    )

    cmp_df = pd.DataFrame(
        [
            {
                "Criterion": "Mathematical Foundation",
                "Caesar Cipher": "Modular addition on Z₂₆",
                "Affine Cipher": "Linear congruences & multiplicative inverse mod 26",
                "RSA Cryptosystem": "Prime factorization, Euler's totient φ(n), modular exponentiation",
            },
            {
                "Criterion": "Key Type",
                "Caesar Cipher": "Symmetric (single shared shift k)",
                "Affine Cipher": "Symmetric (shared pair a, b with gcd(a, 26) = 1)",
                "RSA Cryptosystem": "Asymmetric — Public key (n, e), Private key (n, d)",
            },
            {
                "Criterion": "Encryption Formula",
                "Caesar Cipher": "C = (P + k) mod 26",
                "Affine Cipher": "C = (aP + b) mod 26",
                "RSA Cryptosystem": "C = Mᵉ mod n",
            },
            {
                "Criterion": "Decryption Formula",
                "Caesar Cipher": "P = (C − k) mod 26",
                "Affine Cipher": "P = a⁻¹(C − b) mod 26",
                "RSA Cryptosystem": "M = Cᵈ mod n",
            },
            {
                "Criterion": "Introductory Complexity",
                "Caesar Cipher": "O(L) — one addition per letter; 26 keys",
                "Affine Cipher": "O(L) — one multiply & add per letter; 312 keys",
                "RSA Cryptosystem": "O(log d) modular multiplications per block (repeated squaring)",
            },
            {
                "Criterion": "Educational Advantages",
                "Caesar Cipher": "Intuitive intro to modular wrap-around & A=0..Z=25",
                "Affine Cipher": "Demonstrates why gcd(a, m) = 1 is required for inverses",
                "RSA Cryptosystem": "Unites primes, φ(n), Extended GCD, and fast exponentiation",
            },
            {
                "Criterion": "Security Limitations",
                "Caesar Cipher": "Broken immediately by brute force (25 non-trivial keys) or frequency analysis",
                "Affine Cipher": "Broken easily by brute force (311 non-trivial keys) or 2 known letters",
                "RSA Cryptosystem": "Textbook small-prime RSA is easily factored & unpadded; real RSA needs ≥2048-bit keys + OAEP",
            },
            {
                "Criterion": "Practical Applications",
                "Caesar Cipher": "Historical puzzles, ROT13 obfuscation, teaching basics",
                "Affine Cipher": "Classroom exercises in linear congruences & modular inverses",
                "RSA Cryptosystem": "Real-world RSA underpins TLS certificates, digital signatures & secure key exchange",
            },
        ]
    )
    st.dataframe(cmp_df, width='stretch', hide_index=True)

    st.subheader("Key Space Comparison (Logarithmic Scale)")
    fig = go.Figure()
    labels = ["Caesar (mod 26)", "Affine (mod 26)", "Textbook RSA (n=3233)", "Note: 2048-bit RSA (n≈10⁶¹⁶)"]
    # Display log10(order of magnitude) so students appreciate scale without pretending textbook RSA is huge
    import math
    values_log10 = [math.log10(26), math.log10(312), math.log10(3120), 616.0]
    fig.add_trace(
        go.Bar(
            x=labels,
            y=values_log10,
            marker_color=[COLORS["primary"], COLORS["secondary"], COLORS["warning"], COLORS["success"]],
            text=["26 keys", "312 keys", "φ(n) = 3,120 (tiny!)", "~10⁶¹⁶ modulus"],
            textposition="outside",
            hovertemplate="%{x}<br>log₁₀(scale) ≈ %{y:.2f}<extra></extra>",
        )
    )
    layout = _dark_layout("Order-of-Magnitude Comparison (log₁₀ scale)", height=360)
    layout["yaxis"]["title"] = "log₁₀(Key Space / Modulus Scale)"
    layout["yaxis"]["range"] = [0, 680]
    fig.update_layout(**layout)
    st.plotly_chart(fig, width='stretch')

    c1, c2 = st.columns(2)
    with c1:
        st.markdown(
            """
            <div class="studio-card">
                <h4>Classical Substitution Ciphers (Caesar &amp; Affine)</h4>
                <p>Both encrypt one character at a time using a <strong>shared secret key</strong> (symmetric).
                Anyone who can encrypt can immediately compute the decryption key. Because they preserve letter
                frequencies and have tiny key spaces (26 and 312), they are used strictly to teach modular
                arithmetic concepts — never for confidentiality.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with c2:
        st.markdown(
            """
            <div class="studio-card">
                <h4>Public-Key Cryptosystem (RSA)</h4>
                <p>RSA separates keys into a <strong>public key (n, e)</strong> anyone can use to encrypt and a
                <strong>private key (n, d)</strong> kept secret to decrypt (asymmetric). Security relies on the
                asymmetry between easy multiplication (p × q) and hard integer factorization of huge moduli.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown(
        """
        <div class="disclaimer-box">
            <strong>Important Academic Clarification:</strong> Our Python implementation of RSA demonstrates exact
            textbook mathematics using small primes such as <em>p = 53, q = 61</em> (<em>n = 3233</em>). A computer can
            factor 3233 in microseconds, and deterministic 4-digit letter blocks leak repeated patterns. Therefore,
            this project provides <strong>educational visualization only</strong>, not real-world cryptographic security.
        </div>
        """,
        unsafe_allow_html=True,
    )


# ---------------------------------------------------------------------------
# 8. ABOUT THE PROJECT / TEAM
# ---------------------------------------------------------------------------
def render_about() -> None:
    _page_header(
        "Academic Credits & Overview",
        "About Cryptography Studio",
        "A Discrete Mathematics university mini-project built by Computer and Communication Engineering students at Fayoum University.",
    )

    m1, m2, m3 = st.columns(3)
    with m1:
        _kpi("University", "Fayoum Univ.", "")
    with m2:
        _kpi("Course", "Discrete Math", "violet")
    with m3:
        _kpi("Instructor", "Dr. Ahmed Ragab", "green")

    st.subheader("Project Team (5 Members)")
    row1 = st.columns(3)
    row2 = st.columns(2)
    cols = list(row1) + list(row2)
    for col, (name, role, slides) in zip(cols, TEAM_MEMBERS):
        with col:
            st.markdown(
                f"""
                <div class="member-card">
                    <div class="member-name">{name}</div>
                    <div class="member-role">{role}</div>
                    <div class="member-meta">Presentation: {slides}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.subheader("Technology Stack & Project Structure")
    t1, t2 = st.columns(2)
    with t1:
        st.markdown(
            """
            <div class="studio-card">
                <h4>Technologies Used</h4>
                <p>• <strong>Python 3.11+</strong> — core algorithms and math engine<br>
                   • <strong>Streamlit</strong> — interactive web dashboard UI<br>
                   • <strong>Plotly</strong> — dark-themed mathematical visualizations<br>
                   • <strong>Pandas</strong> — structured step-by-step tables<br>
                   • <strong>pytest</strong> — automated mathematical &amp; edge-case tests<br>
                   • <strong>python-pptx</strong> — editable 15-slide academic presentation</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with t2:
        st.markdown(
            """
            <div class="studio-card">
                <h4>Academic Design Goals</h4>
                <p>• Run 100% locally with <code>streamlit run app.py</code><br>
                   • No databases, cloud services, paid APIs, or external AI<br>
                   • Every intermediate step computed dynamically — never fabricated<br>
                   • Exact match with Discrete Mathematics textbook examples<br>
                   • Clear educational distinction vs. production cryptography</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.info(
        "**Faculty:** Faculty of Engineering  ·  "
        "**Department:** Computer and Communication Engineering  ·  "
        "**University:** Fayoum University, Egypt"
    )


# ---------------------------------------------------------------------------
# Page Router
# ---------------------------------------------------------------------------
ROUTES = {
    NAV_ITEMS[0]: render_home,
    NAV_ITEMS[1]: render_caesar,
    NAV_ITEMS[2]: render_affine,
    NAV_ITEMS[3]: render_rsa,
    NAV_ITEMS[4]: render_modular_toolkit,
    NAV_ITEMS[5]: render_fast_modular,
    NAV_ITEMS[6]: render_comparison,
    NAV_ITEMS[7]: render_about,
}

ROUTES[page]()
