"""Run with Recall served on port 4173."""
import shutil
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=shutil.which("chromium"))
    for width in (390, 1280):
        page = browser.new_page(viewport={"width": width, "height": 840})
        page.goto("http://127.0.0.1:4173/")
        page.click("#notes")
        notes = "Gravity is a force.\nAsk the teacher about this."
        page.fill("#facts", notes)
        for attempt in range(2):
            page.click("#suggest")
            assert page.input_value("#facts") == "[[Gravity]] is a force."
        page.click("#restore")
        assert page.input_value("#facts") == notes, page.input_value("#facts")
        page.close()
        print(width, "passed")
    browser.close()
