import asyncio
from pathlib import Path
from playwright.async_api import async_playwright
ROOT=Path(__file__).parent
import base64
HTML=(ROOT/'public/preview.html').read_text()
logo=base64.b64encode((ROOT/'public/assets/jazzhq.svg').read_bytes()).decode()
HTML=HTML.replace('src="./assets/jazzhq.svg"', 'src="data:image/svg+xml;base64,'+logo+'"')
async def main():
 async with async_playwright() as p:
  browser=await p.chromium.launch(headless=True,executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-web-security'])
  for width,height,name in [(1440,900,'desktop'),(390,844,'mobile'),(320,680,'mobile320')]:
   page=await browser.new_page(viewport={'width':width,'height':height},device_scale_factor=1)
   errors=[];page.on('pageerror',lambda err:errors.append(str(err)))
   await page.set_content(HTML,wait_until='load')
   await page.wait_for_timeout(250)
   layout=await page.evaluate('''() => ({scrollWidth:document.documentElement.scrollWidth,clientWidth:document.documentElement.clientWidth,logo:document.querySelector('.brand-link img').complete,download:document.querySelector('a[download]').getAttribute('href'),heading:document.querySelector('h1').innerText})''')
   await page.screenshot(path=str(ROOT/f'screenshots/JazzHQ-Agent-{name}-hero.png'))
   if width!=320:
    await page.screenshot(path=str(ROOT/f'screenshots/JazzHQ-Agent-{name}-full.png'),full_page=True)
    ss=await page.add_style_tag(content='.site-header,.skip-link{display:none!important}')
    await page.locator('#decision').screenshot(path=str(ROOT/f'screenshots/JazzHQ-Agent-{name}-decision-tool.png'))
    await ss.evaluate('(node)=>node.remove()')
   print(name,layout,'errors',errors)
   if width==390:
    button=page.locator('.mobile-menu-button');await button.click();print('mobile menu',await page.locator('#mobile-navigation a').count());await page.locator('#mobile-navigation a').first.click();print('menu closed',await page.locator('#mobile-navigation').count())
   if width==1440:
    result=page.locator('.decision-result h3');print('default',await result.inner_text())
    await page.locator('input[name="tools"][value="yes"]').check();print('tools',await result.inner_text())
    await page.locator('input[name="single"][value="no"]').check()
    await page.locator('input[name="known"][value="no"]').check()
    await page.locator('input[name="investigate"][value="yes"]').check();print('agent',await result.inner_text())
    await page.locator('input[name="risk"][value="high"]').check();print('high stakes warning',await page.locator('.decision-result').get_by_text('Consequential errors',exact=False).count())
    await page.locator('.reset-button').click();print('reset',await result.inner_text())
   await page.close()
  await browser.close()
asyncio.run(main())
