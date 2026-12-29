from playwright.sync_api import sync_playwright
from pathlib import Path
from reportlab.pdfgen import canvas
from tempfile import TemporaryDirectory
import shutil

with TemporaryDirectory() as tmp, sync_playwright() as pw:
    pdf = str(Path(tmp) / "sample.pdf")
    c = canvas.Canvas(pdf)
    c.drawString(40,700,"Gravity is an attractive force.")
    c.drawString(40,660,"Velocity is speed with direction.")
    c.save()
    b = pw.chromium.launch(executable_path=shutil.which("chromium"))
    for w in (320,1280):
        p=b.new_page(viewport=dict(width=w,height=850),offline=True)
        p.set_default_timeout(5000)
        p.clock.set_fixed_time("2027-01-01T12:00:00Z")
        if w==320:
            p.set_content(Path("index.html").read_text())
        else:
            p.route("https://recall.test/",lambda r:r.fulfill(path=Path("index.html"),content_type="text/html"))
            p.goto("https://recall.test/")
        p.click("#notes")
        p.set_input_files("#lecture",pdf)
        p.locator("#lecture:enabled").wait_for()
        print(p.inner_text('#warning'),repr(p.input_value('#facts')))
        assert "Gravity" in p.input_value("#facts")
        p.click("#suggest")
        assert "[[Velocity]]" in p.input_value("#facts")
        p.click("#convert")
        p.click("#planner summary")
        p.fill("#exam","2027-01-02")
        p.fill("#minutes","1")
        assert "won’t fit" in p.inner_text("#budget")
        assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
        p.click("#session")
        assert p.inner_text("#position")=="Question 1 of 1"
        print(w,"passed")
    b.close()
