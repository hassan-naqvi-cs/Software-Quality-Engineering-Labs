"""
SQE Lab 02 - Task 4: Exercise 6 - Locate a Table Cell with XPath
Name: S.M. Hassan Naqvi | Roll No: CSC-23F-165 | Section: CS7C

Open a page containing an HTML table and use XPath to locate the 2nd <td>
inside the 3rd <tr>, then print the cell's text.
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


def highlight(driver, element):
    """Outline a located element in red so it is visible in the screenshot."""
    driver.execute_script("arguments[0].style.outline='3px solid red';"
                          "arguments[0].style.outlineOffset='2px';", element)

URL = "https://www.w3schools.com/html/html_tables.asp"
XPATH = "//table[@id='customers']//tr[3]/td[2]"

print("=== Lab 02 - Exercise 6: Table Cell with XPath ===")
driver = webdriver.Chrome()
driver.maximize_window()

try:
    driver.get(URL)                              # 1. Page with an HTML table
    time.sleep(2)
    print("Page opened:", driver.title)

    # Print the first rows so the position is easy to check
    rows = driver.find_elements(By.XPATH, "//table[@id='customers']//tr")
    print("\nRows in table 'customers':", len(rows))
    for i, row in enumerate(rows[:4], start=1):
        print(f"   tr[{i}]: {row.text.replace(chr(10), ' | ')}")

    cell = driver.find_element(By.XPATH, XPATH)  # 2-3. XPath + find_element
    print("\nXPath used :", XPATH)
    print("Cell text  :", cell.text)              # 4. Print the text
    print("Note: the header row counts as tr[1], so tr[3] is the 2nd data row.")

    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", cell)
    highlight(driver, cell)
    time.sleep(0.5)
    driver.save_screenshot(shot_path("task-04-output.png"))
    print("\nScreenshot saved (cell outlined):", shot_path("task-04-output.png"))

finally:
    driver.quit()                                # 5. Close the browser
    print("Browser closed.")
