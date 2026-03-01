const puppeteer = require('puppeteer');
const fs = require('fs');
const path = require('path');

(async () => {
  const outDir = path.resolve(__dirname, '..', 'temp');
  if (!fs.existsSync(outDir)) fs.mkdirSync(outDir, { recursive: true });

  const url = process.env.URL || 'http://localhost:5173/system/config/master-data';
  const browser = await puppeteer.launch({ args: ['--no-sandbox', '--disable-setuid-sandbox'] });
  try {
    const page = await browser.newPage();
    page.setViewport({ width: 1400, height: 900 });

    console.log('打开页面：', url);
    await page.goto(url, { waitUntil: 'networkidle2', timeout: 30000 });

    // 等待 Tabs 渲染
    await page.waitForTimeout(800);

    // 点击“班级管理”标签并截图
    const clickByText = async (text) => {
      const xpath = `//div[contains(@class, 'ant-tabs-nav')]//div[contains(., "${text}")]`;
      const el = await page.$x(xpath);
      if (el && el.length) {
        await el[0].click();
        await page.waitForTimeout(600);
        return true;
      }
      return false;
    };

    if (await clickByText('班级管理')) {
      const file1 = path.join(outDir, 'master-data-class.png');
      await page.screenshot({ path: file1, fullPage: false });
      console.log('已保存：', file1);
    } else {
      console.warn('未找到“班级管理”标签，已跳过该截图');
    }

    // 点击“课程管理”标签并截图
    if (await clickByText('课程管理')) {
      const file2 = path.join(outDir, 'master-data-course.png');
      await page.screenshot({ path: file2, fullPage: false });
      console.log('已保存：', file2);
    } else {
      console.warn('未找到“课程管理”标签，已跳过该截图');
    }

    await browser.close();
    console.log('截图完成');
  } catch (err) {
    console.error('截图过程中出错：', err);
    await browser.close();
    process.exit(2);
  }
})();
