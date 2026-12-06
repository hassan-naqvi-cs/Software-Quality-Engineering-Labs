"""
SQE Lab 06 - Task 3: Timestamped Screenshot on Every Test Failure
Name: S.M. Hassan Naqvi | Roll No: CSC-23F-165 | Section: CS7C

A unittest test class that automatically saves a timestamped screenshot
whenever any test fails. One test fails on purpose to demonstrate it.
"""
import os
import sys
import time

import functools
import unittest
from datetime import datetime

from selenium import webdriver
from selenium.webdriver.common.by import By

# ---------- output folders: Lab-06/Output/screenshots and Lab-06/Output/results ----------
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


def screenshot_on_failure(test_method):
    """Wrap a test: if it fails, save a timestamped screenshot, then re-raise."""
    @functools.wraps(test_method)
    def wrapper(self, *args, **kwargs):
        try:
            return test_method(self, *args, **kwargs)
        except Exception:
            stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            file_name = f"task-03-failure_{test_method.__name__}_{stamp}.png"
            self.driver.save_screenshot(shot_path(file_name))
            print(f"\n   >> Test FAILED - screenshot saved: {file_name}")
            raise
    return wrapper


def auto_screenshot(cls):
    """Class decorator: applies screenshot_on_failure to EVERY test_ method."""
    for name in dir(cls):
        if name.startswith("test_"):
            setattr(cls, name, screenshot_on_failure(getattr(cls, name)))
    return cls


@auto_screenshot
class WebsiteTests(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()

    def tearDown(self):
        self.driver.quit()

    def test_1_google_title(self):
        """PASS expected: Google title contains 'Google'."""
        self.driver.get("https://www.google.com")
        self.assertIn("Google", self.driver.title)

    def test_2_wikipedia_search_box(self):
        """PASS expected: Wikipedia search box is displayed."""
        self.driver.get("https://www.wikipedia.org")
        self.assertTrue(self.driver.find_element(By.ID, "searchInput").is_displayed())

    def test_3_intentional_failure(self):
        """FAIL on purpose: Wikipedia title does not contain 'Facebook'."""
        self.driver.get("https://www.wikipedia.org")
        time.sleep(1)
        self.assertIn("Facebook", self.driver.title, "Demo failure to trigger the screenshot")


if __name__ == "__main__":
    print("=== Lab 06 - Task 3: Timestamped Screenshot on Test Failure ===")
    runner = unittest.TextTestRunner(stream=sys.stdout, verbosity=2)
    result = unittest.main(testRunner=runner, exit=False).result
    print("\nTests run:", result.testsRun,
          "| Failures:", len(result.failures),
          "| Errors:", len(result.errors))
    print("Failure screenshots are in:", os.path.abspath(SHOT_DIR))
