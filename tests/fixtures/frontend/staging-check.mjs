import process from 'node:process';
import { URL } from 'node:url';
import { chromium, expect } from '@playwright/test';

const [url, mode] = process.argv.slice(2);
if (!url || !['enabled', 'missing'].includes(mode)) {
  throw new Error('Expected local URL and enabled or missing mode');
}
if (new URL(url).hostname !== '127.0.0.1') throw new Error('Local targets only');

const browser = await chromium.launch();
try {
  const page = await browser.newPage();
  await page.goto(url + '/directory');
  await page.reload();
  await expect(page.getByRole('heading', { name: 'Fruit directory' })).toBeVisible();
  const filter = page.getByRole('textbox', { name: 'Filter fruit' });
  if (mode === 'enabled') {
    await expect(page.getByText('Apple')).toBeVisible();
    await filter.fill('pear');
    await expect(page.getByText('Pear')).toBeVisible();
    await filter.fill('missing');
    await expect(page.getByText('No results')).toBeVisible();
  } else {
    await expect(page.getByRole('alert').filter({ hasText: 'Could not load fruit.' })).toBeVisible();
    await page.getByRole('button', { name: 'Retry' }).click();
    await expect(page.getByRole('alert').filter({ hasText: 'Could not load fruit.' })).toBeVisible();
  }
} finally {
  await browser.close();
}
