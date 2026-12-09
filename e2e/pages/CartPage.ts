import { Page, Locator, expect } from '@playwright/test';

export class CartPage {
  readonly page: Page;
  readonly items: Locator;

  constructor(page: Page) {
    this.page = page;
    this.items = page.getByTestId('inventory-item');
  }

  async expectLoaded() {
    await expect(this.page).toHaveURL(/cart\.html/);
  }

  async itemNames(): Promise<string[]> {
    const names = await this.page.getByTestId('inventory-item-name').allInnerTexts();
    return names.map((n) => n.trim());
  }

  async removeItem(index: number) {
    await this.items.nth(index).getByRole('button', { name: /remove/i }).click();
  }
}
