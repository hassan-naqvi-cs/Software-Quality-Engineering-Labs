"""
SQE Lab 01 - Task 2: Exercise 4 - Browser History
Name: S.M. Hassan Naqvi | Roll No: CSC-23F-165 | Section: CS7C

Open three web pages in sequence, use back() twice and print the title,
use forward() once and print the title again, then close the browser.
The titles are also checked against the pages that were opened.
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

PAGES = [
    ("selenium", "https://www.selenium.dev"),
    ("pydocs",   "https://docs.python.org/3/"),
    ("w3schools", "https://www.w3schools.com"),
]

print("=== Lab 01 - Exercise 4: Browser History ===")
driver = webdriver.Chrome()                     # 1. Launch Chrome
driver.maximize_window()

try:
    # 2. Open three pages in sequence and remember their titles
    titles = []
    for i, (name, url) in enumerate(PAGES, start=1):
        driver.get(url)
        time.sleep(2)
        titles.append(driver.title)
        print(f"Page {i} opened: {driver.title}")
        driver.save_screenshot(shot_path(f"task-02-{name}.png"))

    # 3-4. Back twice and print the title
    driver.back()
    time.sleep(1)
    driver.back()
    time.sleep(2)
    after_back = driver.title
    print("\nAfter back() twice   :", after_back)
    print("   Expected page 1   :", titles[0], "->", "PASS" if after_back == titles[0] else "CHECK")
    driver.save_screenshot(shot_path("task-02-back-twice.png"))

    # 5-6. Forward once and print the title
    driver.forward()
    time.sleep(2)
    after_forward = driver.title
    print("After forward() once :", after_forward)
    print("   Expected page 2   :", titles[1], "->", "PASS" if after_forward == titles[1] else "CHECK")
    driver.save_screenshot(shot_path("task-02-forward-once.png"))

    print("\nHistory order: page 1 -> page 2 -> page 3 -> back x2 = page 1 -> forward = page 2")
    print("Screenshots saved in:", os.path.abspath(SHOT_DIR))

finally:
    driver.quit()                               # 7. Close the browser
    print("Browser closed with quit().")
