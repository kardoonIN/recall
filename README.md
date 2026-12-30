# Recall

Recall runs peer quizzes offline from index.html. For question generation and OCR, use [Recall on GitHub Pages](https://kardoonin.github.io/recall/) or serve the full folder locally with `python -m http.server 4173 --bind 127.0.0.1` and open http://127.0.0.1:4173/.

## Study in three steps

1. Open the included index.html file locally or run the server below. To study offline, keep a copy of index.html and open it in a browser. Select Biology, Physics or Geometry, or choose **New deck**.
2. Start a quiz. Try an answer before revealing the solution. Mark yourself honestly with **Got it** or **Practise again**. Use Undo if you tap the wrong button.
3. Retry your missed questions or save them as a separate text file for tomorrow. Scores apply to the current round only.

## Study over several days

Open debugging.txt with **Open file** for 12 worked questions on real software bugs. To make your own cards, choose **Make cards from notes** and enter one fact per line, such as “A server error can return HTTP [[500]].” You can select text and use Hide selection instead of typing brackets.

Use **Keep this deck in My decks** to name a deck. Enable **Remember** on a personal browser to resume after closing. Use a single tab. Local file storage varies by browser. For consistent storage open the app at the same localhost address each time.

Daily practice selects up to ten due or new cards from the current deck. Misses stay due. Successful due reviews schedule the next review after 1, 3, 7, 14, then 30 days. Early repeats do not advance the schedule. Identical question-answer pairs share progress across decks. On track counts cards scheduled for a future date. The schedule is a study aid, not a measure of mastery.

## Make a deck for classmates

Use one question per line, then a vertical bar, then the answer. Save as UTF-8 plain text up to 1 MB. Try [physics.txt](physics.txt).

    What is 3 squared? | 9
    What is the square root of 81? | 9

Share the HTML and text files. Only share material you may distribute. Files contain the answers, so use this for practice. By default everything stays in the tab. Remember saves the current deck, named decks, reviewed questions and solutions, review dates and unfinished grades in localStorage. Practice drafts are excluded. Turn it off to erase browser storage and close the tab to discard session data. Storage is unencrypted, limited and shared with other pages on the same origin. Avoid sensitive data. Keep exported copies. Downloaded files stay on your device.

## Run and test locally

From the project directory, run `python3 -m http.server 4173 --bind 127.0.0.1` and visit http://127.0.0.1:4173. To run offline browser checks, install Python Playwright and Chromium, then run `python3 check.py && python3 review_test.py`. Set BROWSER_BIN to an installed Chrome or Edge executable to use it instead. Tests use simulated touch and desktop viewports.

## Contribute

Small decks and accessibility fixes are welcome. Include the source of any factual corrections and test at a width of 320 pixels. Keep examples free of personal information. Software and included decks are under the MIT license.

## Notes and exam planning

Choose **Make cards from notes** and paste notes or import text, a photo or a PDF (8 MB, up to 30 PDF pages). Pages without text trigger English OCR. Force scanning if a PDF has an incomplete text layer. Check the transcription, especially handwriting, equations and columns.

Generate questions and edit the suggested answers before starting a quiz. A small English language model identifies parts of speech. Templates turn phrases into questions with answers drawn from the notes. Try a shorter section if a topic is missing. Generation considers the first 20,000 characters and returns up to 20 drafts. Auto-fill also works offline for simple definitions.

The browser loads model and scanner files on demand from the same site. Notes and photos stay on the device. Leave Remember off on shared computers.

### Local dependencies and checks

The vendor folder includes Tesseract.js 6.0.1, tesseract.js-core 6.1.2 (LSTM), @tesseract.js-data/eng 1.0.0 (4.0.0_best_int) and license notices. language.js bundles wink-nlp 2.4.0 and wink-eng-lite-web-model 1.8.1 using esbuild 0.28.2 with --bundle --minify --format=esm and this entry point.

```js
import wink from 'wink-nlp'
import model from 'wink-eng-lite-web-model'
export default wink(model)
```

With the local server running, run `python scan_test.py` with Playwright, Chromium, Pillow, ReportLab and DejaVu Sans installed. This checks a fictional JPEG and a mixed PDF through quiz review.

Under **Plan for an exam**, set the exam date and minutes per day. The estimate covers due and new cards in the current deck at one minute each, excluding the exam date unless it is today. Repeats need extra time. Planner inputs are temporary.

Mozilla PDF.js (pdfjs-dist 6.5.438) is bundled under Apache 2.0, see PDFJS-LICENSE. The two embedded modules are gzip-compressed base64 copies of build/pdf.min.mjs and build/pdf.worker.min.mjs from the npm package. Use a current browser. To run the PDF test install ReportLab alongside the browser test dependencies and run python3 exam_test.py.
