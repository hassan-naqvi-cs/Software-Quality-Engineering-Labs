"""
SQE Lab 05 - Task 2: Implicit Wait vs Explicit Wait Timing
Name: S.M. Hassan Naqvi | Roll No: CSC-23F-165 | Section: CS7C

Compare implicit wait and explicit wait by timing how long each takes to
locate an element. Each wait type runs in its own browser session so the
two kinds of wait are never mixed.
"""
import os
import sys
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException, TimeoutException

# ---------- output folders: Lab-05/Output/screenshots and Lab-05/Output/results ----------
BASE = os.path.dirname(os.path.abspath(__file__))
OUTPUT = os.path.join(BASE, "..", "..", "Output")
SHOT_DIR = os.path.join(OUTPUT, "screenshots")
RESULT = os.path.join(OUTPUT, "results", "task-02-output.txt")
os.makedirs(SHOT_DIR, exist_ok=True)
os.makedirs(os.path.dirname(RESULT), exist_ok=True)


def shot_path(name):
    """Full path of a screenshot inside Output/screenshots."""
    return os.path.abspath(os.path.join(SHOT_DIR, name))


class Tee:
    """Print to the console and save the same text to a results file."""
    def __init__(self, path):
        self.file = open(path, "w", encoding="utf-8")
        self.console = sys.stdout

    def write(self, text):
        self.console.write(text)
        self.file.write(text)

    def flush(self):
        self.console.flush()
        self.file.flush()


sys.stdout = Tee(RESULT)


def remove_ads(driver):
    """DemoQA ads/footer can cover elements (click intercepted), so remove them."""
    driver.execute_script("""
        ['fixedban', 'adplus-anchor'].forEach(id => {
            const e = document.getElementById(id); if (e) e.remove();
        });
        document.querySelectorAll('footer, iframe').forEach(e => e.remove());
    """)


def scroll_to(driver, element):
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
    time.sleep(0.3)

URL = "https://demoqa.com/dynamic-properties"
TIMEOUT = 10


def implicit_run(locator_id, timeout=TIMEOUT, screenshot=None):
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.implicitly_wait(timeout)               # global implicit wait
    try:
        driver.get(URL)
        start = time.perf_counter()
        try:
            driver.find_element(By.ID, locator_id)
            outcome = "found"
        except NoSuchElementException:
            outcome = "NoSuchElementException"
        elapsed = time.perf_counter() - start
        if screenshot:
            remove_ads(driver)
            driver.save_screenshot(shot_path(screenshot))
        return elapsed, outcome
    finally:
        driver.quit()


def explicit_run(locator_id, timeout=TIMEOUT, screenshot=None):
    driver = webdriver.Chrome()                   # no implicit wait here
    driver.maximize_window()
    try:
        driver.get(URL)
        start = time.perf_counter()
        try:
            WebDriverWait(driver, timeout).until(
                EC.visibility_of_element_located((By.ID, locator_id)))
            outcome = "found (visible)"
        except TimeoutException:
            outcome = "TimeoutException"
        elapsed = time.perf_counter() - start
        if screenshot:
            remove_ads(driver)
            driver.save_screenshot(shot_path(screenshot))
        return elapsed, outcome
    finally:
        driver.quit()


print("=== Lab 05 - Task 2: Implicit Wait vs Explicit Wait ===")
print("URL:", URL, "| timeout =", TIMEOUT, "s\n")

cases = [
    ("A", "Element appears after ~5 s", "visibleAfter", TIMEOUT),
    ("B", "Element already on page",    "enableAfter", TIMEOUT),
    ("C", "Element never appears",      "doesNotExist123", 5),
]

rows = []
for code, label, locator, timeout in cases:
    shot_i = "task-02-implicit.png" if code == "A" else None
    shot_e = "task-02-explicit.png" if code == "A" else None
    t_imp, o_imp = implicit_run(locator, timeout, shot_i)
    t_exp, o_exp = explicit_run(locator, timeout, shot_e)
    rows.append((code, label, locator, timeout, t_imp, o_imp, t_exp, o_exp))
    print(f"Case {code}: {label} (id='{locator}', timeout={timeout}s)")
    print(f"   Implicit wait : {t_imp:6.2f} s  -> {o_imp}")
    print(f"   Explicit wait : {t_exp:6.2f} s  -> {o_exp}\n")

print("Summary table")
print("-" * 86)
print(f"{'Case':<5}{'Scenario':<30}{'Implicit (s)':>14}{'Explicit (s)':>14}   Faster")
print("-" * 86)
for code, label, locator, timeout, t_imp, o_imp, t_exp, o_exp in rows:
    faster = "same" if abs(t_imp - t_exp) < 0.3 else ("implicit" if t_imp < t_exp else "explicit")
    print(f"{code:<5}{label:<30}{t_imp:>14.2f}{t_exp:>14.2f}   {faster}")
print("-" * 86)

print("\nObservations:")
print(" - Both waits return as soon as the element is ready; neither waits the full")
print("   timeout when the element appears early (no fixed sleep).")
print(" - Implicit wait only checks PRESENCE in the DOM, while the explicit wait here")
print("   checks VISIBILITY, so the explicit wait can take slightly longer but is safer")
print("   before interacting with the element.")
print(" - When the element never appears, both wait the full timeout, then the implicit")
print("   wait raises NoSuchElementException and the explicit wait raises TimeoutException.")
print("\nScreenshots saved:", shot_path("task-02-implicit.png"), "and", shot_path("task-02-explicit.png"))
