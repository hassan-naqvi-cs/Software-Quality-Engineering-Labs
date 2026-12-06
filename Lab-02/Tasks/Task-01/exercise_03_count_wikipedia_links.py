"""
SQE Lab 02 - Task 1: Exercise 3 - Count Links on Wikipedia
Name: S.M. Hassan Naqvi | Roll No: CSC-23F-165 | Section: CS7C

Open the Wikipedia homepage, locate all <a> elements with By.TAG_NAME and
print the total number of links.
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


def highlight(driver, element):
    """Outline a located element in red so it is visible in the screenshot."""
    driver.execute_script("arguments[0].style.outline='3px solid red';"
                          "arguments[0].style.outlineOffset='2px';", element)

print("=== Lab 02 - Exercise 3: Count Links on Wikipedia ===")
driver = webdriver.Chrome()
driver.maximize_window()

try:
    driver.get("https://www.wikipedia.org")      # 1. Open Wikipedia
    time.sleep(2)
    print("Page opened:", driver.title)

    links = driver.find_elements(By.TAG_NAME, "a")   # 2. All anchor elements
    print("\nTotal number of links (<a> elements):", len(links))  # 3. Count

    visible = [a for a in links if a.is_displayed()]
    print("Visible links on screen              :", len(visible))
    print("\nFirst 10 visible links:")
    for i, a in enumerate(visible[:10], start=1):
        text = a.text.strip().replace("\n", " ") or "(no text)"
        print(f"   {i:>2}. {text[:40]:<40} -> {a.get_attribute('href')}")

    for a in visible:
        highlight(driver, a)
    driver.save_screenshot(shot_path("task-01-output.png"))
    print("\nScreenshot saved (links outlined in red):", shot_path("task-01-output.png"))

finally:
    driver.quit()                                # 4. Close the browser
    print("Browser closed.")
