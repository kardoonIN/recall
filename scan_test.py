import os, shutil, tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image,ImageFont,ImageDraw
from reportlab.pdfgen.canvas import Canvas
with tempfile.TemporaryDirectory() as folder, sync_playwright() as pw:
    photo=Path(folder)/"notes.jpg"
    pdf=Path(folder)/"scan.pdf"
    im=Image.new("RGB",(1400,480),"white")
    draw=ImageDraw.Draw(im)
    font=ImageFont.truetype("DejaVuSans.ttf",52)
    draw.multiline_text((60,80),"Gravity is an attractive force.\nPlants absorb carbon dioxide.\nVelocity is speed with direction.",font=font,fill="black",spacing=35)
    im.save(photo)
    doc=Canvas(str(pdf),pagesize=(700,240))
    doc.drawImage(str(photo),0,0,700,240)
    doc.showPage()
    doc.drawString(20,140,"Mercury is the closest planet to the Sun.")
    doc.save()
    browser=pw.chromium.launch(executable_path=os.getenv("BROWSER_BIN") or shutil.which("chromium"))
    for w,file in [(390,photo),(1280,pdf)]:
        p=browser.new_page(viewport=dict(width=w,height=840),is_mobile=w<500,has_touch=w<500)
        p.set_default_timeout(20000)
        requests=[]
        p.on("request",lambda req:requests.append((req.method,req.url)))
        p.on("pageerror",lambda e:print(str(e)[:170]))
        p.on("console",lambda msg:print(msg.text[:180]) if msg.type=="error" else None)
        p.goto(os.getenv("URL","http://127.0.0.1:4173/"))
        p.click("#notes")
        p.set_input_files("#lecture",file)
        p.locator("#lecture:enabled").wait_for()
        raw=p.input_value("#facts")
        print(w,p.inner_text("#warning"),raw[:180],flush=True)
        assert "Gravity" in raw and "carbon dioxide" in raw
        if file==pdf: assert "Mercury" in raw
        p.click("#generate")
        p.locator("#generate:enabled").wait_for()
        pairs=p.input_value("#pairs")
        print(p.inner_text("#warning"),pairs,flush=True)
        assert " | Gravity" in pairs and " | Plants" in pairs
        assert p.evaluate("document.documentElement.scrollWidth<=innerWidth")
        p.click("#accept")
        p.click("#start")
        p.click("#show")
        assert "Gravity" in p.inner_text("#answer")
        assert all(method=="GET" and (url.startswith(p.url) or url.startswith("blob:")) for method,url in requests),requests
        print("Passed",w)
    browser.close()
