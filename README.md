# Cryptography Studio: An Interactive Discrete Mathematics Application

[![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-38BDF8?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/UI-Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Tests](https://img.shields.io/badge/Tests-41%20passing-22C55E?style=flat-square&logo=pytest&logoColor=white)](tests/)
[![CI](https://github.com/shiko139/cryptography-studio/actions/workflows/ci.yml/badge.svg)](https://github.com/shiko139/cryptography-studio/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-8B5CF6?style=flat-square)](LICENSE)

**University:** Fayoum University  
**Faculty:** Faculty of Engineering  
**Department:** Computer and Communication Engineering  
**Course:** Discrete Mathematics  
**Instructor:** Dr. Ahmed Ragab  

---

## Project Description

**Cryptography Studio** is an interactive, locally run Python and Streamlit educational dashboard designed to connect **Discrete Mathematics** theory with practical cryptography. Every mathematical step—Euclidean division, Bézout coefficients, modular inverses, binary exponent decomposition, repeated squaring, and RSA block encoding—is computed live in Python and displayed transparently for students and instructors.

> **Educational Scope Disclaimer:** This application is built strictly for academic learning and classroom demonstration. It uses small primes and deterministic unpadded letter-to-number encoding (`A=00 .. Z=25`) so students can verify calculations by hand. It is **not** intended for real-world cryptographic security.

---

## Features

1. **Home Dashboard** — Overview of all laboratory modules, mathematical pillars, preloaded course example reference table, and educational scope disclaimer.
2. **Caesar Cipher** — Encryption/decryption using `C = (P + k) mod 26` and `P = (C - k) mod 26`, preserving spaces, punctuation, and letter case, with a character transformation table and interactive Plotly alphabet-shift chart.
3. **Affine Cipher** — Encryption/decryption using `C = (aP + b) mod 26` and `P = a⁻¹(C - b) mod 26`, strict `gcd(a, 26) = 1` validation, Extended Euclidean inverse breakdown, collision visualization for invalid keys, and Caesar vs. Affine comparison.
4. **RSA Cryptosystem** — Key generation (`p, q, e → n, φ(n), d`), standard 4-digit block encoding (`A=00 .. Z=25`), automatic block-size adaptation for smaller moduli, leading-zero preservation, repeated-squaring trace per block, round-trip re-encryption verification, and preloaded textbook examples.
5. **Modular Arithmetic Toolkit** — Five dedicated calculators:
   - **A. GCD Calculator** (Euclidean Algorithm with division steps)
   - **B. LCM Calculator** (`|ab| / gcd(a, b)`, safe zero handling)
   - **C. Modular Inverse Calculator** (Extended Euclidean Algorithm + failure explanation)
   - **D. Linear Congruence Solver** (`ax ≡ b (mod m)` for unique, multiple, and no-solution cases)
   - **E. Euler's Totient Calculator** (`φ(n)` with prime factorization and RSA explanation)
6. **Fast Modular Exponentiation** — Binary exponent representation, powers-of-two decomposition, repeated squaring table, selected powers, modular multiplication steps, and residue bar chart.
7. **Algorithm Comparison** — Structured comparison of Caesar, Affine, and RSA across mathematical foundations, key types, formulas, complexity, advantages, limitations, and practical applications, plus a logarithmic key-space scale chart.
8. **About the Project / Team** — Academic metadata, team members, technology stack, and design principles.

---

## Technologies Used

- **Python 3.11+** (verified on Python 3.13.7)
- **Streamlit** — interactive local web dashboard
- **Plotly** — dark-themed mathematical visualizations
- **Pandas** — structured step-by-step tables
- **python-pptx** — editable 15-slide PowerPoint presentation generation
- **Pillow** — image handling for presentation assets
- **pytest** — automated unit testing

No databases, cloud infrastructure, paid APIs, authentication systems, or external AI services are used.

---

## Live Preview Screenshots

### Home Dashboard
![Cryptography Studio Home Dashboard](presentation/screenshots/01_home_dashboard.png)

### RSA Cryptosystem (Encrypt `UPLOAD` → `2545 2757 1211`)
![RSA Encryption Screenshot](presentation/screenshots/06_rsa_encrypt.png)

### Fast Modular Exponentiation (`7^121 mod 13 = 7`)
![Fast Modular Exponentiation Screenshot](presentation/screenshots/05_fast_modular.png)

---

## Documentation & Deliverables Index

| Deliverable | Description |
| :--- | :--- |
| [Cryptography_Studio_Presentation.pptx](presentation/Cryptography_Studio_Presentation.pptx) | Editable 15-slide 16:9 PowerPoint deck with embedded speaker notes & real screenshots |
| [docs/Project_Report.md](docs/Project_Report.md) | Complete 13-section academic project report |
| [docs/Team_Roles.md](docs/Team_Roles.md) | Presentation assignments and suggested technical scope for all 5 members |
| [docs/Presentation_Speaker_Notes.md](docs/Presentation_Speaker_Notes.md) | Slide-by-slide spoken English speaker notes |
| [docs/Demo_Video_Script.md](docs/Demo_Video_Script.md) | 5–7 minute screen-recording script across all 5 scenes |
| [docs/Questions_and_Answers.md](docs/Questions_and_Answers.md) | 25 realistic professor Q&A items with concise technical answers |

---

## Installation & How to Run (Windows)

Open **PowerShell**:

```powershell
# 1. Clone the repository
git clone https://github.com/shiko139/cryptography-studio.git
cd cryptography-studio

# 2. Create a virtual environment
python -m venv .venv

# 3. Install required dependencies
.\.venv\Scripts\python.exe -m pip install -r requirements.txt

# 4. Launch the Streamlit application
.\.venv\Scripts\streamlit.exe run app.py
```

If your environment already has the dependencies installed globally or your virtual environment is activated:

```powershell
.\.venv\Scripts\Activate.ps1
streamlit run app.py
```

Streamlit will open the dashboard automatically in your browser (typically at `http://localhost:8501`).

### Run from VS Code

Open the project folder in VS Code, choose **Cryptography Studio (Streamlit)** from **Run and Debug**, then press **F5**. This starts the Streamlit server and opens the dashboard in your browser.

The **Run Python File** button runs `app.py` as a regular Python script; it does not start the Streamlit web app. To run from the terminal instead, use the `streamlit run app.py` command above.

---

## Running Automated Tests

```powershell
.\.venv\Scripts\pytest.exe -v
```

Current verified result: **41 passed in 0.16s** across:
- `tests/test_caesar.py`
- `tests/test_affine.py`
- `tests/test_rsa.py`
- `tests/test_modular.py`
- `tests/test_fast_modular.py`

---

## Verified Sample Inputs & Expected Outputs

| Module | Operation | Parameters | Input | Expected Output |
| :--- | :--- | :--- | :--- | :--- |
| Caesar Cipher | Encrypt | `k = 3` | `HELLO` | `KHOOR` |
| Caesar Cipher | Decrypt | `k = 3` | `KHOOR` | `HELLO` |
| Affine Cipher | Encrypt | `a = 5, b = 8` (`a⁻¹ = 21`) | `HELLO` | `RCLLA` |
| Affine Cipher | Decrypt | `a = 5, b = 8` (`a⁻¹ = 21`) | `RCLLA` | `HELLO` |
| RSA Example 1 | Encrypt | `p=53, q=61, e=17` (`n=3233`) | `UPLOAD` | `2545 2757 1211` |
| RSA Example 2 | Decrypt | `p=53, q=61, e=17` (`d=2753`) | `3185 2038 2460 2550` | `SQUIRREL` |
| RSA Example 3 | Decrypt | `p=43, q=59, e=13` (`d=937`) | `0667 1947 0671` | `SILVER` |
| Linear Congruence | Solve | `55x ≡ 34 (mod 89)` | `a=55, b=34, m=89` | `x ≡ 88 (mod 89)` |
| Fast Mod. Exp. | Compute | `a=7, b=121, m=13` | `7^121 mod 13` | `7` (`1111001₂`) |
| Euler Totient | Compute | `n=3233` (`53 × 61`) | `3233` | `φ(3233) = 3120` |

---

## Project Structure

```text
cryptography-studio/
├── app.py
├── pytest.ini
├── requirements.txt
├── README.md
├── .streamlit/
│   └── config.toml
├── modules/
│   ├── __init__.py
│   ├── caesar.py
│   ├── affine.py
│   ├── rsa.py
│   ├── modular_arithmetic.py
│   └── fast_modular.py
├── utils/
│   ├── __init__.py
│   ├── validation.py
│   └── formatting.py
├── tests/
│   ├── test_caesar.py
│   ├── test_affine.py
│   ├── test_rsa.py
│   ├── test_modular.py
│   └── test_fast_modular.py
├── presentation/
│   ├── Cryptography_Studio_Presentation.pptx
│   ├── capture_screenshots.py
│   ├── generate_presentation.py
│   └── screenshots/
└── docs/
    ├── Project_Report.md
    ├── Team_Roles.md
    ├── Demo_Video_Script.md
    ├── Presentation_Speaker_Notes.md
    └── Questions_and_Answers.md
```

---

## Troubleshooting

- **`streamlit` is not recognized:** Use the virtual environment executable `.\.venv\Scripts\streamlit.exe run app.py` or activate `.venv` first.
- **PowerShell blocks `Activate.ps1`:** Run `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser` once, or call `.\.venv\Scripts\python.exe` and `.\.venv\Scripts\streamlit.exe` directly without activating.
- **Port 8501 already in use:** Launch on another port with `.\.venv\Scripts\streamlit.exe run app.py --server.port 8502`.
- **`ModuleNotFoundError: No module named 'modules'` during `pytest`:** Always run `pytest` from inside the `cryptography-studio/` directory where `pytest.ini` sets `pythonpath = .`.

---

## Team Members

1. **Shady Ehab El Sayed** — Project Introduction & System Architecture
2. **Mohamed Yasser Taha** — Classical Cryptography (Caesar & Affine)
3. **Ammar Mostafa** — Mathematical Foundations (Modular Arithmetic & Fast Exponentiation)
4. **Ahmed Hossam El Din** — RSA Cryptosystem
5. **Eyad Akram** — Implementation, Testing & Conclusion
