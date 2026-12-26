# Team Roles & Responsibilities

**Project:** Cryptography Studio: An Interactive Discrete Mathematics Application  
**University:** Fayoum University — Faculty of Engineering  
**Department:** Computer and Communication Engineering  
**Course:** Discrete Mathematics  
**Instructor:** Dr. Ahmed Ragab  

> **Note on Authorship:** This document defines each team member's confirmed **presentation and demonstration responsibilities** along with **suggested technical responsibilities** for organizing the project work. Individual code authorship is not attributed here unless confirmed by the team members themselves.

---

## Summary Table

| # | Team Member | Presentation Role | Slides | Demo Scene | Suggested Technical Scope |
| :---: | :--- | :--- | :---: | :---: | :--- |
| 1 | **Shady Ehab El Sayed** | Project Introduction & System Architecture | Slides 1–3 | Scene 1 (45–60s) | Dashboard layout, navigation architecture, theme design, integration coordination |
| 2 | **Mohamed Yasser Taha** | Classical Cryptography | Slides 4–6 | Scene 2 (60–75s) | Caesar Cipher, Affine Cipher, key validation, alphabet-shift & collision visuals |
| 3 | **Ammar Mostafa** | Mathematical Foundations | Slides 7–9 | Scene 3 (60–75s) | Euclidean/Extended GCD, LCM, modular inverse, linear congruence, Euler's φ(n), repeated squaring |
| 4 | **Ahmed Hossam El Din** | RSA Cryptosystem | Slides 10–12 | Scene 4 (90–120s) | RSA key generation, 4-digit block encoding, encryption/decryption, round-trip verification |
| 5 | **Eyad Akram** | Implementation, Testing & Conclusion | Slides 13–15 | Scene 5 (45–60s) | Automated `pytest` suite, edge-case validation, UI verification, documentation & final packaging |

---

## Detailed Role Breakdown

### 1. Shady Ehab El Sayed
- **Confirmed Presentation Scope:** Slides 1–3 (~2 minutes)
  - Slide 1: Title Slide (project title, course, instructor, university, all five members)
  - Slide 2: Problem Statement (why cryptography matters, Discrete Math link, objectives)
  - Slide 3: System Overview (architecture, modules, tech stack, user workflow)
- **Confirmed Demo Video Scope:** Scene 1 — Introduction (45–60s) showing the Home Dashboard.
- **Suggested Technical Responsibilities:**
  - Define overall application structure and module boundaries.
  - Design the sidebar navigation across all 8 sections and Home Dashboard overview.
  - Coordinate visual branding, color palette, and educational disclaimers.

### 2. Mohamed Yasser Taha
- **Confirmed Presentation Scope:** Slides 4–6 (~2 minutes)
  - Slide 4: Caesar Cipher formulas and `HELLO → KHOOR` example
  - Slide 5: Affine Cipher formulas, `gcd(a, 26) = 1` condition, and `a=5, b=8` example
  - Slide 6: Classical Cipher Demonstration, real screenshots, Caesar vs. Affine comparison
- **Confirmed Demo Video Scope:** Scene 2 — Classical Cryptography (60–75s).
- **Suggested Technical Responsibilities:**
  - Review `modules/caesar.py` and `modules/affine.py` mathematical accuracy.
  - Verify case and punctuation preservation and invalid-key collision explanations.
  - Validate the Caesar vs. Affine comparison table and Plotly alphabet visuals.

### 3. Ammar Mostafa
- **Confirmed Presentation Scope:** Slides 7–9 (~2 minutes)
  - Slide 7: Modular Arithmetic (congruences, operations, role in cryptography)
  - Slide 8: Euclidean & Extended Euclidean Algorithms (GCD, inverse, worked example)
  - Slide 9: Fast Modular Exponentiation (`7^121 mod 13 = 7`, binary decomposition, RSA link)
- **Confirmed Demo Video Scope:** Scene 3 — Mathematical Toolkit (60–75s).
- **Suggested Technical Responsibilities:**
  - Review `modules/modular_arithmetic.py` and `modules/fast_modular.py` step-by-step traces.
  - Confirm Bézout identity sign handling, zero edge cases for GCD/LCM, and linear congruence cases.
  - Verify repeated-squaring tables match `pow(a, b, m)`.

### 4. Ahmed Hossam El Din
- **Confirmed Presentation Scope:** Slides 10–12 (~2–3 minutes)
  - Slide 10: Introduction to RSA (public/private keys, key-generation flowchart)
  - Slide 11: RSA Encryption (`UPLOAD → 2545 2757 1211`, block encoding)
  - Slide 12: RSA Decryption (`3185 2038 2460 2550 → SQUIRREL`, `d = 2753`)
- **Confirmed Demo Video Scope:** Scene 4 — RSA Cryptosystem (90–120s).
- **Suggested Technical Responsibilities:**
  - Review `modules/rsa.py` key generation, parameter checks, and `A=00 .. Z=25` block encoding.
  - Confirm leading-zero preservation (`0003`, `0417`, `0667`, `0671`) and small-modulus adaptation.
  - Verify all three required course examples (`UPLOAD`, `SQUIRREL`, `SILVER`) and round-trip re-encryption.

### 5. Eyad Akram
- **Confirmed Presentation Scope:** Slides 13–15 (~2 minutes)
  - Slide 13: Software Implementation (Python, Streamlit, UI screenshots)
  - Slide 14: Testing and Results (41 automated `pytest` tests and textbook verification matrix)
  - Slide 15: Conclusion and Future Improvements (+ thank-you message)
- **Confirmed Demo Video Scope:** Scene 5 — Testing and Conclusion (45–60s).
- **Suggested Technical Responsibilities:**
  - Review automated unit tests in `tests/` and verify reproducible execution with `pytest -v`.
  - Check error messages for invalid Affine keys, invalid RSA parameters, and out-of-range blocks.
  - Review `README.md`, `Project_Report.md`, `Questions_and_Answers.md`, and final slide deck consistency.
