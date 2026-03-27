const { chromium } = require('playwright');

(async () => {
  const browser = await chromium.launch({
    headless: false,
    executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
  });
  const page = await browser.newPage();
  await page.goto('https://decopy.ai/zh/ai-detector/', { waitUntil: 'domcontentloaded' });

  // Try common selectors for the input
  const candidates = [
    'textarea',
    'textarea[placeholder]',
    'textarea[aria-label]',
    'input[type="text"]',
    '[contenteditable="true"]',
  ];

  for (const sel of candidates) {
    const n = await page.locator(sel).count();
    console.log('selector', sel, 'count', n);
  }

  // Print the first textarea attributes
  const ta = page.locator('textarea').first();
  if (await ta.count()) {
    const info = await ta.evaluate((el) => ({
      tag: el.tagName,
      id: el.id,
      name: el.name,
      placeholder: el.placeholder,
      className: el.className,
      ariaLabel: el.getAttribute('aria-label'),
    }));
    console.log('first textarea info', info);

    await ta.fill('今天还不错。\n路过那家店闻到咖啡香，突然就心情松了一点。');
  }

  // Buttons with detection-like labels
  const btns = page.locator('button');
  const btnCount = await btns.count();
  console.log('button count', btnCount);
  const interesting = [];
  for (let i = 0; i < Math.min(btnCount, 80); i++) {
    const t = (await btns.nth(i).innerText()).trim();
    if (/检测|开始|check|detect|scan/i.test(t)) {
      interesting.push({ i, t });
    }
  }
  console.log('interesting buttons', interesting);

  // Try click the first matching "检测" button
  const detectBtn = page.getByRole('button', { name: /检测/ }).first();
  if (await detectBtn.count()) {
    console.log('clicking detectBtn...');
    await detectBtn.click();
  }

  // Wait and dump text snippets that look like results
  await page.waitForTimeout(5000);
  const bodyText = await page.locator('body').innerText();
  const lines = bodyText.split('\n').map(s => s.trim()).filter(Boolean);
  const hit = lines.filter(l => /\d+%|AI|人类|概率|检测结果/.test(l)).slice(0, 60);
  console.log('result-like lines:', hit);

  // keep browser open briefly
  await page.waitForTimeout(15000);
  await browser.close();
})();
