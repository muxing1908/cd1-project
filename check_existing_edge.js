const { chromium } = require('playwright');

async function main() {
  const userDataDir = 'C:/Users/Administrator/AppData/Local/Microsoft/Edge/User Data';
  const context = await chromium.launchPersistentContext(userDataDir, {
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
  await page.screenshot({ path: 'D:/cd 1/haimeng-existing-edge.png', fullPage: true });
  await page.waitForTimeout(5000);
  await context.close();
}

main().catch((error) => {
  console.error(error);
  process.exit(1);
});
