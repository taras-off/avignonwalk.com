import sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch()
    for name,url,w,h,full in [a.split('|') for a in sys.argv[1:]]:
        pg=b.new_page(viewport={'width':int(w),'height':int(h)})
        pg.goto('http://localhost:8123'+url,wait_until='load')
        if full=='1':
            pg.evaluate("()=>{document.querySelectorAll('img').forEach(i=>i.loading='eager')}"); pg.wait_for_timeout(700)
        pg.screenshot(path=name+'.jpg',type='jpeg',quality=70,full_page=full=='1')
        print(name,pg.evaluate("[document.documentElement.scrollWidth,innerWidth,document.body.scrollHeight]"))
        pg.close()
