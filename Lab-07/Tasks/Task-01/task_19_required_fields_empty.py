"""
SQE Lab 07 - Task 1: Lab Task 19 - Required Fields Empty
Name: S.M. Hassan Naqvi | Roll No: CSC-23F-165 | Section: CS7C

Submit the DemoQA registration form with all required fields empty and
verify the validation feedback (validationMessage, validity state and the
red border / label colour) for every required field.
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

URL = "https://demoqa.com/automation-practice-form"
REQUIRED_INPUTS = [("First Name", "firstName"), ("Last Name", "lastName"), ("Mobile", "userNumber")]

print("=== Lab 07 - Task 19: Required Field Validation ===")
driver = webdriver.Chrome()
driver.maximize_window()

try:
    driver.get(URL)
    time.sleep(2)
    remove_ads(driver)
    print("Page opened:", driver.title)

    first_name = driver.find_element(By.ID, "firstName")
    border_before = first_name.value_of_css_property("border-color")

    # Submit with every field empty
    submit = driver.find_element(By.ID, "submit")
    scroll_to(driver, submit)
    submit.click()
    time.sleep(1)

    print("\nFirst Name border colour before submit:", border_before)
    print("\nField        | valueMissing | Border colour after submit      | validationMessage")
    print("-" * 100)
    all_ok = True
    for label, field_id in REQUIRED_INPUTS:
        field = driver.find_element(By.ID, field_id)
        missing = driver.execute_script("return arguments[0].validity.valueMissing;", field)
        border = field.value_of_css_property("border-color")
        message = field.get_attribute("validationMessage")
        all_ok = all_ok and missing
        print(f"{label:<12} | {str(missing):<12} | {border:<31} | {message}")

    # Gender is a required radio group - its labels turn red
    gender = driver.find_element(By.ID, "gender-radio-1")
    g_missing = driver.execute_script("return arguments[0].validity.valueMissing;", gender)
    g_color = driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-1']").value_of_css_property("color")
    g_msg = gender.get_attribute("validationMessage")
    all_ok = all_ok and g_missing
    print(f"{'Gender':<12} | {str(g_missing):<12} | label colour: {g_color:<17} | {g_msg}")

    # Optional field for comparison
    email = driver.find_element(By.ID, "userEmail")
    e_missing = driver.execute_script("return arguments[0].validity.valueMissing;", email)
    print(f"{'Email (opt.)':<12} | {str(e_missing):<12} | {email.value_of_css_property('border-color'):<31} | (not required)")

    # The form must NOT have been submitted (no confirmation modal)
    submitted = len(driver.find_elements(By.ID, "example-modal-sizes-title-lg")) > 0
    form_class = driver.find_element(By.ID, "userForm").get_attribute("class")
    print("\nForm class after submit       :", form_class)
    print("Confirmation modal displayed  :", submitted)

    scroll_to(driver, first_name)
    driver.save_screenshot(shot_path("task-01-output.png"))
    print("Screenshot saved:", shot_path("task-01-output.png"))

    print("\nObservation: the empty form was blocked and every required field reported")
    print("valueMissing = True with a browser validation message and red highlighting.")
    print("Overall result:", "PASS" if (all_ok and not submitted) else "FAIL")

finally:
    time.sleep(1)
    driver.quit()
    print("Browser closed.")
