import AxeBuilder from '@axe-core/playwright';

import { expect, test } from '../browserDiagnostics';

const indexRoute = 'docs/beginners/index.html';
const firstChapterRoute = 'docs/beginners/01-product-in-plain-language.html';
const deepSectionId = 'e8-validate-links-rendering-and-accessibility';
const deepSectionRoute =
  `docs/beginners/22-evaluation-foundry-and-yaml-ld.html#${deepSectionId}`;
const pinnedKey = 'okf-beginner-guide-sidebar-pinned-v1';
const collapsedKey = 'okf-beginner-guide-sidebar-collapsed-v1';

test('the worked life course and exercise answers are readable without JavaScript', async ({
  browser, baseURL, browserDiagnostics
}) => {
  const context = await browser.newContext({ baseURL, javaScriptEnabled: false });
  try {
    const page = await context.newPage();
    browserDiagnostics.watch(page);
    await page.setViewportSize({ width: 320, height: 640 });
    await page.goto(indexRoute);
    await expect(page.locator('article h1')).toBeInViewport();
    const lifeCourse = { name: 'A fictional life in public services', exact: true };
    const main = page.locator('#main-content');
    const chapters = page.getByRole('navigation', { name: 'Beginner guide chapters' });
    await page.locator('.guide-contents summary').click();
    await expect(chapters.getByRole('link', lifeCourse)).toHaveAttribute(
      'href', (await main.getByRole('link', lifeCourse).getAttribute('href'))!
    );
    await chapters.getByRole('link', lifeCourse).click();
    await expect(main.getByRole('heading', { name: 'A fictional life in public services' })).toBeInViewport();
    await expect(main.getByRole('table').first().locator('tbody tr')).toHaveCount(10);
    await expect(main.getByText('Worked answer.', { exact: true })).toHaveCount(2);
    await expect(main.getByRole('columnheader', { name: 'Worked answer' })).toBeVisible();
    const target = main.getByRole('link', { name: 'exercise 1', exact: true });
    await target.click();
    await expect(page).toHaveURL(/#exercise-1-recognise-entities-and-concepts$/);
    await page.reload();
    await expect(main.locator(':target')).toHaveText(/Exercise 1\. Recognise entities and concepts/);
  } finally {
    await context.close();
  }
});

async function resetGuideState(page: import('@playwright/test').Page) {
  await page.goto(indexRoute);
  await page.evaluate(
    ({ pinned, collapsed }) => {
      window.localStorage.removeItem(pinned);
      window.sessionStorage.removeItem(collapsed);
    },
    { pinned: pinnedKey, collapsed: collapsedKey }
  );
  await page.reload();
  await page.evaluate(
    () =>
      new Promise<void>((resolve) => {
        window.requestAnimationFrame(() => {
          window.requestAnimationFrame(() => resolve());
        });
      })
  );
}

test('the full chapter list scrolls independently to its final item', async ({ page }) => {
  await page.setViewportSize({ width: 1280, height: 600 });
  await resetGuideState(page);

  const sidebar = page.locator('[data-guide-sidebar]');
  const main = page.locator('#main-content');
  const dimensions = await sidebar.evaluate((element) => ({
    clientHeight: element.clientHeight,
    scrollHeight: element.scrollHeight,
    bottom: element.getBoundingClientRect().bottom,
    viewport: window.innerHeight
  }));
  expect(dimensions.scrollHeight).toBeGreaterThan(dimensions.clientHeight);
  expect(dimensions.bottom).toBeLessThanOrEqual(dimensions.viewport + 1);

  const mainScrollBefore = await main.evaluate((element) => element.scrollTop);
  await sidebar.evaluate((element) => {
    element.scrollTop = element.scrollHeight;
  });

  const reachedEnd = await sidebar.evaluate(
    (element) => element.scrollTop + element.clientHeight >= element.scrollHeight - 1
  );
  expect(reachedEnd).toBe(true);
  await expect(sidebar.locator('li').last().getByRole('link')).toBeInViewport();
  expect(await main.evaluate((element) => element.scrollTop)).toBe(mainScrollBefore);
});

test('a shared deep section fragment survives reload and restores the exact section', async ({ page }) => {
  await page.setViewportSize({ width: 1280, height: 720 });
  await page.goto(deepSectionRoute);

  const section = page.locator(`#${deepSectionId}`);
  await expect(page).toHaveURL(new RegExp(`#${deepSectionId}$`));
  await expect(section).toContainText('E8 — Validate Links, Rendering And Accessibility');
  await expect(
    section.getByRole('link', {
      name: 'Permalink to E8 — Validate Links, Rendering And Accessibility'
    })
  ).toHaveAttribute('href', `#${deepSectionId}`);
  await expect(section).toBeInViewport();
  expect(await page.evaluate(() => document.querySelector(':target')?.id)).toBe(
    deepSectionId
  );

  await page.reload();

  await expect(page).toHaveURL(new RegExp(`#${deepSectionId}$`));
  await expect(section).toBeInViewport();
  expect(await page.evaluate(() => document.querySelector(':target')?.id)).toBe(
    deepSectionId
  );
});

test('chapter navigation forms a keyboard-accessible persistent rail', async ({ page }) => {
  await page.setViewportSize({ width: 1280, height: 720 });
  await resetGuideState(page);

  const sidebar = page.locator('[data-guide-sidebar]');
  const pinButton = page.locator('[data-guide-sidebar-pin]');
  await expect(page.locator('html')).toHaveAttribute('data-guide-sidebar-collapsed', 'false');
  await expect(pinButton).toHaveAccessibleName('Pin learning path open');
  await expect(pinButton).toHaveAttribute('aria-pressed', 'false');
  expect((await sidebar.boundingBox())!.width).toBeGreaterThan(200);

  await Promise.all([
    page.waitForURL((url) => url.pathname.endsWith(firstChapterRoute)),
    sidebar.getByRole('link', { name: 'The Product In Plain Language', exact: true }).click()
  ]);
  await page.mouse.move(700, 300);
  await expect(page.locator('html')).toHaveAttribute('data-guide-sidebar-collapsed', 'true');
  expect((await sidebar.boundingBox())!.width).toBeLessThan(70);
  await expect(sidebar.locator('li:not(.is-current)').first()).toBeHidden();
  await expect(sidebar.locator('.is-current a')).toHaveCSS('writing-mode', 'vertical-rl');

  await sidebar.hover();
  await expect(sidebar.locator('li').last().getByRole('link')).toBeVisible();
  await expect
    .poll(async () => (await sidebar.boundingBox())?.width ?? 0)
    .toBeGreaterThan(200);

  await page.mouse.move(700, 300);
  await page.locator('#main-content').focus();
  await expect
    .poll(async () => (await sidebar.boundingBox())?.width ?? Number.POSITIVE_INFINITY)
    .toBeLessThan(70);
  await pinButton.focus();
  await expect
    .poll(async () => (await sidebar.boundingBox())?.width ?? 0)
    .toBeGreaterThan(200);
  await page.keyboard.press('Enter');
  await expect(pinButton).toHaveAttribute('aria-pressed', 'true');
  await expect(pinButton).toHaveAccessibleName('Unpin learning path');
  await expect(page.locator('html')).toHaveAttribute('data-guide-sidebar-collapsed', 'false');
  expect(
    await page.evaluate((key) => window.localStorage.getItem(key), pinnedKey)
  ).toBe('true');

  await Promise.all([
    page.waitForURL(/02-web-and-browser-foundations\.html$/),
    sidebar.getByRole('link', { name: 'Web And Browser Foundations', exact: true }).click()
  ]);
  await page.mouse.move(700, 300);
  await expect(page.locator('html')).toHaveAttribute('data-guide-sidebar-pinned', 'true');
  expect((await sidebar.boundingBox())!.width).toBeGreaterThan(200);

  await pinButton.click();
  await page.locator('#main-content').focus();
  await page.mouse.move(700, 300);
  await expect(page.locator('html')).toHaveAttribute('data-guide-sidebar-collapsed', 'true');
  await expect
    .poll(async () => (await sidebar.boundingBox())?.width ?? Number.POSITIVE_INFINITY)
    .toBeLessThan(70);
  await page.reload();
  await page.mouse.move(700, 300);
  await expect(page.locator('html')).toHaveAttribute('data-guide-sidebar-collapsed', 'true');

  const analysis = await new AxeBuilder({ page }).analyze();
  const serious = analysis.violations.filter(
    ({ impact }) => impact === 'serious' || impact === 'critical'
  );
  expect(serious).toEqual([]);
});

test('the mobile contents open above the article and each chosen topic starts in view', async ({
  browser,
  browserName,
  baseURL,
  browserDiagnostics
}) => {
  const context = await browser.newContext({
    baseURL,
    hasTouch: true,
    viewport: { width: 390, height: 800 }
  });
  const page = await context.newPage();
  browserDiagnostics.watch(page);
  await page.goto(indexRoute);
  await page.evaluate(
    ({ pinned, collapsed }) => {
      window.localStorage.setItem(pinned, 'false');
      window.sessionStorage.setItem(collapsed, 'true');
    },
    { pinned: pinnedKey, collapsed: collapsedKey }
  );
  await page.reload();

  await expect(page.locator('html')).toHaveAttribute('data-guide-sidebar-collapsed', 'false');
  await expect(page.locator('[data-guide-sidebar-pin]')).toBeHidden();
  const chapters = page.getByRole('navigation', { name: 'Beginner guide chapters' });
  const contents = chapters.locator('summary');
  const list = chapters.locator('ol');
  const title = page.locator('article h1');
  await expect(title).toBeInViewport();
  await expect(list).toBeHidden();
  await expect(contents).toBeInViewport();
  await contents.tap();
  await expect(list).toBeVisible();
  await expect(chapters.locator('a[aria-current="page"]')).toBeInViewport();
  const scan = await new AxeBuilder({ page }).include('.guide-sidebar')
    .withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa']).analyze();
  expect(scan.violations).toEqual([]);
  const pageWidth = await page.evaluate(() => ({
    client: document.documentElement.clientWidth,
    scroll: document.documentElement.scrollWidth
  }));
  expect(pageWidth.scroll).toBeLessThanOrEqual(pageWidth.client);

  const firstChapter = chapters.getByRole('link', {
    name: 'The Product In Plain Language',
    exact: true
  });
  await firstChapter.tap();
  await expect(page).toHaveURL(new RegExp(`${firstChapterRoute}$`));
  await expect(page.locator('html')).toHaveAttribute('data-guide-sidebar-collapsed', 'false');
  await expect(list).toBeHidden();
  await expect(title).toBeInViewport();
  await expect(page.locator('article p').first()).toBeInViewport();
  await contents.tap();
  const lastChapter = chapters.getByRole('link').last();
  const lastTitle = await lastChapter.innerText();
  await lastChapter.tap();
  await expect(title).toContainText(lastTitle);
  await expect(title).toBeInViewport();
  await expect(list).toBeHidden();
  await contents.tap();
  await expect(chapters.locator('a[aria-current="page"]')).toBeInViewport();
  await contents.tap();
  await expect(list).toBeHidden();
  await page.goBack();
  await expect(page).toHaveURL(new RegExp(`${firstChapterRoute}$`));
  await expect(list).toBeHidden();
  await expect(title).toBeInViewport();

  await page.goto(deepSectionRoute.split('#')[0]);
  await page.evaluate(() => new Promise<void>((resolve) =>
    window.requestAnimationFrame(() => window.requestAnimationFrame(() => resolve()))
  ));
  expect(await page.evaluate(() => window.scrollY)).toBe(0);
  await page.keyboard.press(browserName === 'webkit' && process.platform === 'darwin' ? 'Alt+Tab' : 'Tab');
  const skip = page.getByRole('link', { name: 'Skip to the guide' });
  await expect(skip).toBeFocused();
  await skip.press('Enter');
  await expect(page.locator('#main-content')).toBeFocused();

  await context.close();
});

test('a 200 per cent reflow viewport and reduced motion remain usable', async ({ page }) => {
  await page.emulateMedia({ reducedMotion: 'reduce' });
  await page.setViewportSize({ width: 1280, height: 700 });
  await page.goto(indexRoute);
  await page.evaluate((key) => window.sessionStorage.setItem(key, 'true'), collapsedKey);
  await page.reload();
  await page.mouse.move(700, 300);
  await expect(page.locator('html')).toHaveAttribute('data-guide-sidebar-collapsed', 'true');
  expect(
    await page
      .locator('[data-guide-sidebar]')
      .evaluate((element) => getComputedStyle(element).transitionDuration)
  ).toBe('0s');

  await page.setViewportSize({ width: 640, height: 700 });
  await expect(page.locator('html')).toHaveAttribute('data-guide-sidebar-collapsed', 'false');

  const layout = await page.evaluate(() => ({
    client: document.documentElement.clientWidth,
    scroll: document.documentElement.scrollWidth,
    scrollBehaviour: getComputedStyle(document.documentElement).scrollBehavior,
    pinDisplay: getComputedStyle(
      document.querySelector('.guide-sidebar__toolbar') as HTMLElement
    ).display
  }));
  expect(layout.scroll).toBeLessThanOrEqual(layout.client);
  expect(layout.scrollBehaviour).toBe('auto');
  expect(layout.pinDisplay).toBe('none');
  const contents = page.locator('.guide-contents summary');
  const list = page.locator('.guide-contents ol');
  await expect(list).toBeHidden();
  await page.goto(deepSectionRoute);
  const section = page.locator(`#${deepSectionId}`);
  await expect(section).toBeFocused();
  await expect(section).toBeInViewport();
  const position = await page.evaluate(() => window.scrollY);
  await contents.press('Enter');
  await expect(list).toBeVisible();
  await expect(list.locator('a[aria-current="page"]')).toBeInViewport();
  await expect(page.locator('.guide-sidebar li').last()).toBeVisible();
  await list.locator('a[aria-current="page"]').press('Escape');
  await expect(list).toBeHidden();
  await expect(contents).toBeFocused();
  expect(await page.evaluate(() => window.scrollY)).toBe(position);
  await page.setViewportSize({ width: 1280, height: 700 });
  await expect(contents).toBeHidden();
  await expect(page.locator('html')).toHaveAttribute('data-guide-sidebar-collapsed', 'true');
});

test('a keyboard focus indicator contrasts with both guide surfaces', async ({ page, browserName }) => {
  await page.goto(indexRoute);
  await page.keyboard.press(browserName === 'webkit' && process.platform === 'darwin' ? 'Alt+Tab' : 'Tab');
  const skip = page.getByRole('link', { name: 'Skip to the guide' });
  await expect(skip).toBeFocused();
  await skip.press('Enter');
  const main = page.locator('#main-content');
  await expect(main).toBeFocused();
  await expect(main).toHaveCSS('outline-color', 'rgb(17, 17, 17)');
  await expect(main).toHaveCSS('outline-width', '2px');
  await expect(main).toHaveCSS('box-shadow', 'rgb(255, 191, 71) 0px 0px 0px 4px');
  await page.emulateMedia({ forcedColors: 'active' });
  await expect(main).toHaveCSS('outline-style', 'solid');
  await expect(main).toHaveCSS('outline-width', '2px');
});
