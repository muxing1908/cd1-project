const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const projectRoot = __dirname;
const edgeUserDataDir = path.join(process.env.LOCALAPPDATA || '', 'Microsoft', 'Edge', 'User Data');
const screenshotsDir = path.join(projectRoot, 'assets', 'screenshots');
const screenshotPath = path.join(screenshotsDir, 'haimeng-existing-edge.png');

fs.mkdirSync(screenshotsDir, { recursive: true });

async function main() {
  const context = await chromium.launchPersistentContext(edgeUserDataDir, {
    channel: 'msedge',
    headless: false,
    args: ['--profile-directory=Default'],
  });

  const page = context.pages()[0] || (await context.newPage());
  await page.goto('https://onnsa.cn/haimeng/workbench/foolproof', {
    waitUntil: 'domcontentloaded',
    timeout: 60000,
  });
  await page.waitForTimeout(5000);

  const state = await page.evaluate(() => ({
    title: document.title,
    bodyText: document.body.innerText.slice(0, 1200),
  }));

  console.log(JSON.stringify(state, null, 2));
  await page.screenshot({ path: screenshotPath, fullPage: true });
  await page.waitForTimeout(5000);
  await context.close();
}

main().catch((error) => {
  console.error(error);
  process.exit(1);
});
