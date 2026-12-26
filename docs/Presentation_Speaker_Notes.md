# Presentation Speaker Notes — Cryptography Studio

**Total Duration:** ~10–11 minutes (15 slides, 5 team members)  
**Style:** Natural, clear spoken English suitable for Egyptian Computer & Communication Engineering students.  
**Instructor:** Dr. Ahmed Ragab | **Course:** Discrete Mathematics | **University:** Fayoum University

---

## Member 1 — Shady Ehab El Sayed (Slides 1–3 · ~2 minutes)

### Slide 1 — Title Slide
- **Opening:** "Good morning, Dr. Ahmed, and hello everyone. We are a team of five students from the Department of Computer and Communication Engineering at Fayoum University, and today we are presenting our Discrete Mathematics project: **Cryptography Studio**."
- **Main Explanation:** Introduce the full team clearly — Shady Ehab El Sayed, Mohamed Yasser Taha, Ammar Mostafa, Ahmed Hossam El Din, and Eyad Akram — and state that the project connects core Discrete Mathematics topics directly with interactive cryptography.
- **Mathematical Concept to Mention:** Cryptography turns abstract number theory into practical tools for securing information.
- **Application Feature to Mention:** Our project is a working local web application built with Python and Streamlit, not just static slides.
- **Transition to Next Slide:** "Let's start by understanding the problem we wanted to solve and why we built this studio."

### Slide 2 — Problem Statement
- **Opening:** "When students study cryptography in Discrete Mathematics, the formulas often stay on paper, and doing multi-step calculations by hand makes it easy to lose track of the big picture."
- **Main Explanation:** Explain three goals: first, make encryption and decryption interactive; second, show every intermediate mathematical step clearly; and third, compare classical ciphers with modern public-key cryptography like RSA.
- **Mathematical Concept to Mention:** Modular arithmetic, coprimality, modular inverses, Euler's totient function, and fast modular exponentiation.
- **Application Feature to Mention:** Highlight that our app is strictly educational — we distinguish textbook RSA clearly from real-world production security.
- **Transition to Next Slide:** "Now let's look at how we structured the system and the technologies behind it."

### Slide 3 — System Overview
- **Opening:** "We designed Cryptography Studio as a clean, modular Python application that runs 100% locally with a single command: `streamlit run app.py`."
- **Main Explanation:** Walk through the three layers shown on the architecture diagram: the Streamlit UI layer with eight navigation sections, the five mathematical engine modules in `modules/`, and the shared validation and formatting utilities in `utils/`. Mention that we avoided databases, cloud services, or paid APIs to keep the project focused, fast, and easy to understand.
- **Mathematical Concept to Mention:** Separating validation from computation ensures invalid keys are caught with mathematical explanations before calculations run.
- **Application Feature to Mention:** Mention the Home Dashboard, preloaded course examples table, Plotly visualizations, and copy-friendly output boxes.
- **Transition to Next Member:** "Next, my teammate **Mohamed Yasser Taha** will take us through classical cryptography — the Caesar and Affine ciphers."

---

## Member 2 — Mohamed Yasser Taha (Slides 4–6 · ~2 minutes)

### Slide 4 — Caesar Cipher
- **Opening:** "Thank you, Shady. I will start with the simplest classical cipher in our application: the **Caesar Cipher**."
- **Main Explanation:** Explain how each letter is converted to a number from `0` to `25` (`A = 0` through `Z = 25`). Encryption shifts forward using `C = (P + k) mod 26`, and decryption shifts backward using `P = (C - k) mod 26`. Walk through the `HELLO` with `k = 3` example: `H(7)→K(10)`, `E(4)→H(7)`, `L(11)→O(14)`, `O(14)→R(17)`, giving `KHOOR`.
- **Mathematical Concept to Mention:** Modulo 26 arithmetic wraps the alphabet around into a circle, so `X`, `Y`, and `Z` wrap smoothly back to `A`, `B`, and `C`.
- **Application Feature to Mention:** Our app preserves letter case, spaces, and punctuation, displays a complete character-by-character table, and plots an interactive alphabet-shift chart.
- **Transition to Next Slide:** "Now let's see what happens when we add multiplication to the formula in the Affine Cipher."

### Slide 5 — Affine Cipher
- **Opening:** "The **Affine Cipher** generalizes Caesar by multiplying first and then adding: `C = (aP + b) mod 26`."
- **Main Explanation:** Point out that Caesar is simply the special case where `a = 1`. To decrypt using `P = a⁻¹(C - b) mod 26`, we must find the modular inverse of `a` modulo 26. Explain the crucial condition: `gcd(a, 26) = 1`. Using our example `a = 5, b = 8`, `gcd(5, 26) = 1`, and the Extended Euclidean Algorithm gives `5⁻¹ ≡ 21 (mod 26)` because `5 × 21 = 105 ≡ 1 (mod 26)`. Encrypting `HELLO` gives `RCLLA`.
- **Mathematical Concept to Mention:** Because `φ(26) = 12`, there are only 12 valid values of `a`, giving `12 × 26 = 312` total Affine keys.
- **Application Feature to Mention:** If a user enters an invalid key such as `a = 4`, our app explains why unique decryption fails and plots a red collision chart showing multiple letters mapping to the same ciphertext.
- **Transition to Next Slide:** "Let's look at both classical ciphers running live inside our application."

### Slide 6 — Classical Cipher Demonstration
- **Opening:** "Here are real screenshots from our running Cryptography Studio showing both the Caesar Cipher and Affine Cipher modules."
- **Main Explanation:** Point to the left screenshot (`HELLO → KHOOR`, `k = 3`) and the right screenshot (`HELLO → RCLLA`, `a = 5, b = 8, a⁻¹ = 21`). Summarize the comparison table below: both are symmetric substitution ciphers, easy to break by brute force or frequency analysis, and great for teaching modular arithmetic — not real-world secrecy.
- **Mathematical Concept to Mention:** A valid cipher mapping must be a one-to-one bijection modulo 26 so decryption is unambiguous.
- **Application Feature to Mention:** Expandable step-by-step tables and instant sample/reset buttons make classroom demos effortless.
- **Transition to Next Member:** "To understand both Affine decryption and RSA, we need the number theory foundation. **Ammar Mostafa** will explain that next."

---

## Member 3 — Ammar Mostafa (Slides 7–9 · ~2 minutes)

### Slide 7 — Modular Arithmetic
- **Opening:** "Thank you, Mohamed. Everything in modern and classical cryptography rests on **modular arithmetic**."
- **Main Explanation:** Define congruence simply: `a ≡ b (mod m)` means `m` divides `(a - b)`, so `a` and `b` leave the same remainder when divided by `m`. Explain why this matters in cryptography: numbers stay bounded, operations wrap predictably, and inverse operations allow us to recover plaintext cleanly. Briefly mention **Euler's Totient Function** `φ(n)`, which counts integers from `1` to `n` coprime to `n`.
- **Mathematical Concept to Mention:** For two distinct primes `p` and `q`, `φ(p × q) = (p - 1)(q - 1)`, which is the heart of RSA key generation.
- **Application Feature to Mention:** Our Modular Arithmetic Toolkit includes five tabs: GCD, LCM, Modular Inverse, Linear Congruence Solver, and Euler's Totient calculator.
- **Transition to Next Slide:** "Next, let's look at the two algorithms that let us compute GCDs and modular inverses systematically."

### Slide 8 — Euclidean and Extended Euclidean Algorithms
- **Opening:** "The **Euclidean Algorithm** computes `gcd(a, b)` using repeated division with remainder until the remainder hits zero."
- **Main Explanation:** Walk through the worked example `gcd(252, 198)`: `252 = 198×1 + 54`, `198 = 54×3 + 36`, `54 = 36×1 + 18`, `36 = 18×2 + 0`, so the GCD is `18`. Then explain the **Extended Euclidean Algorithm**, which tracks coefficients `s` and `t` to satisfy Bézout's identity `ax + by = gcd(a, b)`. When `gcd(a, m) = 1`, `x mod m` is the exact modular inverse `a⁻¹ mod m`. Mention the linear congruence example `55x ≡ 34 (mod 89)`, which yields `x ≡ 88 (mod 89)`.
- **Mathematical Concept to Mention:** The linear congruence `ax ≡ b (mod m)` has a solution if and only if `gcd(a, m)` divides `b`, with exactly `gcd(a, m)` incongruent solutions modulo `m`.
- **Application Feature to Mention:** Our toolkit displays the full division table, Bézout equation, and verification check, and even handles zero, negative numbers, multiple solutions, and no-solution cases.
- **Transition to Next Slide:** "Now, what happens when we have to compute a huge power like `7¹²¹ mod 13` or RSA exponents? That's where fast modular exponentiation comes in."

### Slide 9 — Fast Modular Exponentiation
- **Opening:** "Computing `7¹²¹` directly produces a 103-digit number before you even take the remainder — and in RSA, the numbers are far larger. **Fast Modular Exponentiation** solves this using binary repeated squaring."
- **Main Explanation:** Walk through `7¹²¹ mod 13`. First write `121` in binary: `1111001₂ = 64 + 32 + 16 + 8 + 1`. Then repeatedly square modulo `13`: `7¹≡7`, `7²≡10`, `7⁴≡9`, `7⁸≡3`, `7¹⁶≡9`, `7³²≡3`, `7⁶⁴≡9`. Multiply only the powers whose binary bit is `1`: `7 × 3 × 9 × 3 × 9 ≡ 7 (mod 13)`.
- **Mathematical Concept to Mention:** Complexity drops from `O(b)` multiplications down to `O(log₂ b)` squarings and multiplications while keeping every intermediate value smaller than `m²`.
- **Application Feature to Mention:** Our Fast Modular Exponentiation module shows the exact binary decomposition, squaring table, multiplication steps, and a color-coded residue bar chart.
- **Transition to Next Member:** "Now that we have the math engine ready, **Ahmed Hossam El Din** will present the centerpiece of our project: the **RSA Cryptosystem**."

---

## Member 4 — Ahmed Hossam El Din (Slides 10–12 · ~2–3 minutes)

### Slide 10 — Introduction to RSA
- **Opening:** "Thank you, Ammar. Unlike Caesar and Affine, which use a single shared secret key, **RSA** is an asymmetric **public-key cryptosystem**."
- **Main Explanation:** Walk step by step through the key-generation flowchart on the slide:
  1. Choose two distinct prime numbers `p` and `q` (for example `p = 53, q = 61`).
  2. Compute the modulus `n = p × q = 3233`.
  3. Compute Euler's totient `φ(n) = (p - 1)(q - 1) = 52 × 60 = 3120`.
  4. Choose a public exponent `e` satisfying `1 < e < φ(n)` and `gcd(e, φ(n)) = 1` (here `e = 17`).
  5. Compute the private exponent `d` such that `e × d ≡ 1 (mod φ(n))` using the Extended Euclidean Algorithm (here `d = 2753`).
  Anyone can see the public key `(3233, 17)` to encrypt, while only the receiver holds the private key `(3233, 2753)` to decrypt.
- **Mathematical Concept to Mention:** RSA relies on the asymmetry between easy multiplication (`p × q`) and hard factoring of huge moduli `n`.
- **Application Feature to Mention:** Our RSA module validates every parameter (`p` prime, `q` prime, `p ≠ q`, `e` coprime to `φ(n)`) and automatically adapts block size if a user chooses smaller primes.
- **Transition to Next Slide:** "Let's see how a real text message is encoded and encrypted using these keys."

### Slide 11 — RSA Encryption
- **Opening:** "To encrypt text with textbook RSA, we map each letter to two digits from `A = 00` to `Z = 25`, group pairs of letters into 4-digit blocks `M < n`, and apply `C = Mᵉ mod n`."
- **Main Explanation:** Walk through Course Example 1 — encrypting **`UPLOAD`** with `n = 3233, e = 17`:
  - `UP` → `2015` → `2015¹⁷ mod 3233 = 2545`
  - `LO` → `1114` → `1114¹⁷ mod 3233 = 2757`
  - `AD` → `0003` (note the preserved leading zeros!) → `3¹⁷ mod 3233 = 1211`
  Result: **`2545 2757 1211`**.
- **Mathematical Concept to Mention:** Every plaintext block must satisfy `M < n`; since `ZZ = 2525` and `n = 3233 > 2525`, 4-digit blocks fit safely.
- **Application Feature to Mention:** Point to the real screenshot showing the exact blocks, copyable output, and expandable repeated-squaring steps for every single block.
- **Transition to Next Slide:** "Now let's reverse the process and decrypt ciphertext blocks back to readable English."

### Slide 12 — RSA Decryption
- **Opening:** "Decryption uses the exact same formula structure, except with our secret private exponent `d`: `M = Cᵈ mod n`."
- **Main Explanation:** Walk through Course Example 2 — decrypting **`3185 2038 2460 2550`** using `p = 53, q = 61, e = 17`, so `d = 2753`:
  - `3185²⁷⁵³ mod 3233 = 1816` → `SQ`
  - `2038²⁷⁵³ mod 3233 = 2008` → `UI`
  - `2460²⁷⁵³ mod 3233 = 1717` → `RR`
  - `2550²⁷⁵³ mod 3233 = 0411` → `EL`
  Putting them together recovers **`SQUIRREL`**. Briefly note that we also verified Course Example 3 (`p=43, q=59, e=13, d=937`, `0667 1947 0671 → SILVER`) where leading zeros (`0417 → ER`) are preserved accurately.
- **Mathematical Concept to Mention:** Because `e·d ≡ 1 (mod φ(n))`, Euler's theorem ensures `Cᵈ ≡ (Mᵉ)ᵈ ≡ M (mod n)` for all valid blocks.
- **Application Feature to Mention:** Highlight the built-in **round-trip verification**, which re-encrypts `SQUIRREL` with `(3233, 17)` and confirms it reproduces `3185 2038 2460 2550` identically.
- **Transition to Next Member:** "To wrap up, **Eyad Akram** will show our implementation, automated test results, and conclusions."

---

## Member 5 — Eyad Akram (Slides 13–15 · ~2 minutes)

### Slide 13 — Software Implementation
- **Opening:** "Thank you, Ahmed. Here you can see our live user interface built with Python 3, Streamlit, Plotly, and Pandas."
- **Main Explanation:** Point to the two real application screenshots: the Home Dashboard on the left and the Fast Modular Exponentiation module on the right. Explain our UI/UX choices: a dark Cybersecurity/Mathematics Lab palette (`#0B1020`, `#151D32`, cyan `#38BDF8`, violet `#8B5CF6`, green `#22C55E`), clear navigation across 8 sections, interactive Plotly charts, copyable code boxes, and sample/reset buttons on every calculator.
- **Mathematical Concept to Mention:** Every intermediate table row is computed directly from our Python functions — nothing is hard-coded or fabricated.
- **Application Feature to Mention:** Emphasize that Python's built-in `pow(a, b, m)` cross-checks our educational repeated-squaring algorithm on every calculation.
- **Transition to Next Slide:** "Of course, a mathematical app is only trustworthy if it is properly tested. Let's look at our test results."

### Slide 14 — Testing and Results
- **Opening:** "We wrote an automated `pytest` suite covering all five core modules and edge cases, and all **41 tests passed in 0.16 seconds**."
- **Main Explanation:** Highlight key tested categories: Caesar & Affine encryption/decryption and case/punctuation preservation, rejection of all 15 invalid Affine `a` keys in `0..26`, all 3 RSA textbook examples (`UPLOAD`, `SQUIRREL`, `SILVER`), leading-zero preservation, odd-length padding, small-modulus block adaptation, invalid RSA primes/exponents, zero and negative GCD/LCM cases, all linear congruence cases, and exact agreement between repeated squaring and Python's `pow()`.
- **Mathematical Concept to Mention:** Automated unit tests confirm mathematical invariants like Bézout's identity `ax + by = gcd(a, b)` and `e·d ≡ 1 (mod φ(n))`.
- **Application Feature to Mention:** Note that running `pytest -v` in the project directory reproduces all 41 checks instantly.
- **Transition to Next Slide:** "Let's conclude with what we learned and how this project could be extended in the future."

### Slide 15 — Conclusion and Future Improvements
- **Opening:** "To conclude, **Cryptography Studio** brings Discrete Mathematics to life by linking theory, step-by-step computation, and visual explanation in one accessible tool."
- **Main Explanation:** Summarize the educational value: students can experiment freely, catch invalid keys with clear feedback, and verify textbook problems immediately. List realistic future improvements: Diffie-Hellman key exchange, frequency-analysis breaker for classical ciphers, Miller-Rabin primality testing for larger primes, PDF/CSV step export, and optional Arabic/English bilingual UI. Remind the audience once more that textbook RSA is strictly for learning, not production security.
- **Closing:** "Thank you very much, Dr. Ahmed, and thank you everyone for listening. We are happy to take your questions."
