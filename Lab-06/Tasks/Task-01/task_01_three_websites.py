"""
SQE Lab 06 - Task 1: Screenshots of Three Websites
Name: S.M. Hassan Naqvi | Roll No: CSC-23F-165 | Section: CS7C

Navigate to 3 different websites and save a screenshot for each.
"""
import os
import sys
import time

from selenium import webdriver
from selenium.webdriver.common.by import By

# ---------- output folders: Lab-06/Output/screenshots and Lab-06/Output/results ----------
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
    ("wikipedia", "https://www.wikipedia.org"),
    ("python",    "https://www.python.org"),
    ("selenium",  "https://www.selenium.dev"),
]

print("=== Lab 06 - Task 1: Screenshots of 3 Websites ===")
driver = webdriver.Chrome()
driver.maximize_window()

try:
    for i, (name, url) in enumerate(SITES, start=1):
        driver.get(url)
        time.sleep(2)                          # let the page render
        file_name = f"task-01-{name}.png"
        driver.save_screenshot(shot_path(file_name))
        size_kb = os.path.getsize(shot_path(file_name)) / 1024
        print(f"\n[{i}] {url}")
        print(f"    Page title : {driver.title}")
        print(f"    Saved file : {file_name}  ({size_kb:.1f} KB)")

    # Other screenshot formats of the last page (no file is written)
    b64 = driver.get_screenshot_as_base64()
    png = driver.get_screenshot_as_png()
    print("\nget_screenshot_as_base64() length :", len(b64), "characters")
    print("get_screenshot_as_png() size       :", len(png), "bytes")
    print("\nAll screenshots saved in:", os.path.abspath(SHOT_DIR))

finally:
    driver.quit()
    print("Browser closed.")
