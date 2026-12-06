"""
SQE Lab 01 - Task 4: Exercise 6 - Complete Navigation Test
Name: S.M. Hassan Naqvi | Roll No: CSC-23F-165 | Section: CS7C

Maximize the window, open two websites printing title and URL, then use
back(), forward() and refresh() printing the title after each, and quit().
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
RESULT = os.path.join(OUTPUT, "results", "task-04-output.txt")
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

FIRST = "https://www.google.com"
SECOND = "https://www.wikipedia.org"

print("=== Lab 01 - Exercise 6: Complete Navigation Test ===")
driver = webdriver.Chrome()
driver.maximize_window()                        # 1. Launch and maximize
print("Browser launched and maximized.")

try:
    # 2. First website
    driver.get(FIRST)
    time.sleep(2)
    print("\n[1] First website  -> Title:", driver.title, "| URL:", driver.current_url)
    driver.save_screenshot(shot_path("task-04-first-site.png"))

    # 3. Second website
    driver.get(SECOND)
    time.sleep(2)
    print("[2] Second website -> Title:", driver.title, "| URL:", driver.current_url)
    driver.save_screenshot(shot_path("task-04-second-site.png"))

    # 4. Back
    driver.back()
    time.sleep(2)
    print("[3] After back()    -> Title:", driver.title)
    driver.save_screenshot(shot_path("task-04-back.png"))

    # 5. Forward
    driver.forward()
    time.sleep(2)
    print("[4] After forward() -> Title:", driver.title)
    driver.save_screenshot(shot_path("task-04-forward.png"))

    # 6. Refresh
    driver.refresh()
    time.sleep(2)
    print("[5] After refresh() -> Title:", driver.title)
    driver.save_screenshot(shot_path("task-04-refresh.png"))

    print("\nScreenshots saved in:", os.path.abspath(SHOT_DIR))

finally:
    driver.quit()                               # 7. Close the browser
    print("Browser closed with quit().")
