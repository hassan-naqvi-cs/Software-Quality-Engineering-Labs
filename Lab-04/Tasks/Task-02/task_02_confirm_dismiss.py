"""
SQE Lab 04 - Task 2: Dismiss Confirm Dialog and Capture Result
Name: S.M. Hassan Naqvi | Roll No: CSC-23F-165 | Section: CS7C

Open a confirm dialog, dismiss it (Cancel), then capture and print the
result text shown on the page.
"""
import os
import sys
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# ---------- output folders: Lab-04/Output/screenshots and Lab-04/Output/results ----------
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

print("=== Lab 04 - Task 2: Dismiss a Confirm Dialog ===")
driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 10)

try:
    driver.get("https://demoqa.com/alerts")
    time.sleep(1)
    remove_ads(driver)
    print("Page opened:", driver.title)

    button = driver.find_element(By.ID, "confirmButton")
    scroll_to(driver, button)
    button.click()

    wait.until(EC.alert_is_present())
    confirm = driver.switch_to.alert
    print("\nConfirm text :", confirm.text)

    confirm.dismiss()                       # press Cancel
    print("Action       : dismiss()  -> Cancel clicked")

    result = wait.until(EC.visibility_of_element_located((By.ID, "confirmResult")))
    print("Page result  :", result.text)

    # Verify the page reports the Cancel choice
    if "Cancel" in result.text:
        print("Verification : 'Cancel' found in result text - PASS")
    else:
        print("Verification : expected 'Cancel' in result text - FAIL")

    driver.save_screenshot(shot_path("task-02-output.png"))
    print("\nScreenshot saved:", shot_path("task-02-output.png"))

finally:
    time.sleep(1)
    driver.quit()
    print("Browser closed.")
