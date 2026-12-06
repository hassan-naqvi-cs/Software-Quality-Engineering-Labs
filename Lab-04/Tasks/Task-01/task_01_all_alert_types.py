"""
SQE Lab 04 - Task 1: Handle All Three Alert Types
Name: S.M. Hassan Naqvi | Roll No: CSC-23F-165 | Section: CS7C

Visit demoqa.com/alerts and handle all three JavaScript dialog types:
simple alert, confirm and prompt.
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

NAME = "S.M. Hassan Naqvi"

print("=== Lab 04 - Task 1: Simple Alert, Confirm and Prompt ===")
driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 10)


def open_dialog(button_id):
    """Click the button, wait for the dialog and switch to it."""
    button = driver.find_element(By.ID, button_id)
    scroll_to(driver, button)
    button.click()
    wait.until(EC.alert_is_present())
    return driver.switch_to.alert


try:
    driver.get("https://demoqa.com/alerts")
    time.sleep(1)
    remove_ads(driver)
    print("Page opened:", driver.title)

    # 1. Simple alert (OK only)
    alert = open_dialog("alertButton")
    print("\n[1] SIMPLE ALERT")
    print("    Alert text :", alert.text)
    alert.accept()
    print("    Action     : accept()  -> OK clicked")

    # 2. Confirm dialog (OK / Cancel)
    confirm = open_dialog("confirmButton")
    print("\n[2] CONFIRM DIALOG")
    print("    Confirm text:", confirm.text)
    confirm.accept()
    result = wait.until(EC.visibility_of_element_located((By.ID, "confirmResult")))
    print("    Action      : accept()  -> page shows:", result.text)

    # 3. Prompt dialog (text input)
    prompt = open_dialog("promtButton")      # 'promt' is the real ID spelling on DemoQA
    print("\n[3] PROMPT DIALOG")
    print("    Prompt text :", prompt.text)
    prompt.send_keys(NAME)
    prompt.accept()
    result = wait.until(EC.visibility_of_element_located((By.ID, "promptResult")))
    print("    Action      : send_keys('" + NAME + "') + accept()  -> page shows:", result.text)

    # Note: a JS dialog is not part of the page, so the screenshot is taken
    # after the dialogs are closed and the results are shown on the page.
    driver.save_screenshot(shot_path("task-01-output.png"))
    print("\nScreenshot saved:", shot_path("task-01-output.png"))
    print("Result: all three dialog types handled - PASS")

finally:
    time.sleep(1)
    driver.quit()
    print("Browser closed.")
