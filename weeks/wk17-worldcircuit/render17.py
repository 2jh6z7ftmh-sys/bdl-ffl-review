# Renders ffl_wk17.html to a Letter PDF. Needs playwright and a Chromium (CHROME env var or default path).
import os, asyncio
from playwright.async_api import async_playwright
EXE = os.environ.get("CHROME", "/tmp/chrome-headless-shell/linux-131.0.6778.85/chrome-headless-shell-linux64/chrome-headless-shell")
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=EXE)
        pg = await b.new_page(viewport={"width": 820, "height": 1100})
        await pg.goto("file://" + os.path.abspath("ffl_wk17.html")); await pg.wait_for_timeout(800)
        await pg.pdf(path="FFL Review 2026 Wk17 - Title Fight.pdf", format="Letter", print_background=True, scale=0.85,
                     margin=dict(top="8mm", bottom="8mm", left="8mm", right="8mm"))
        m = await b.new_page(viewport={"width": 390, "height": 800}, device_scale_factor=1)
        await m.goto("file://" + os.path.abspath("ffl_wk17.html")); await m.wait_for_timeout(800)
        await m.screenshot(path="/tmp/wk17_mobile.png", full_page=True)
        await b.close()
if __name__ == "__main__":
    asyncio.run(main())
