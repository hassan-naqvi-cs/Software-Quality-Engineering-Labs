"""
SQE Lab 07 - Task 2: Lab Task 20 - Phone Field Rejects Alphabets
Name: S.M. Hassan Naqvi | Roll No: CSC-23F-165 | Section: CS7C

Validate that the mobile number field does not accept alphabetical
characters: alphabetic / mixed input must be invalid, digits must be valid.
"""
import os
import sys
import time

from selenium import webdriver
from selenium.webdriver.common.by import By

# ---------- output folders: Lab-07/Output/screenshots and Lab-07/Output/results ----------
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

URL = "https://demoqa.com/automation-practice-form"

# (input, should it be valid?)
TEST_DATA = [
    ("abcdefghij", False),     # only letters
    ("12345abcde", False),     # digits + letters
    ("phone12345", False),     # letters first
    ("0312345678", True),      # 10 digits - valid
]

print("=== Lab 07 - Task 20: Phone Number must not accept alphabets ===")
driver = webdriver.Chrome()
driver.maximize_window()

try:
    driver.get(URL)
    time.sleep(2)
    remove_ads(driver)
    print("Page opened:", driver.title)

    phone = driver.find_element(By.ID, "userNumber")
    submit = driver.find_element(By.ID, "submit")
    print("Field attributes -> type:", phone.get_attribute("type"),
          "| pattern:", phone.get_attribute("pattern"),
          "| minlength:", phone.get_attribute("minlength"),
          "| maxlength:", phone.get_attribute("maxlength"))

    print("\nInput        | Valid? | patternMismatch | Border colour         | Expected | Result | validationMessage")
    print("-" * 120)
    all_ok = True
    for i, (value, expected_valid) in enumerate(TEST_DATA):
        scroll_to(driver, phone)
        phone.clear()
        phone.send_keys(value)
        scroll_to(driver, submit)
        submit.click()
        time.sleep(0.5)

        valid = driver.execute_script("return arguments[0].validity.valid;", phone)
        mismatch = driver.execute_script("return arguments[0].validity.patternMismatch;", phone)
        border = phone.value_of_css_property("border-color")
        message = phone.get_attribute("validationMessage") or "-"
        ok = (valid == expected_valid)
        all_ok = all_ok and ok
        expected = "valid" if expected_valid else "invalid"
        print(f"{value:<12} | {str(valid):<6} | {str(mismatch):<15} | {border:<21} | {expected:<8} | "
              f"{'PASS' if ok else 'FAIL':<6} | {message}")

        if i == 0:                             # screenshot of the rejected alphabetic input
            scroll_to(driver, phone)
            driver.save_screenshot(shot_path("task-02-output.png"))

    print("\nScreenshot saved:", shot_path("task-02-output.png"))
    print("\nObservation: inputs containing letters fail the field's pattern rule, so the")
    print("browser marks the field invalid and blocks submission; 10 digits are accepted.")
    print("Overall result:", "PASS" if all_ok else "FAIL")

finally:
    time.sleep(1)
    driver.quit()
    print("Browser closed.")
