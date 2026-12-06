"""
SQE Lab 02 - Task 3: Exercise 5 - Find Text Inputs with CSS Selector
Name: S.M. Hassan Naqvi | Roll No: CSC-23F-165 | Section: CS7C

Open a page with a form, find all input elements of type 'text' with a CSS
selector, print how many were found and an identifying attribute of each.
"""
import os
import sys
import time

from selenium import webdriver
from selenium.webdriver.common.by import By

# ---------- output folders: Lab-02/Output/screenshots and Lab-02/Output/results ----------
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


def highlight(driver, element):
    """Outline a located element in red so it is visible in the screenshot."""
    driver.execute_script("arguments[0].style.outline='3px solid red';"
                          "arguments[0].style.outlineOffset='2px';", element)

URL = "https://demoqa.com/automation-practice-form"
SELECTOR = "input[type='text']"

print("=== Lab 02 - Exercise 5: Text Inputs with CSS Selector ===")
driver = webdriver.Chrome()
driver.maximize_window()

try:
    driver.get(URL)                              # 1. Page with a form
    time.sleep(2)
    driver.execute_script(                       # remove ad banner / footer
        "document.querySelectorAll('#fixedban, footer, iframe').forEach(e => e.remove());")
    print("Form page opened:", driver.title)

    inputs = driver.find_elements(By.CSS_SELECTOR, SELECTOR)     # 2.
    print(f"\nCSS selector used: {SELECTOR}")
    print("Number of text inputs found:", len(inputs))           # 3.

    print(f"\n{'#':<3}{'id':<24}{'placeholder':<22}")           # 4.
    print("-" * 50)
    for i, field in enumerate(inputs, start=1):
        print(f"{i:<3}{(field.get_attribute('id') or '-'):<24}{(field.get_attribute('placeholder') or '-'):<22}")
        highlight(driver, field)

    others = driver.find_elements(By.CSS_SELECTOR, "input:not([type='text'])")
    print("\nOther inputs NOT matched (email, radio, checkbox, file...):", len(others))

    driver.execute_script("window.scrollTo(0, 150);")
    time.sleep(0.5)
    driver.save_screenshot(shot_path("task-03-output.png"))
    print("Screenshot saved (text inputs outlined):", shot_path("task-03-output.png"))

finally:
    driver.quit()                                # 5. Close the browser
    print("Browser closed.")
