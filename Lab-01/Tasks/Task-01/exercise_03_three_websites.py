"""
SQE Lab 01 - Task 1: Exercise 3 - Three Website Navigation
Name: S.M. Hassan Naqvi | Roll No: CSC-23F-165 | Section: CS7C

Open three websites, print the title and current URL of each, use back()
twice and forward() once printing the title after each, then quit().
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

SITES = [
    ("google",    "https://www.google.com"),
    ("wikipedia", "https://www.wikipedia.org"),
    ("python",    "https://www.python.org"),
]

print("=== Lab 01 - Exercise 3: Three Website Navigation ===")
driver = webdriver.Chrome()                     # 1. Launch Chrome
driver.maximize_window()

try:
    # 2-3. Open three websites and print title + URL of each
    for i, (name, url) in enumerate(SITES, start=1):
        driver.get(url)
        time.sleep(2)
        print(f"\nWebsite {i}")
        print("   Title       :", driver.title)
        print("   Current URL :", driver.current_url)
        driver.save_screenshot(shot_path(f"task-01-{name}.png"))

    # 4. Back twice
    driver.back()
    time.sleep(1)
    driver.back()
    time.sleep(2)
    print("\nAfter back() twice   ->", driver.title, "|", driver.current_url)
    driver.save_screenshot(shot_path("task-01-back-twice.png"))

    # 5. Forward once
    driver.forward()
    time.sleep(2)
    print("After forward() once ->", driver.title, "|", driver.current_url)
    driver.save_screenshot(shot_path("task-01-forward-once.png"))

    print("\nScreenshots saved in:", os.path.abspath(SHOT_DIR))

finally:
    driver.quit()                               # 6. Close the browser
    print("Browser closed with quit().")
