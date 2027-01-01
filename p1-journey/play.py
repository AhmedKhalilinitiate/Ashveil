"""Ephemeral local playtest. No server, production origin, seed override or clock override."""
import sys
from browser_test import attach, os, sync_playwright

with sync_playwright() as pw:
    b=pw.chromium.launch(headless=False,executable_path=os.getenv('CHROME_PATH'))
    page=b.new_page(viewport=dict(width=1280,height=800))
    attach(page,'index.html','--classic' in sys.argv,scripted=False)
    print('Close the browser to end this isolated session. Use test saves only.')
    try:
        page.wait_for_event('close',timeout=0)
    finally:
        b.close()
