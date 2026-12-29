# Recall

A single offline HTML page for peer quizzes. No account, server, tracking, or runtime dependencies.

## Study in three steps

1. Download [index.html](https://github.com/kardoonIN/recall/raw/refs/heads/main/index.html) and open it in a browser. Select Biology, Physics or Geometry, or choose **New deck**.
2. Start a quiz. Try an answer before revealing the solution. Mark yourself honestly with **Got it** or **Practise again**. Use Undo if you tap the wrong button.
3. Retry your missed questions or save them as a separate text file for tomorrow. Scores apply to the current round only.

## Make a deck for classmates

Use one question per line, then a vertical bar, then the answer. Save as UTF-8 plain text up to 1 MB. Try [physics.txt](physics.txt).

    What is 3 squared? | 9
    What is the square root of 81? | 9

Share the HTML and text files. Only share material you may distribute. Files contain the answers, so use this for practice. The app does not store your deck, typed answers or score after you close the page. Save edits before leaving. Downloaded files stay on your device.

## Run and test locally

From the project directory, run `python3 -m http.server 4173 --bind 127.0.0.1` and visit http://127.0.0.1:4173. To run offline browser checks, install Python Playwright and Chromium, then run `python3 check.py`. Set BROWSER_BIN to an installed Chrome or Edge executable to use it instead. Tests use simulated touch and desktop viewports.

## Contribute

Small decks and accessibility fixes are welcome. Include the source of any factual corrections and test at a width of 320 pixels. Keep examples free of personal information. Software and included decks are under the MIT license.
