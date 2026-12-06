"""
SQE Lab 02 - Task 2: Exercise 4 - Locate a Username Field
Name: S.M. Hassan Naqvi | Roll No: CSC-23F-165 | Section: CS7C

Open a login page and locate the username field using several different
locator strategies, printing a message after each successful lookup.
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


def highlight(driver, element):
    """Outline a located element in red so it is visible in the screenshot."""
    driver.execute_script("arguments[0].style.outline='3px solid red';"
                          "arguments[0].style.outlineOffset='2px';", element)

URL = "https://the-internet.herokuapp.com/login"

STRATEGIES = [
    ("ID",           By.ID,           "username"),
    ("NAME",         By.NAME,         "username"),
    ("CSS_SELECTOR", By.CSS_SELECTOR, "input#username"),
    ("XPATH",        By.XPATH,        "//input[@name='username']"),
    ("TAG_NAME",     By.TAG_NAME,     "input"),        # first <input> on the form
]

print("=== Lab 02 - Exercise 4: Locate a Username Field ===")
driver = webdriver.Chrome()
driver.maximize_window()

try:
    driver.get(URL)                              # 1. Open a login page
    time.sleep(2)
    print("Login page opened:", driver.title, "|", URL)

    found = []
    for label, by, value in STRATEGIES:          # 2-3. Several strategies
        element = driver.find_element(by, value)
        found.append(element)
        print(f"\nFound with By.{label:<12} '{value}'")
        print(f"   tag = {element.tag_name}, id = {element.get_attribute('id')}, "
              f"name = {element.get_attribute('name')}, type = {element.get_attribute('type')}")

    same = all(e == found[0] for e in found)
    print("\nAll strategies returned the SAME username field:", same)

    # Bonus: link text and partial link text on the same page
    link = driver.find_element(By.LINK_TEXT, "Elemental Selenium")
    part = driver.find_element(By.PARTIAL_LINK_TEXT, "Elemental")
    print("By.LINK_TEXT 'Elemental Selenium' ->", link.get_attribute("href"))
    print("By.PARTIAL_LINK_TEXT 'Elemental'   ->", part.text)

    found[0].send_keys("tomsmith")               # proves the element is usable
    highlight(driver, found[0])
    driver.save_screenshot(shot_path("task-02-output.png"))
    print("\nScreenshot saved (username field outlined):", shot_path("task-02-output.png"))

finally:
    driver.quit()                                # 4. Close the browser
    print("Browser closed.")
