import os
from playwright.sync_api import sync_playwright
from pathlib import Path
import shutil
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('BROWSER_BIN') or shutil.which('chromium'))
 for width in [320,390,1280]:
  p=b.new_page(viewport=dict(width=width,height=820),offline=True,is_mobile=width<500,has_touch=width<500)
  p.set_default_timeout(2500)
  p.set_content(Path('index.html').read_text())
  def click(id): p.click('#'+id)
  def fits(): assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
  fits()
  click("new")
  p.fill('#deck','missing')
  click('start')
  assert 'line 1' in p.inner_text('#error')
  raw='Water? | H₂O\n2+2 | 4'
  p.fill('#deck',raw)
  with p.expect_download() as d: click('save')
  assert d.value.path().read_text()==raw
  p.fill('#deck','')
  p.set_input_files('#file',d.value.path())
  p.wait_for_function("document.getElementById('deck').value.includes('Water')")
  p.locator('#start').press('Enter')
  p.fill('#draft','private')
  click('show');fits();click('miss')
  assert not p.input_value('#draft')
  click('show');click('yes');fits()
  assert p.inner_text('#score')=='1 of 2 recalled'
  with p.expect_download() as weak: click("weak")
  assert weak.value.path().read_text()=="Water? | H₂O"
  click("undo");click("show");click("yes")
  click('retry');assert p.inner_text('#question')=='Water?'
  click('show');click('yes')
  assert p.inner_text('#score')=='1 of 1 recalled'
  click('again');assert p.inner_text('#position')=='Question 1 of 2'
  p.on("dialog",lambda d:d.accept())
  click("back");p.locator("#library button").nth(1).click();fits()
  p.check("#shuffle");click("start");seen=set()
  for _ in range(5):
   seen.add(p.inner_text("#question"));click("show");click("yes")
  assert len(seen)==5 and p.inner_text("#score")=="5 of 5 recalled"
  print(width,'passed')
 b.close()
