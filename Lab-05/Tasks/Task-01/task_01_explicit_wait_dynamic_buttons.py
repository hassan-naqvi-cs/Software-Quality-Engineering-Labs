"""
SQE Lab 05 - Task 1: Explicit Wait on Each Dynamic Button
Name: S.M. Hassan Naqvi | Roll No: CSC-23F-165 | Section: CS7C

Navigate to demoqa.com/dynamic-properties and use explicit waits to
interact with each dynamically changing button.
"""
import os
import sys
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# ---------- output folders: Lab-05/Output/screenshots and Lab-05/Output/results ----------
BASE = os.path.dirname(os.path.abspath(__file__))
OUTPUT = os.path.join(BASE, "..", "..", "Output")
SHOT_DIR = os.path.join(OUTPUT, "screenshots")
RESULT = os.path.join(OUTPUT, "results", "task-01-output.txt")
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

print("=== Lab 05 - Task 1: Explicit Waits on demoqa.com/dynamic-properties ===")
driver = webdriver.Chrome()          # no implicit wait - only explicit waits are used
driver.maximize_window()

try:
    driver.get("https://demoqa.com/dynamic-properties")
    start = time.perf_counter()       # the buttons change about 5 s after page load
    remove_ads(driver)
    print("Page opened:", driver.title)
    wait = WebDriverWait(driver, 15)

    # State of the buttons right after the page loads
    enable_btn = driver.find_element(By.ID, "enableAfter")
    color_btn = driver.find_element(By.ID, "colorChange")
    color_before = color_btn.value_of_css_property("color")
    print("\nInitial state:")
    print("   'Will enable 5 seconds' enabled :", enable_btn.is_enabled())
    print("   'Color Change' text colour      :", color_before)
    print("   'Visible After 5 Seconds' shown :",
          len(driver.find_elements(By.ID, "visibleAfter")) > 0)

    # 1. Button that becomes ENABLED after 5 seconds
    btn = wait.until(EC.element_to_be_clickable((By.ID, "enableAfter")))
    t1 = time.perf_counter() - start
    scroll_to(driver, btn)
    btn.click()
    print(f"\n[1] 'Will enable 5 seconds' became clickable after {t1:.2f} s -> clicked")

    # 2. Button whose COLOUR changes after 5 seconds (class 'text-danger' is added)
    wait.until(lambda d: "text-danger" in d.find_element(By.ID, "colorChange").get_attribute("class"))
    t2 = time.perf_counter() - start
    color_btn = driver.find_element(By.ID, "colorChange")
    color_after = color_btn.value_of_css_property("color")
    color_btn.click()
    print(f"[2] 'Color Change' changed colour after {t2:.2f} s: {color_before} -> {color_after} -> clicked")

    # 3. Button that becomes VISIBLE after 5 seconds
    visible_btn = wait.until(EC.visibility_of_element_located((By.ID, "visibleAfter")))
    t3 = time.perf_counter() - start
    scroll_to(driver, visible_btn)
    visible_btn.click()
    print(f"[3] 'Visible After 5 Seconds' became visible after {t3:.2f} s -> clicked")

    driver.save_screenshot(shot_path("task-01-output.png"))
    print("\nScreenshot saved:", shot_path("task-01-output.png"))
    print("Result: all three dynamic buttons handled with explicit waits - PASS")

finally:
    time.sleep(1)
    driver.quit()
    print("Browser closed.")
