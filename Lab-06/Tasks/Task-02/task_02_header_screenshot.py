"""
SQE Lab 06 - Task 2: Screenshot of the Header Section Only
Name: S.M. Hassan Naqvi | Roll No: CSC-23F-165 | Section: CS7C

Capture a screenshot of only the header section of a website using
element.screenshot().
"""
import os
import sys
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException

# ---------- output folders: Lab-06/Output/screenshots and Lab-06/Output/results ----------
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

URL = "https://www.python.org"

# Header locators tried in order (website HTML can change over time)
HEADER_LOCATORS = [
    (By.CSS_SELECTOR, "header.main-header"),
    (By.TAG_NAME, "header"),
    (By.ID, "top"),
]

print("=== Lab 06 - Task 2: Header Element Screenshot ===")
driver = webdriver.Chrome()
driver.maximize_window()

try:
    driver.get(URL)
    time.sleep(2)
    print("Page opened:", driver.title)

    header = None
    for by, value in HEADER_LOCATORS:
        try:
            header = driver.find_element(by, value)
            print(f"Header located with: By.{by.upper().replace(' ', '_')} = '{value}'")
            break
        except NoSuchElementException:
            continue
    if header is None:
        raise NoSuchElementException("No header element found - inspect the page and update the locator.")

    print("Header size (w x h):", header.size["width"], "x", header.size["height"], "px")

    # Whole viewport (for comparison) and header only
    driver.save_screenshot(shot_path("task-02-fullpage.png"))
    header.screenshot(shot_path("task-02-header.png"))
    print("\nFull page screenshot saved :", shot_path("task-02-fullpage.png"))
    print("Header-only screenshot saved:", shot_path("task-02-header.png"))

finally:
    driver.quit()
    print("Browser closed.")
