import { Page, Locator, expect } from '@playwright/test';

export class InventoryPage {
  readonly page: Page;
  readonly items: Locator;
  readonly cartBadge: Locator;
  readonly cartLink: Locator;
  readonly sortSelect: Locator;
  readonly menuButton: Locator;
  readonly logoutLink: Locator;

  constructor(page: Page) {
    this.page = page;
    this.items = page.getByTestId('inventory-item');
    this.cartBadge = page.getByTestId('shopping-cart-badge');
    this.cartLink = page.getByTestId('shopping-cart-link');
    this.sortSelect = page.getByTestId('product-sort-container');
    this.menuButton = page.getByRole('button', { name: 'Open Menu' });
    this.logoutLink = page.getByTestId('logout-sidebar-link');
  }

  async expectLoaded() {
    await expect(this.page).toHaveURL(/inventory\.html/);
    await expect(this.items.first()).toBeVisible();
  }

  private addButton(index: number) {
    return this.items.nth(index).getByRole('button', { name: /add to cart/i });
  }

  private removeButton(index: number) {
    return this.items.nth(index).getByRole('button', { name: /remove/i });
  }

  async addToCart(index: number) {
    await this.addButton(index).click();
  }

  async removeFromCart(index: number) {
    await this.removeButton(index).click();
  }

  async expectRemoveVisible(index: number) {
    await expect(this.removeButton(index)).toBeVisible();
  }

  async itemName(index: number): Promise<string> {
    return (await this.items.nth(index).getByTestId('inventory-item-name').innerText()).trim();
  }

  async prices(): Promise<number[]> {
    const texts = await this.page.getByTestId('inventory-item-price').allInnerTexts();
    return texts.map((t) => parseFloat(t.replace('$', '')));
  }

  async sortBy(value: 'az' | 'za' | 'lohi' | 'hilo') {
    await this.sortSelect.selectOption(value);
  }

  async openCart() {
    await this.cartLink.click();
  }

  async logout() {
    await this.menuButton.click();
    await this.logoutLink.click();
  }
}
