"""
SQE Lab 07 - Task 3: Lab Task 21 - Password Confirmation Mismatch
Name: S.M. Hassan Naqvi | Roll No: CSC-23F-165 | Section: CS7C

Enter mismatched passwords in the confirm-password field and verify the
error; then enter matching passwords and verify the form is accepted.
The DemoQA practice form has no password fields, so a small local
registration page (register_form.html, same folder) is used as the test page.
"""
import os
import sys
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from pathlib import Path

# ---------- output folders: Lab-07/Output/screenshots and Lab-07/Output/results ----------
BASE = os.path.dirname(os.path.abspath(__file__))
OUTPUT = os.path.join(BASE, "..", "..", "Output")
SHOT_DIR = os.path.join(OUTPUT, "screenshots")
RESULT = os.path.join(OUTPUT, "results", "task-03-output.txt")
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

PAGE = Path(BASE, "register_form.html").resolve().as_uri()


def fill_form(driver, password, confirm):
    for field_id, value in [("username", "hassan_naqvi"), ("email", "hassan@example.com"),
                            ("password", password), ("confirmPassword", confirm)]:
        field = driver.find_element(By.ID, field_id)
        field.clear()
        field.send_keys(value)
    driver.find_element(By.ID, "registerBtn").click()
    time.sleep(0.5)


def read_state(driver):
    confirm = driver.find_element(By.ID, "confirmPassword")
    return {
        "valid": driver.execute_script("return arguments[0].validity.valid;", confirm),
        "message": confirm.get_attribute("validationMessage") or "-",
        "error_text": driver.find_element(By.ID, "confirmError").text or "-",
        "border": confirm.value_of_css_property("border-color"),
        "success": driver.find_element(By.ID, "successMsg").is_displayed(),
    }


print("=== Lab 07 - Task 21: Password Confirmation Validation ===")
driver = webdriver.Chrome()
driver.maximize_window()

try:
    driver.get(PAGE)
    print("Test page opened:", driver.title)

    # Test 1: mismatched passwords
    fill_form(driver, "Secret@123", "Secret@321")
    s1 = read_state(driver)
    print("\nTest 1 - MISMATCH  (password='Secret@123', confirm='Secret@321')")
    for k, v in s1.items():
        print(f"   {k:<11}: {v}")
    ok1 = (not s1["valid"]) and "do not match" in s1["message"].lower() and not s1["success"]
    print("   Result     :", "PASS (error shown, form blocked)" if ok1 else "FAIL")
    driver.save_screenshot(shot_path("task-03-mismatch.png"))

    # Test 2: matching passwords
    fill_form(driver, "Secret@123", "Secret@123")
    s2 = read_state(driver)
    print("\nTest 2 - MATCH     (password='Secret@123', confirm='Secret@123')")
    for k, v in s2.items():
        print(f"   {k:<11}: {v}")
    ok2 = s2["valid"] and s2["success"]
    print("   Result     :", "PASS (no error, form submitted)" if ok2 else "FAIL")
    driver.save_screenshot(shot_path("task-03-match.png"))

    print("\nScreenshots saved:", shot_path("task-03-mismatch.png"), "and", shot_path("task-03-match.png"))
    print("Overall result:", "PASS" if (ok1 and ok2) else "FAIL")

finally:
    time.sleep(1)
    driver.quit()
    print("Browser closed.")
