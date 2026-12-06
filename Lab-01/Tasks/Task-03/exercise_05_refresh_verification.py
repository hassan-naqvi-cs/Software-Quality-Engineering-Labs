"""
SQE Lab 01 - Task 3: Exercise 5 - Refresh Verification
Name: S.M. Hassan Naqvi | Roll No: CSC-23F-165 | Section: CS7C

Open a website, store the title before refresh, refresh the page, store
the title again and print whether the title stayed the same.
"""
import os
import sys
import time

from selenium import webdriver
from selenium.webdriver.common.by import By

# ---------- output folders: Lab-01/Output/screenshots and Lab-01/Output/results ----------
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

URL = "https://www.python.org"

print("=== Lab 01 - Exercise 5: Refresh Verification ===")
driver = webdriver.Chrome()                     # 1. Launch Chrome
driver.maximize_window()

try:
    driver.get(URL)
    time.sleep(2)
    title_before = driver.title                 # 2. Title before refresh
    print("Website            :", driver.current_url)
    print("Title before refresh:", title_before)
    driver.save_screenshot(shot_path("task-03-before-refresh.png"))

    driver.refresh()                            # 3. Refresh
    time.sleep(2)
    title_after = driver.title                  # 4. Title after refresh
    print("Title after refresh :", title_after)
    driver.save_screenshot(shot_path("task-03-after-refresh.png"))

    # 5-6. Compare and print the result
    if title_before == title_after:
        print("\nResult: the title remained the SAME before and after refresh - PASS")
    else:
        print("\nResult: the title CHANGED after refresh - FAIL")
    print("Screenshots saved in:", os.path.abspath(SHOT_DIR))

finally:
    driver.quit()                               # 7. Close the browser
    print("Browser closed with quit().")
