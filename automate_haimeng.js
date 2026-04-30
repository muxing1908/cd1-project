const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const projectRoot = __dirname;
const screenshotsDir = path.join(projectRoot, 'assets', 'screenshots');
const productImage = path.join(projectRoot, 'assets', 'images', 'product_9x16.jpg');
const kuaishouSearchUrl =
  'https://www.kuaishou.com/search/video?searchKey=%E8%9D%B4%E8%9D%B6%E9%80%97%E7%8C%AB%E6%A3%92';
const haimengUrl = 'https://onnsa.cn/haimeng/workbench/foolproof';

fs.mkdirSync(screenshotsDir, { recursive: true });

async function collectKuaishouVideo(page) {
  await page.goto(kuaishouSearchUrl, { waitUntil: 'domcontentloaded', timeout: 60000 });
  await page.waitForTimeout(5000);
  await page.screenshot({ path: path.join(screenshotsDir, 'kuaishou-search.png'), fullPage: true });

  const urls = await page.evaluate(() => {
    const anchors = Array.from(document.querySelectorAll('a[href]'));
    return anchors
      .map((a) => a.href)
      .filter((href) => /kuaishou\.com\/(short-video|f\/|video)/.test(href));
  });

  return [...new Set(urls)];
}

async function main() {
  const browser = await chromium.launch({
    channel: 'msedge',
    headless: false,
  });
  const context = await browser.newContext();
  const page = await context.newPage();

  console.log('Searching Kuaishou...');
  const videoUrls = await collectKuaishouVideo(page);
  console.log(JSON.stringify({ videoUrls }, null, 2));

  console.log('Opening Haimeng...');
  await page.goto(haimengUrl, {
    waitUntil: 'domcontentloaded',
    timeout: 60000,
  });
  await page.waitForTimeout(5000);

  const pageInfo = await page.evaluate(() => {
    return {
      title: document.title,
      bodyText: document.body.innerText.slice(0, 1000),
      inputs: Array.from(document.querySelectorAll('input, textarea, button'))
        .slice(0, 50)
        .map((el) => ({
          tag: el.tagName,
          type: el.getAttribute('type'),
          placeholder: el.getAttribute('placeholder'),
          text: el.textContent ? el.textContent.trim().slice(0, 60) : '',
        })),
    };
  });
  console.log(JSON.stringify(pageInfo, null, 2));

  const haimengShot = path.join(screenshotsDir, 'haimeng-page.png');
  await page.screenshot({ path: haimengShot, fullPage: true });

  console.log(`Product image exists: ${fs.existsSync(productImage)}`);
  console.log(`Saved screenshot to ${haimengShot}`);

  await page.waitForTimeout(15000);
  await browser.close();
}

main().catch((error) => {
  console.error(error);
  process.exit(1);
});
