"""
SQE Lab 03 - Exercise 3: Registration Form Basics
Name: S.M. Hassan Naqvi | Roll No: CSC-23F-165 | Section: CS7C

Open the DemoQA practice form, fill first name, last name and email,
select a gender, enter a mobile number, verify the entered values and close.
"""
import os
import sys
import time

from selenium import webdriver
from selenium.webdriver.common.by import By

# ---------- output folders: Lab-03/Output/screenshots and Lab-03/Output/results ----------
BASE = os.path.dirname(os.path.abspath(__file__))
OUTPUT = os.path.join(BASE, "..", "..", "Output")
SHOT = os.path.join(OUTPUT, "screenshots", "task-01-output.png")
RESULT = os.path.join(OUTPUT, "results", "task-01-output.txt")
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


# Test data
FIRST_NAME = "Hassan"
LAST_NAME = "Naqvi"
EMAIL = "hassan.naqvi@example.com"
GENDER = "Male"
MOBILE = "0312345678"          # DemoQA accepts exactly 10 digits

print("=== Exercise 3: Registration Form Basics ===")

# 1. Launch browser
driver = webdriver.Chrome()
driver.maximize_window()

try:
    # 2. Navigate to the page
    driver.get("https://demoqa.com/automation-practice-form")
    time.sleep(2)
    remove_ads(driver)
    print("Page opened:", driver.title)

    # 3. Locate fields and 4. interact
    first_name = driver.find_element(By.ID, "firstName")
    first_name.clear()
    first_name.send_keys(FIRST_NAME)

    last_name = driver.find_element(By.ID, "lastName")
    last_name.clear()
    last_name.send_keys(LAST_NAME)

    email = driver.find_element(By.ID, "userEmail")
    email.clear()
    email.send_keys(EMAIL)

    # Gender radio input is visually hidden, so click its label
    gender_label = driver.find_element(By.XPATH, f"//label[text()='{GENDER}']")
    scroll_to(driver, gender_label)
    gender_label.click()

    mobile = driver.find_element(By.ID, "userNumber")
    scroll_to(driver, mobile)
    mobile.clear()
    mobile.send_keys(MOBILE)
    time.sleep(1)

    # 5. Verify the entered values
    gender_radio = driver.find_element(
        By.XPATH, f"//label[text()='{GENDER}']/preceding-sibling::input")
    checks = [
        ("First Name", first_name.get_attribute("value"), FIRST_NAME),
        ("Last Name", last_name.get_attribute("value"), LAST_NAME),
        ("Email", email.get_attribute("value"), EMAIL),
        ("Gender selected", gender_radio.is_selected(), True),
        ("Mobile", mobile.get_attribute("value"), MOBILE),
    ]

    print("\nField            | Actual                     | Expected                   | Result")
    print("-" * 90)
    all_ok = True
    for field, actual, expected in checks:
        ok = actual == expected
        all_ok = all_ok and ok
        print(f"{field:<16} | {str(actual):<26} | {str(expected):<26} | {'PASS' if ok else 'FAIL'}")

    print("\nOverall result:", "ALL VALUES VERIFIED - PASS" if all_ok else "SOME CHECKS FAILED")

    # Screenshot of the filled form
    scroll_to(driver, first_name)
    driver.save_screenshot(SHOT)
    print("Screenshot saved:", os.path.abspath(SHOT))

finally:
    # 6. Close the browser
    time.sleep(1)
    driver.quit()
    print("Browser closed.")
