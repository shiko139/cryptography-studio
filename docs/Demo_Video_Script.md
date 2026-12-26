# Demo Video Recording Script — Cryptography Studio

**Total Target Duration:** 5 minutes 30 seconds – 6 minutes 45 seconds  
**Format:** Screen recording of the live Streamlit app (`streamlit run app.py`) with voiceover by all 5 team members.  
**Language:** English  
**App URL:** `http://localhost:8501`

---

## Pre-Recording Checklist
- Launch the app with: `.\.venv\Scripts\streamlit.exe run app.py`
- Browser zoom: `100%` (1920×1080 or 1440×810 recommended), full-screen browser window.
- Start on **🏠 Home Dashboard** with sidebar expanded.
- Keep audio clear and pace calm so the viewer can read each output.

---

## Scene 1 — Introduction
- **Speaker:** Shady Ehab El Sayed
- **Suggested Timing:** `0:00 – 0:55` (55 seconds)
- **Inputs to Type:** None (Home Dashboard overview)
- **Expected Output on Screen:** Hero banner, KPI cards (`6` modules, `3` RSA textbook examples, `5` modular tools, `5` team members), module cards, course examples reference table, and educational disclaimer box.
- **On-Screen Actions:**
  1. Start recording on **🏠 Home Dashboard**.
  2. Slowly scroll down to show the 6 module cards, the 4 mathematical pillars, the preloaded examples table, and the educational scope notice.
  3. Scroll back up and hover over the sidebar navigation menu.
- **Exact Spoken Narration:**
  > "Hello Dr. Ahmed, and welcome to our demonstration of **Cryptography Studio**, an interactive Discrete Mathematics educational application built by our team at the Faculty of Engineering, Fayoum University. The goal of this project is to connect the number theory concepts we study in Discrete Mathematics directly to working encryption algorithms — without hiding the math behind a black box. The app is built using Python, Streamlit, Plotly, and Pandas, and it runs completely locally with zero external databases or APIs. On the sidebar you can see our sections: Home Dashboard, Caesar Cipher, Affine Cipher, RSA Cryptosystem, Modular Arithmetic Toolkit, Fast Modular Exponentiation, Algorithm Comparison, and About the Team. Notice our educational disclaimer at the bottom: this studio uses small textbook parameters to make every calculation transparent, not for real-world security. Now, Mohamed will demonstrate classical cryptography."
- **Transition:** Click **🔤 Caesar Cipher** in the sidebar and hand over to **Mohamed Yasser Taha**.

---

## Scene 2 — Classical Cryptography (Caesar & Affine)
- **Speaker:** Mohamed Yasser Taha
- **Suggested Timing:** `0:55 – 2:05` (70 seconds)
- **Inputs to Type:**
  - Caesar: Click **📥 Sample: HELLO (k=3)** → then click **🔓 Sample: Decrypt KHOOR**
  - Affine: Click **📥 Valid Sample (a=5, b=8)** → then click **⚠️ Test Invalid Key (a=4, b=8)**
- **Expected Outputs on Screen:**
  - Caesar Encrypt: `HELLO` (`k=3`) → `KHOOR`
  - Caesar Decrypt: `KHOOR` (`k=3`) → `HELLO`
  - Affine Encrypt: `HELLO` (`a=5, b=8`) → `RCLLA`, modular inverse `a⁻¹ = 21`
  - Affine Invalid Key: Error message explaining `gcd(4, 26) = 2 ≠ 1` + red collision scatter plot
- **On-Screen Actions:**
  1. On **Caesar Cipher**, show `HELLO` with shift `3` producing `KHOOR`. Scroll briefly to show the character-by-character transformation table and alphabet-shift chart.
  2. Click **🔓 Sample: Decrypt KHOOR** to show it decrypts back to `HELLO`.
  3. Click **✖️ Affine Cipher** in the sidebar.
  4. Show `HELLO` with `a = 5, b = 8` → `RCLLA`, noting `a⁻¹ = 21`. Expand **Modular Inverse Calculation** briefly to show the Extended Euclidean steps.
  5. Click **⚠️ Test Invalid Key (a=4, b=8)** to show the educational error banner and red collision plot.
- **Exact Spoken Narration:**
  > "Thank you, Shady. Starting with the **Caesar Cipher**, each letter maps to a number from 0 to 25. When we encrypt `HELLO` with shift `k = 3`, the formula `C = (P + 3) mod 26` gives us `KHOOR`. Below, we can inspect every single character transformation and view the interactive alphabet-shift chart. Switching to Decrypt with `KHOOR` and shift `3` immediately brings back `HELLO`. Next, let's open the **Affine Cipher**, which uses `C = (aP + b) mod 26`. With `a = 5` and `b = 8`, `HELLO` encrypts to `RCLLA`. Because `gcd(5, 26) = 1`, the Extended Euclidean Algorithm finds the modular inverse `a⁻¹ = 21`, allowing unique decryption. But watch what happens when I click **Test Invalid Key** with `a = 4`: since `gcd(4, 26) = 2 ≠ 1`, `4` has no modular inverse modulo 26. The red dots on the chart show multiple plaintext letters colliding onto the same ciphertext letter, proving why unique decryption is impossible. Next, Ammar will show our Modular Arithmetic Toolkit and Fast Modular Exponentiation."
- **Transition:** Click **🧮 Modular Arithmetic Toolkit** in the sidebar and hand over to **Ammar Mostafa**.

---

## Scene 3 — Mathematical Toolkit & Fast Modular Exponentiation
- **Speaker:** Ammar Mostafa
- **Suggested Timing:** `2:05 – 3:15` (70 seconds)
- **Inputs to Type / Buttons to Click:**
  - Tab **A. GCD (Euclidean)**: Default `(252, 198)`
  - Tab **C. Modular Inverse**: Default `(17, 3120)`
  - Tab **D. Linear Congruence**: Click **📥 Sample: 55x ≡ 34 (mod 89)**
  - Page **⚡ Fast Modular Exponentiation**: Click **📥 Sample: 7¹²¹ mod 13**
- **Expected Outputs on Screen:**
  - GCD: `gcd(252, 198) = 18` with 4 Euclidean division steps
  - Modular Inverse: `17⁻¹ mod 3120 = 2753` (`17 × 2753 = 46801 ≡ 1 mod 3120`)
  - Linear Congruence: `x ≡ 88 (mod 89)`
  - Fast Modular Exponentiation: `7¹²¹ mod 13 = 7`, binary `1111001`, decomposition `64 + 32 + 16 + 8 + 1`, squaring table, multiplication steps, and residue chart
- **On-Screen Actions:**
  1. Show **A. GCD (Euclidean)** with `252` and `198` → result `18` and division table.
  2. Click **C. Modular Inverse** tab showing `17` mod `3120` → `2753` (noting this is the exact RSA private exponent `d` we will use next!).
  3. Click **D. Linear Congruence** tab showing `55x ≡ 34 (mod 89)` → `x ≡ 88 (mod 89)`.
  4. Navigate to **⚡ Fast Modular Exponentiation** and show `7¹²¹ mod 13 = 7`. Scroll slowly over the binary decomposition, repeated squaring table, multiplication steps, and bar chart.
- **Exact Spoken Narration:**
  > "Thanks, Mohamed. Before looking at RSA, here is the **Modular Arithmetic Toolkit** that powers it. In the GCD tab, `gcd(252, 198)` gives `18`, showing every Euclidean division step cleanly. In the Modular Inverse tab, we find `17⁻¹ mod 3120 = 2753` using the Extended Euclidean Algorithm — notice that exact number `2753` is the RSA private key exponent Ahmed will use in a moment. In the Linear Congruence tab, solving `55x ≡ 34 (mod 89)` gives the unique solution `x ≡ 88 (mod 89)`, and the solver also supports multiple-solution and no-solution cases. Finally, let's open **Fast Modular Exponentiation** and compute `7¹²¹ mod 13`. Instead of calculating a massive 103-digit power, the app converts `121` into binary `1111001`, which equals `64 + 32 + 16 + 8 + 1`. It squares modulo `13` only 7 times, selects the green bars where the binary bit is `1`, multiplies them modulo `13`, and gives the verified result **`7`**. This logarithmic efficiency is what makes RSA practical. Now Ahmed will demonstrate the RSA Cryptosystem."
- **Transition:** Click **🔑 RSA Cryptosystem** in the sidebar and hand over to **Ahmed Hossam El Din**.

---

## Scene 4 — RSA Cryptosystem
- **Speaker:** Ahmed Hossam El Din
- **Suggested Timing:** `3:15 – 5:05` (110 seconds)
- **Inputs to Type / Buttons to Click:**
  - Click **📥 Ex 1: Encrypt UPLOAD** (`p=53, q=61, e=17`, plaintext `UPLOAD`)
  - Click **🔓 Ex 2: Decrypt SQUIRREL** and open tab **🔓 Decrypt Ciphertext Blocks** (`3185 2038 2460 2550`)
  - (Optional quick click) **🔓 Ex 3: Decrypt SILVER** (`p=43, q=59, e=13`, `0667 1947 0671`)
- **Expected Outputs on Screen:**
  - Key Generation: `n = 3233`, `φ(n) = 3120`, `e = 17`, `d = 2753`, Public Key `(3233, 17)`, Private Key `(3233, 2753)`
  - Encrypt `UPLOAD`: `2545 2757 1211` (blocks `2015`, `1114`, `0003`)
  - Decrypt `3185 2038 2460 2550`: `SQUIRREL` (blocks `1816`, `2008`, `1717`, `0411`) + green Round-Trip Verification PASS banner
  - Ex 3 (if shown): `n = 2537`, `φ(n) = 2436`, `d = 937`, `0667 1947 0671` → `SILVER`
- **On-Screen Actions:**
  1. Click **📥 Ex 1: Encrypt UPLOAD**. Pause on the 6 KPI cards (`p=53, q=61, n=3233, φ(n)=3120, e=17, d=2753`) and Public/Private key banners.
  2. Scroll to **Encrypt Plaintext** tab showing `UPLOAD` → `2015, 1114, 0003` → **`2545 2757 1211`**. Expand **Step-by-Step Repeated Squaring (Encryption)** for a second so viewers see real squaring tables.
  3. Scroll back up, click **🔓 Ex 2: Decrypt SQUIRREL**, then switch to the **🔓 Decrypt Ciphertext Blocks** tab.
  4. Show **`SQUIRREL`**, the decoded blocks (`1816→SQ, 2008→UI, 1717→RR, 0411→EL`), and highlight the green **Round-trip verification PASSED** box re-encrypting `SQUIRREL` back to `3185 2038 2460 2550`.
  5. Briefly click **🔓 Ex 3: Decrypt SILVER** to show `d = 937` and `0667 1947 0671 → SILVER` preserving leading zeros (`0417 → ER`).
- **Exact Spoken Narration:**
  > "Thank you, Ammar. Here is the **RSA Cryptosystem** module. I'll load Course Example 1 by clicking **Ex 1: Encrypt UPLOAD**. With primes `p = 53` and `q = 61`, the app computes `n = 3233` and `φ(n) = 3120`. With public exponent `e = 17`, the Extended Euclidean Algorithm produces the private exponent `d = 2753`. So our public key is `(3233, 17)` and our private key is `(3233, 2753)`. Because `n = 3233` is greater than `2525`, the app uses textbook 4-digit blocks with `A = 00` through `Z = 25`. In the Encrypt tab, `UPLOAD` splits into `UP (2015)`, `LO (1114)`, and `AD (0003)` — notice how the leading zeros are preserved. Applying `C = M¹⁷ mod 3233` gives **`2545 2757 1211`**, and expanding the panel reveals the exact repeated-squaring steps for every block. Now let's load **Ex 2: Decrypt SQUIRREL** and switch to the Decrypt tab. Using `d = 2753`, the ciphertext `3185 2038 2460 2550` decrypts to `1816, 2008, 1717, 0411`, which decodes directly to **`SQUIRREL`**. Right below, our round-trip verification automatically re-encrypts `SQUIRREL` with the public key and confirms it reproduces `3185 2038 2460 2550` identically. Finally, clicking **Ex 3: Decrypt SILVER** with `p = 43, q = 59, e = 13` computes `d = 937` and decrypts `0667 1947 0671` to **`SILVER`**. Now Eyad will show our comparison, validation, and testing results."
- **Transition:** Click **📊 Algorithm Comparison** in the sidebar and hand over to **Eyad Akram**.

---

## Scene 5 — Comparison, Testing & Conclusion
- **Speaker:** Eyad Akram
- **Suggested Timing:** `5:05 – 6:00` (55 seconds)
- **Inputs to Type / Buttons to Click:**
  - Open **📊 Algorithm Comparison**
  - (Optional quick terminal overlay or slide card showing `41 passed in 0.16s`)
  - Open **👥 About the Project / Team** for the closing shot
- **Expected Outputs on Screen:**
  - Comparison table covering Caesar, Affine, and RSA + log-scale key-space chart
  - Automated `pytest -v` result: `41 passed in 0.16s`
  - Team credits page with all 5 names and Fayoum University info
- **On-Screen Actions:**
  1. Show the comparison table and logarithmic scale chart on **Algorithm Comparison**.
  2. Briefly cut to a terminal window running `.\.venv\Scripts\pytest.exe -v` (or display the saved test output screenshot/card showing `41 passed in 0.16s`).
  3. Switch back to the browser on **👥 About the Project / Team** showing all five team member names to close the video cleanly.
- **Exact Spoken Narration:**
  > "Thank you, Ahmed. On the **Algorithm Comparison** page, we compare Caesar, Affine, and RSA side by side — showing how classical symmetric ciphers differ from asymmetric public-key cryptography in key types, formulas, complexity, and real-world security. Notice the key-space chart on a logarithmic scale: Caesar has 26 keys, Affine has 312, our educational RSA modulus is `3233`, while real-world 2048-bit RSA uses numbers around `10⁶¹⁶`. To ensure complete mathematical accuracy, we built an automated `pytest` test suite covering valid encryption and decryption, all three RSA textbook examples, leading-zero preservation, invalid Affine and RSA keys, zero and negative edge cases, and round-trip checks — and all **41 tests passed in 0.16 seconds**. Overall, Cryptography Studio makes Discrete Mathematics interactive, visual, and easy to verify. Thank you very much, Dr. Ahmed, and thank you for watching!"
- **Ending:** Hold for 2–3 seconds on the Team Credits page, then stop recording.
