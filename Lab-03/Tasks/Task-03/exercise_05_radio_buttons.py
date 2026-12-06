"""
SQE Lab 03 - Exercise 5: Radio Button Selection
Name: S.M. Hassan Naqvi | Roll No: CSC-23F-165 | Section: CS7C

Locate the gender radio options, select one and verify it, then select another
and verify that only one option in the same group stays selected.
"""
import os
import sys
import time

from selenium import webdriver
from selenium.webdriver.common.by import By

# ---------- output folders: Lab-03/Output/screenshots and Lab-03/Output/results ----------
BASE = os.path.dirname(os.path.abspath(__file__))
OUTPUT = os.path.join(BASE, "..", "..", "Output")
SHOT = os.path.join(OUTPUT, "screenshots", "task-03-output.png")
RESULT = os.path.join(OUTPUT, "results", "task-03-output.txt")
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


def print_states(radios):
    """Print every option's state and return the list of selected option names."""
    selected = []
    for name, radio in radios.items():
        state = radio.is_selected()
        print(f"   {name:<7}: {state}")
        if state:
            selected.append(name)
    return selected


print("=== Exercise 5: Radio Button Selection ===")

driver = webdriver.Chrome()
driver.maximize_window()

try:
    driver.get("https://demoqa.com/automation-practice-form")
    time.sleep(2)
    remove_ads(driver)
    print("Page opened:", driver.title)

    # Locate all radio buttons of the 'gender' group
    radio_inputs = driver.find_elements(By.NAME, "gender")
    radios = {}
    for r in radio_inputs:
        label = driver.find_element(By.CSS_SELECTOR, f"label[for='{r.get_attribute('id')}']")
        radios[label.text] = r
    print("Radio options found:", list(radios.keys()))
    scroll_to(driver, radio_inputs[0])

    print("\nInitial states:")
    print_states(radios)

    # Select first option: Male
    driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-1']").click()
    time.sleep(1)
    print("\nAfter selecting 'Male':")
    selected = print_states(radios)
    r1 = selected == ["Male"]
    print("   Verification:", "PASS (only Male selected)" if r1 else "FAIL")

    # Select another option: Female
    driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-2']").click()
    time.sleep(1)
    print("\nAfter selecting 'Female':")
    selected = print_states(radios)
    r2 = selected == ["Female"]
    print("   Verification:", "PASS (Female selected, Male auto-deselected)" if r2 else "FAIL")
    driver.save_screenshot(SHOT)
    print("Screenshot saved:", os.path.abspath(SHOT))

    print("\nObservation: In the same radio group only ONE option can stay selected.")
    print("Overall result:", "PASS" if (r1 and r2) else "FAIL")

finally:
    time.sleep(1)
    driver.quit()
    print("Browser closed.")
