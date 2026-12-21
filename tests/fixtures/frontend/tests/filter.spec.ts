import { expect, test } from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';

test('keyboard filter, empty state and responsive layout', async ({ page }, testInfo) => {
  await page.setViewportSize({ width: 320, height: 800 });
  await page.goto('/');
  await expect(page.getByText('Apple')).toBeVisible();
  await page.keyboard.press('Tab');
  const filter = page.getByRole('textbox', { name: 'Filter fruit' });
  await expect(filter).toBeFocused();
  await filter.fill('pear');
  await expect(page.getByText('Pear')).toBeVisible();
  await expect(page.getByText('Apple')).toHaveCount(0);
  await filter.fill('missing');
  await expect(page.getByText('No results')).toBeVisible();
  expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBe(true);
  await filter.fill('');
  await expect(page.getByText('Apple')).toBeVisible();
  await page.screenshot({ path: 'test-results/' + testInfo.project.name + '-narrow.png' });
  await page.setViewportSize({ width: 1280, height: 800 });
  await page.screenshot({ path: 'test-results/' + testInfo.project.name + '-wide.png' });
});

test('retry after API failure', async ({ page }) => {
  await page.route('**/api/items?*', route => route.fulfill({ status: 503 }));
  await page.goto('/');
  await expect(page.getByRole('alert').filter({ hasText: 'Could not load fruit.' })).toBeVisible();
  await page.unroute('**/api/items?*');
  await page.getByRole('button', { name: 'Retry' }).click();
  await expect(page.getByText('Apple')).toBeVisible();
});

test('late response cannot replace the latest filter', async ({ page }) => {
  let release: () => void = () => {};
  const pending = new Promise<void>(resolve => { release = resolve; });
  let seen: () => void = () => {};
  const started = new Promise<void>(resolve => { seen = resolve; });
  await page.route('**/api/items?*', async route => {
    if (new URL(route.request().url()).searchParams.get('q') === 'apple') {
      seen();
      await pending;
      await route.fulfill({ json: [{ id: 1, name: 'Apple' }] }).catch(() => {});
    } else await route.continue();
  });
  await page.goto('/');
  const filter = page.getByRole('textbox', { name: 'Filter fruit' });
  await filter.fill('apple');
  await started;
  await filter.fill('pear');
  await expect(page.getByText('Pear')).toBeVisible();
  release();
  await expect(page.getByText('Apple')).toHaveCount(0);
});

test('accessibility at narrow width and enlarged text', async ({ page }) => {
  await page.setViewportSize({ width: 320, height: 800 });
  await page.goto('/');
  await expect(page.getByText('Apple')).toBeVisible();
  await page.addStyleTag({ content: 'html { font-size: 200%; }' });
  expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBe(true);
  expect((await new AxeBuilder({ page }).analyze()).violations).toEqual([]);
});

test('ignores responses from a transport that does not cancel', async ({ page }) => {
  await page.addInitScript(() => {
    const original = window.fetch.bind(window);
    window.fetch = (input, init) => {
      if (typeof input === 'string' && input.includes('q=apple')) {
        document.documentElement.dataset.staleStarted = 'yes';
        return new Promise(resolve => {
          window.addEventListener('release-stale', () => {
            resolve(Response.json([{ id: 1, name: 'Apple' }]));
          }, { once: true });
        });
      }
      return original(input, init);
    };
  });
  await page.goto('/');
  const filter = page.getByRole('textbox', { name: 'Filter fruit' });
  await filter.fill('apple');
  await expect(page.locator('html')).toHaveAttribute('data-stale-started', 'yes');
  await filter.fill('pear');
  await expect(page.getByText('Pear')).toBeVisible();
  await page.evaluate(async () => {
    window.dispatchEvent(new Event('release-stale'));
    await Promise.resolve();
    await Promise.resolve();
  });
  await expect(page.getByText('Pear')).toBeVisible();
  await expect(page.getByText('Apple')).toHaveCount(0);
});
