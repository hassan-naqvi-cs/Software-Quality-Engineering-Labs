"""
SQE Lab 03 - Exercise 4: Checkbox State Verification
Name: S.M. Hassan Naqvi | Roll No: CSC-23F-165 | Section: CS7C

Locate a checkbox, record its initial state with is_selected(), click it,
verify the new state, click it again and verify it returns to the original state.
The initial state is read from the page - it is NOT assumed.
"""
import os
import sys
import time

from selenium import webdriver
from selenium.webdriver.common.by import By

# ---------- output folders: Lab-03/Output/screenshots and Lab-03/Output/results ----------
BASE = os.path.dirname(os.path.abspath(__file__))
OUTPUT = os.path.join(BASE, "..", "..", "Output")
SHOT = os.path.join(OUTPUT, "screenshots", "task-02-output.png")
RESULT = os.path.join(OUTPUT, "results", "task-02-output.txt")
os.makedirs(os.path.dirname(SHOT), exist_ok=True)
os.makedirs(os.path.dirname(RESULT), exist_ok=True)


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
    """DemoQA ads/footer can cover the inputs (click intercepted), so remove them."""
    driver.execute_script("""
        ['fixedban', 'adplus-anchor'].forEach(id => {
            const e = document.getElementById(id); if (e) e.remove();
        });
        document.querySelectorAll('footer, iframe').forEach(e => e.remove());
    """)


def scroll_to(driver, element):
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
    time.sleep(0.3)


print("=== Exercise 4: Checkbox State Verification ===")

driver = webdriver.Chrome()
driver.maximize_window()

try:
    driver.get("https://demoqa.com/automation-practice-form")
    time.sleep(2)
    remove_ads(driver)
    print("Page opened:", driver.title)

    # Locate the 'Sports' hobby checkbox (input) and its clickable label
    checkbox = driver.find_element(By.ID, "hobbies-checkbox-1")
    label = driver.find_element(By.CSS_SELECTOR, "label[for='hobbies-checkbox-1']")
    scroll_to(driver, label)
    print("Checkbox located: Hobbies ->", label.text)

    # Step 1: record the initial state (do not assume it)
    initial_state = checkbox.is_selected()
    print("\nStep 1 - Initial state       :", initial_state)

    # Step 2: click once and verify the state flipped
    label.click()          # input is visually hidden, so its label is clicked
    time.sleep(1)
    after_first_click = checkbox.is_selected()
    result1 = after_first_click != initial_state
    print("Step 2 - After 1st click     :", after_first_click,
          "->", "PASS (state changed)" if result1 else "FAIL")
    driver.save_screenshot(SHOT)   # screenshot while the checkbox is ticked
    print("Screenshot saved:", os.path.abspath(SHOT))

    # Step 3: click again and verify it returned to the original state
    label.click()
    time.sleep(1)
    after_second_click = checkbox.is_selected()
    result2 = after_second_click == initial_state
    print("Step 3 - After 2nd click     :", after_second_click,
          "->", "PASS (back to original)" if result2 else "FAIL")

    print("\nOverall result:", "PASS" if (result1 and result2) else "FAIL")

finally:
    time.sleep(1)
    driver.quit()
    print("Browser closed.")
