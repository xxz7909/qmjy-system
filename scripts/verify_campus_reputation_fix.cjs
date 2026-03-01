const puppeteer = require('puppeteer');
const fs = require('fs');
const path = require('path');

(async () => {
  const outDir = path.resolve(__dirname, '..', 'temp');
  if (!fs.existsSync(outDir)) fs.mkdirSync(outDir, { recursive: true });

  const browser = await puppeteer.launch({ args: ['--no-sandbox', '--disable-setuid-sandbox'] });
  try {
    const page = await browser.newPage();
    page.setViewport({ width: 1400, height: 900 });

    console.log('打开页面：http://localhost:5173/campus-reputation-goals-results');
    await page.goto('http://localhost:5173/campus-reputation-goals-results', {
      waitUntil: 'networkidle2',
      timeout: 30000,
    });

    // 等待页面加载和内容渲染
    await new Promise((r) => setTimeout(r, 3000));

    // 检查是否需要登录
    const isLoginPage = await page.evaluate(() => {
      return document.title.includes('login') || document.body.innerText.includes('登录');
    });
    if (isLoginPage) {
      console.log('警告：页面重定向到登录，无法验证实际效果。');
      console.log('建议在登录后手动查看 temp/reputation-initial.png');
    }

    // 截图1：初始页面
    const file1 = path.join(outDir, 'reputation-initial.png');
    await page.screenshot({ path: file1, fullPage: true });
    console.log('已保存初始页面：', file1);

    // 获取页面内容以验证标题
    const titles = await page.evaluate(() => {
      const headers = Array.from(document.querySelectorAll('.ant-collapse-header'));
      return headers.map((h) => h.innerText);
    });
    console.log('当前标题：', titles);

    await browser.close();
    console.log('验证完成');
  } catch (err) {
    console.error('验证过程中出错：', err);
    await browser.close();
    process.exit(2);
  }
})();
