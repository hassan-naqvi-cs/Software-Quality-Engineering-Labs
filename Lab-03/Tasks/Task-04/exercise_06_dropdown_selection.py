"""
SQE Lab 03 - Exercise 6: Dropdown Selection
Name: S.M. Hassan Naqvi | Roll No: CSC-23F-165 | Section: CS7C

Locate a standard HTML <select> dropdown (DemoQA "Old Style Select Menu"),
select options by visible text, index and value, and print the selected
option after each action.
"""
import os
import sys
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

# ---------- output folders: Lab-03/Output/screenshots and Lab-03/Output/results ----------
BASE = os.path.dirname(os.path.abspath(__file__))
OUTPUT = os.path.join(BASE, "..", "..", "Output")
SHOT = os.path.join(OUTPUT, "screenshots", "task-04-output.png")
RESULT = os.path.join(OUTPUT, "results", "task-04-output.txt")
os.makedirs(os.path.dirname(SHOT), exist_ok=True)
os.makedirs(os.path.dirname(RESULT), exist_ok=True)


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


def remove_ads(driver):
    """DemoQA ads/footer can cover the inputs (click intercepted), so remove them."""
    driver.execute_script("""
        ['fixedban', 'adplus-anchor'].forEach(id => {
            const e = document.getElementById(id); if (e) e.remove();
        });
        document.querySelectorAll('footer, iframe').forEach(e => e.remove());
    """)


def show(select, method):
    option = select.first_selected_option
    print(f"{method:<28} -> selected: '{option.text}' (value = {option.get_attribute('value')})")
    return option


print("=== Exercise 6: Dropdown Selection ===")

driver = webdriver.Chrome()
driver.maximize_window()

try:
    driver.get("https://demoqa.com/select-menu")
    time.sleep(2)
    remove_ads(driver)
    print("Page opened:", driver.title)

    dropdown = driver.find_element(By.ID, "oldSelectMenu")
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", dropdown)
    select = Select(dropdown)

    # Print what actually exists in the current HTML (text, value)
    options = [(o.text, o.get_attribute("value")) for o in select.options]
    print("\nAvailable options (index: text / value):")
    for i, (text, value) in enumerate(options):
        print(f"   {i}: {text} / {value}")
    print()
    show(select, "Default")

    # 1. By visible text
    select.select_by_visible_text("Purple")
    time.sleep(1)
    o1 = show(select, "select_by_visible_text('Purple')")

    # 2. By index
    select.select_by_index(2)
    time.sleep(1)
    o2 = show(select, "select_by_index(2)")

    # 3. By value
    select.select_by_value("6")
    time.sleep(1)
    o3 = show(select, "select_by_value('6')")

    # Verify each action selected what was requested
    ok = (o1.text == "Purple"
          and o2.text == options[2][0]
          and o3.get_attribute("value") == "6")
    print("\nOverall result:", "PASS" if ok else "FAIL")

    driver.save_screenshot(SHOT)
    print("Screenshot saved:", os.path.abspath(SHOT))

finally:
    time.sleep(1)
    driver.quit()
    print("Browser closed.")
