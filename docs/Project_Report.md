# Project Report: Cryptography Studio

**Title:** Cryptography Studio: An Interactive Discrete Mathematics Application  
**University:** Fayoum University  
**Faculty:** Faculty of Engineering  
**Department:** Computer and Communication Engineering  
**Course:** Discrete Mathematics  
**Instructor:** Dr. Ahmed Ragab  
**Team Members:** Shady Ehab El Sayed · Mohamed Yasser Taha · Ammar Mostafa · Ahmed Hossam El Din · Eyad Akram

---

## 1. Abstract

**Cryptography Studio** is a locally executed, interactive educational web application developed in Python and Streamlit to illustrate how foundational concepts from **Discrete Mathematics** power classical and public-key cryptography. The application implements the Caesar Cipher, Affine Cipher, educational RSA Cryptosystem, Fast Modular Exponentiation, and a five-part Modular Arithmetic Toolkit (GCD, LCM, Modular Inverse, Linear Congruence Solver, and Euler's Totient function). Rather than treating encryption as a black box, every module displays exact, dynamically computed intermediate steps, visualizations, and validation explanations. An automated `pytest` test suite of **41 tests** verifies correctness across textbook examples, round-trip invariants, invalid-key rejection, and boundary conditions (**41 passed in 0.16 seconds**).

---

## 2. Introduction

Cryptography protects modern digital communication, banking, software verification, and authentication. Beneath these engineering systems lies Discrete Mathematics: modular congruences, prime numbers, greatest common divisors, Bézout's identity, Euler's totient theorem, and efficient binary exponentiation. In undergraduate classrooms, students frequently learn these formulas separately and compute them manually on paper, which can obscure how the algorithms interconnect. Cryptography Studio bridges this gap by combining an approachable, modern web dashboard with transparent step-by-step mathematical traces.

---

## 3. Problem Statement

Students learning cryptography in Discrete Mathematics encounter three common challenges:

1. **Fragmented understanding:** Modular arithmetic, Euclidean algorithms, and RSA are often taught as isolated exercises rather than one integrated pipeline.
2. **Error-prone manual arithmetic:** Large repeated-squaring tables and Extended Euclidean calculations are tedious and easy to miscalculate by hand.
3. **Lack of visual intuition for invalid keys:** Understanding *why* `gcd(a, 26) ≠ 1` breaks the Affine Cipher or *why* `e` must be coprime to `φ(n)` in RSA is far clearer when users can trigger collisions and validation errors interactively.

---

## 4. Objectives

- Build an intuitive, locally run educational dashboard requiring no cloud infrastructure, databases, or paid APIs.
- Implement accurate encryption and decryption for the **Caesar Cipher**, **Affine Cipher**, and **RSA Cryptosystem**.
- Provide interactive calculators for **Euclidean GCD**, **LCM**, **Extended Euclidean Modular Inverse**, **Linear Congruences**, **Euler's Totient φ(n)**, and **Fast Modular Exponentiation**.
- Display real, verified step-by-step intermediate calculations matching Python's exact arithmetic.
- Match all required course textbook examples, including `UPLOAD → 2545 2757 1211`, `3185 2038 2460 2550 → SQUIRREL`, `0667 1947 0671 → SILVER`, `55x ≡ 34 (mod 89) → x ≡ 88`, and `7¹²¹ mod 13 = 7`.
- Clearly distinguish educational textbook RSA from real-world secure cryptographic implementations.
- Verify all modules using automated unit tests (`pytest`).

---

## 5. Mathematical Background

### 5.1 Modular Arithmetic & Congruences
For integers `a`, `b`, and modulus `m ≥ 1`, we write `a ≡ b (mod m)` if and only if `m` divides `(a − b)`. Modular arithmetic restricts integers to the finite residue set `{0, 1, …, m − 1}`, enabling cyclic wrap-around over alphabets (`m = 26`) and finite rings (`Z_n`).

### 5.2 Euclidean & Extended Euclidean Algorithms
The **Euclidean Algorithm** computes `gcd(a, b)` using repeated division: `gcd(a, b) = gcd(b, a mod b)` until the remainder reaches `0`. The **Extended Euclidean Algorithm** tracks linear coefficients `x` and `y` satisfying **Bézout's identity**:

$$a x + b y = \gcd(a, b)$$

When `gcd(a, m) = 1`, reducing modulo `m` yields `a x ≡ 1 (mod m)`, meaning `x mod m` is the unique **modular multiplicative inverse** `a⁻¹ mod m`.

### 5.3 Linear Congruences
A linear congruence `a x ≡ b (mod m)` has solutions if and only if `g = gcd(a, m)` divides `b`. When solvable, there are exactly `g` incongruent solutions modulo `m`, obtained by dividing the congruence by `g`, solving the reduced congruence `(a/g)x ≡ (b/g) (mod m/g)`, and generating `x₀ + k(m/g)` for `k = 0, …, g − 1`.

### 5.4 Euler's Totient Function φ(n)
Euler's totient `φ(n)` counts positive integers `1 ≤ k ≤ n` with `gcd(k, n) = 1`. Using prime factorization:

$$\varphi(n) = n \prod_{p \mid n}\left(1 - \frac{1}{p}\right)$$

For a prime `p`, `φ(p) = p − 1`. For a product of two distinct primes `n = p × q`, `φ(n) = (p − 1)(q − 1)`.

### 5.5 Binary Repeated Squaring (Fast Modular Exponentiation)
Computing `aᵇ mod m` naively requires `b − 1` multiplications and creates huge intermediate integers. Writing `b` in binary as `b = Σ b_i 2^i` allows computing `a^(2^i) mod m` by repeated squaring and multiplying only the terms where `b_i = 1`, reducing complexity to `O(log₂ b)` modular operations with every intermediate value bounded below `m²`.

---

## 6. Algorithms

### 6.1 Caesar Cipher
Maps `A = 0, …, Z = 25`. Encryption: `C = (P + k) mod 26`; decryption: `P = (C − k) mod 26`. Non-alphabetic characters (spaces, punctuation, digits) and letter case are preserved.

### 6.2 Affine Cipher
Encryption: `C = (aP + b) mod 26`; decryption: `P = a⁻¹(C − b) mod 26`. Requires `gcd(a, 26) = 1`, allowing exactly `φ(26) = 12` valid multipliers (`1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25`) and `12 × 26 = 312` total keys. Invalid keys cause collisions where multiple plaintext letters map to the same ciphertext letter.

### 6.3 Educational RSA Cryptosystem
1. **Key Generation:** Choose distinct primes `p, q`; compute `n = p × q` and `φ(n) = (p − 1)(q − 1)`. Choose `e` such that `1 < e < φ(n)` and `gcd(e, φ(n)) = 1`. Compute `d ≡ e⁻¹ (mod φ(n))` via the Extended Euclidean Algorithm. Public key: `(n, e)`; private key: `(n, d)`.
2. **Block Encoding:** Map `A = 00, …, Z = 25`. When `n > 2525`, group two letters per 4-digit block (`0000–2525`), padding odd-length messages with `X`. When `25 < n ≤ 2525`, adapt automatically to 1-letter (2-digit) blocks so every `M < n`.
3. **Encryption:** `C = Mᵉ mod n`, displaying leading zeros.
4. **Decryption:** `M = Cᵈ mod n`, preserving leading zeros before decoding 2-digit chunks back into letters.
5. **Verification:** Re-encrypt decrypted plaintext with `(n, e)` to confirm an exact block-by-block match.

---

## 7. Software Architecture

The project uses a clean three-layer local architecture:

- **Presentation Layer (`app.py`, `.streamlit/config.toml`):** Dark Cybersecurity / Mathematics Lab Streamlit dashboard (`#0B1020`, `#151D32`, `#38BDF8`, `#8B5CF6`, `#22C55E`, `#F8FAFC`) with 8 navigation sections, callback-driven sample/reset buttons, copyable `st.code` outputs, Pandas tables, and Plotly charts.
- **Mathematical Engine (`modules/`):**
  - `caesar.py` — Caesar encryption, decryption, character steps, and alphabet map.
  - `affine.py` — Affine encryption, decryption, Extended Euclidean inverse trace, and collision preview.
  - `rsa.py` — Key generation, adaptive block encoding/decoding, encryption/decryption with per-block repeated squaring, and round-trip verification.
  - `modular_arithmetic.py` — Euclidean GCD, LCM, Extended GCD, Modular Inverse, Linear Congruence Solver, and Euler's Totient.
  - `fast_modular.py` — Binary decomposition, repeated-squaring table, and multiplication trace.
- **Utilities & Tests (`utils/`, `tests/`):** Deterministic primality testing (`6k ± 1`), educational validation exceptions, formatting helpers, and 5 `pytest` modules.

---

## 8. Implementation

The application was implemented in **Python 3.13.7** (compatible with Python 3.11+) using only lightweight, open-source packages (`streamlit`, `plotly`, `pandas`, `python-pptx`, `Pillow`, `pytest`).

Key engineering decisions include:
- **Zero fabricated steps:** Every displayed division step, Bézout coefficient, squaring row, and product is generated directly by the same algorithm producing the final result.
- **Dual verification:** RSA and Fast Modular Exponentiation verify every repeated-squaring result directly against Python's built-in `pow(base, exponent, modulus)`.
- **Leading-zero safety:** Ciphertext and plaintext blocks are formatted with explicit zero padding (`f"{val:0{width}d}"`) so blocks like `0003` (`AD`), `0417` (`ER`), `0667`, and `0671` never lose leading zeros.
- **Educational error messaging:** Invalid keys raise descriptive `ValueError` messages explaining the mathematical reason for failure rather than crashing with tracebacks.

---

## 9. Testing

Automated verification was performed using **pytest** (`.\.venv\Scripts\pytest.exe -v`) configured via `pytest.ini`. Five test files cover:

| Test File | Coverage |
| :--- | :--- |
| `tests/test_caesar.py` | `HELLO → KHOOR` round-trip, case/punctuation preservation, negative/large shifts, empty/zero-shift edge cases, invalid arguments |
| `tests/test_affine.py` | `HELLO → RCLLA` (`a=5, b=8, a⁻¹=21`), round-trip for all 12 valid `a` values, rejection of all 15 invalid `a` values in `0..26`, collision preview, negative `b` |
| `tests/test_rsa.py` | All 3 required textbook examples (`UPLOAD`, `SQUIRREL`, `SILVER`), leading-zero preservation, round-trip re-encryption, odd-length `X` padding, small-`n` block adaptation, invalid primes/exponents/blocks |
| `tests/test_modular.py` | Euclidean GCD (zero/negative), LCM (zero-safe), Extended GCD Bézout identity check, modular inverse success/failure, linear congruence (unique, multiple, no solution, `0x ≡ 0`), Euler's totient (`1`, prime, RSA semiprimes, composite) |
| `tests/test_fast_modular.py` | `7¹²¹ mod 13 = 7` with full squaring-row verification, RSA-sized exponents, `exponent = 0`, `modulus = 1`, negative base, invalid inputs |

---

## 10. Results

All **41 automated unit tests passed in 0.16 seconds**. Key verified textbook outputs are summarized below:

| Test Case | Parameters | Input | Output | Verified |
| :--- | :--- | :--- | :--- | :---: |
| Caesar Encrypt | `k = 3` | `HELLO` | `KHOOR` | PASS |
| Affine Encrypt | `a = 5, b = 8` (`a⁻¹ = 21`) | `HELLO` | `RCLLA` | PASS |
| RSA Key Gen (Ex 1 & 2) | `p = 53, q = 61, e = 17` | — | `n = 3233, φ(n) = 3120, d = 2753` | PASS |
| RSA Encrypt (Ex 1) | `n = 3233, e = 17` | `UPLOAD` | `2545 2757 1211` | PASS |
| RSA Decrypt (Ex 2) | `n = 3233, d = 2753` | `3185 2038 2460 2550` | `SQUIRREL` | PASS |
| RSA Key Gen (Ex 3) | `p = 43, q = 59, e = 13` | — | `n = 2537, φ(n) = 2436, d = 937` | PASS |
| RSA Decrypt (Ex 3) | `n = 2537, d = 937` | `0667 1947 0671` | `SILVER` | PASS |
| Linear Congruence | `55x ≡ 34 (mod 89)` | `a=55, b=34, m=89` | `x ≡ 88 (mod 89)` | PASS |
| Fast Mod. Exp. | `7¹²¹ mod 13` | `a=7, b=121, m=13` | `7` (`1111001₂`) | PASS |

---

## 11. Limitations

1. **Not production-grade security:** Small educational primes (e.g., `53`, `61`) can be factored almost instantaneously on any computer. Production RSA requires 2048–4096-bit moduli.
2. **Deterministic textbook padding:** Encoding letters directly as `A=00 .. Z=25` leaks identical blocks for repeated letter pairs; real-world RSA uses randomized padding schemes such as OAEP.
3. **ASCII alphabet limitation:** Classical ciphers and RSA letter encoding operate on English ASCII letters `A–Z`. Non-letter characters are preserved in Caesar/Affine and ignored in RSA block encoding.
4. **Trial-division primality:** The `6k ± 1` primality test is exact and instantaneous for educational inputs (`≤ 100,000`), but production systems use probabilistic tests like Miller-Rabin for huge integers.
5. **Local execution only:** The application runs locally on the user's machine and is not hardened for public internet deployment.

---

## 12. Conclusion

**Cryptography Studio** successfully achieves its educational objective by turning core Discrete Mathematics algorithms into an interactive, visual, and rigorously tested Python application. Students can explore classical substitution ciphers, diagnose invalid keys visually, trace Euclidean and Extended Euclidean tables, visualize binary repeated squaring, and execute complete RSA key generation, encryption, decryption, and round-trip verification — all verified by 41 passing automated tests.

---

## 13. References

1. Rosen, K. H. (2019). *Discrete Mathematics and Its Applications* (8th ed.). McGraw-Hill Education. (Chapters 4: Number Theory and Cryptography).
2. Stallings, W. (2022). *Cryptography and Network Security: Principles and Practice* (8th ed.). Pearson.
3. Rivest, R. L., Shamir, A., & Adleman, L. (1978). "A Method for Obtaining Digital Signatures and Public-Key Cryptosystems." *Communications of the ACM*, 21(2), 120–126.
4. Python Software Foundation. *Python 3 Documentation — Built-in Functions (`pow`, `math.gcd`)*. https://docs.python.org/3/
5. Streamlit Documentation. *Build Data & Educational Apps in Python*. https://docs.streamlit.io/
