"""Capture crisp screenshots of all key Cryptography Studio pages."""

from __future__ import annotations

import subprocess
import sys
import time
import urllib.request
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = Path(__file__).resolve().parent / "screenshots"
CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
STREAMLIT_EXE = ROOT / ".venv" / "Scripts" / "streamlit.exe"
PORT = 8503
URL = f"http://localhost:{PORT}"


def wait_for_server(timeout_sec: float = 40.0) -> None:
    deadline = time.time() + timeout_sec
    health_url = f"{URL}/_stcore/health"
    while time.time() < deadline:
        try:
            with urllib.request.urlopen(health_url, timeout=2) as resp:
                if resp.status == 200:
                    return
        except Exception:
            time.sleep(0.4)
    raise RuntimeError(f"Streamlit server did not become ready at {health_url}")


def wait_ready(page, extra_ms: int = 1600) -> None:
    page.wait_for_timeout(800)
    page.wait_for_timeout(extra_ms)


def click_nav(page, label_substring: str) -> None:
    sidebar = page.locator('section[data-testid="stSidebar"]')
    sidebar.get_by_text(label_substring, exact=False).first.click()
    wait_ready(page, 2200)


def scroll_main(page, y: int) -> None:
    page.evaluate(
        """(y) => {
            const el = document.querySelector('[data-testid="stMain"]');
            if (el) el.scrollTo(0, y);
            window.scrollTo(0, y);
        }""",
        y,
    )
    page.wait_for_timeout(700)


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    proc = subprocess.Popen(
        [
            str(STREAMLIT_EXE),
            "run",
            str(ROOT / "app.py"),
            "--server.headless",
            "true",
            "--server.port",
            str(PORT),
            "--browser.gatherUsageStats",
            "false",
        ],
        cwd=str(ROOT),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    try:
        wait_for_server()
        print("Server ready!")

        with sync_playwright() as p:
            browser = p.chromium.launch(
                executable_path=CHROME_PATH,
                headless=True,
                args=["--no-sandbox", "--disable-dev-shm-usage"],
            )
            page = browser.new_page(
                viewport={"width": 1440, "height": 810},
                device_scale_factor=1.5,
            )
            page.on("pageerror", lambda e: print("PAGEERROR:", e))
            page.on(
                "console",
                lambda m: print("CONSOLE:", m.type, m.text[:250]) if m.type in ("error",) else None,
            )
            page.goto(URL, wait_until="load", timeout=30000)
            wait_ready(page, 2500)

            # 1. Home
            page.screenshot(path=str(OUT_DIR / "01_home_dashboard.png"))
            print("Saved 01_home_dashboard.png")

            # 2. Caesar
            click_nav(page, "Caesar Cipher")
            page.screenshot(path=str(OUT_DIR / "02_caesar_cipher.png"))
            print("Saved 02_caesar_cipher.png")

            # 3. Affine
            click_nav(page, "Affine Cipher")
            scroll_main(page, 190)
            page.screenshot(path=str(OUT_DIR / "03_affine_cipher.png"))
            print("Saved 03_affine_cipher.png")

            # 4. Modular Toolkit - Linear Congruence
            click_nav(page, "Modular Arithmetic Toolkit")
            scroll_main(page, 0)
            page.get_by_text("D. Linear Congruence", exact=False).first.click()
            wait_ready(page, 1600)
            page.screenshot(path=str(OUT_DIR / "04_modular_toolkit.png"))
            print("Saved 04_modular_toolkit.png")

            # 5. Fast Modular Exponentiation
            click_nav(page, "Fast Modular Exponentiation")
            wait_ready(page, 2200)
            scroll_main(page, 480)
            wait_ready(page, 1000)
            page.screenshot(path=str(OUT_DIR / "05_fast_modular.png"))
            print("Saved 05_fast_modular.png")

            # 6. RSA Encrypt UPLOAD
            click_nav(page, "RSA Cryptosystem")
            scroll_main(page, 0)
            wait_ready(page, 1500)
            # Scroll down smoothly to Step B so we see Encrypt UPLOAD + block table
            tabs_count = page.locator('[role="tab"]').count()
            print("RSA tabs count:", tabs_count)
            for i in range(tabs_count):
                print("  TAB", i, repr(page.locator('[role="tab"]').nth(i).inner_text()))
            # Wait longer if tabs haven't streamed in yet
            if tabs_count == 0:
                page.wait_for_timeout(4000)
                print("RSA tabs count after wait:", page.locator('[role="tab"]').count())
                print("RSA main text tail:", page.locator('[data-testid="stMain"]').inner_text()[-600:])
            scroll_main(page, 900)
            wait_ready(page, 1000)
            page.screenshot(path=str(OUT_DIR / "06_rsa_encrypt.png"))
            print("Saved 06_rsa_encrypt.png")

            # 7. RSA Decrypt SQUIRREL
            if page.locator('[role="tab"]').count() >= 2:
                page.locator('[role="tab"]').nth(1).scroll_into_view_if_needed()
                page.locator('[role="tab"]').nth(1).click()
                wait_ready(page, 2000)
                scroll_main(page, 900)
                wait_ready(page, 800)
                page.screenshot(path=str(OUT_DIR / "07_rsa_decrypt.png"))
                print("Saved 07_rsa_decrypt.png")

            # 8. Comparison
            click_nav(page, "Algorithm Comparison")
            scroll_main(page, 0)
            wait_ready(page, 2200)
            page.screenshot(path=str(OUT_DIR / "08_comparison.png"))
            print("Saved 08_comparison.png")

            browser.close()
    finally:
        proc.terminate()
        try:
            _, err = proc.communicate(timeout=8)
            if err.strip():
                print("STDERR:", err[-1500:])
        except Exception:
            proc.kill()
        print("Done.")


if __name__ == "__main__":
    sys.exit(main() or 0)
